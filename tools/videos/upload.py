"""Upload the videos of build/videos to YouTube, with their description and subtitles. Run it with upload.sh.

The Google libraries are imported where they are used, so that the tests run without them.
"""
import argparse
import json
import os
import sys
from pathlib import Path

BUILD = Path(__file__).resolve().parents[2] / "build" / "videos"
CONFIG = Path.home() / ".config" / "script-video"
SECRET = CONFIG / "client_secret.json"              # downloaded from the Google Cloud console
TOKEN = CONFIG / "token.json"                       # created by the first login
UPLOADS = CONFIG / "uploads.json"                   # what is already on YouTube, outside build/ so that it survives a clean
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]  # videos, subtitles and playlists
EDUCATION = "27"


class UploadError(Exception):
    """A problem to show without a traceback."""


def metadata(text, privacy):
    """Fields of the YouTube video, from the description written by make_video.py (title, course, chapters...)."""
    name, course = text.splitlines()[:2]
    title = f"{name} | {course}"
    if len(title) > 100 or len(text.encode()) > 5000 or set("<>") & set(title + text):
        raise UploadError(f"{title}: YouTube accepts 100 characters for a title, 5000 for a description, and no < or >")
    return {
        "snippet": {"title": title, "description": text, "categoryId": EDUCATION,
                    "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        # The voice is synthetic but imitates nobody, and no image is realistic: nothing to declare as altered content.
        "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False},
        "paidProductPlacementDetails": {"hasPaidProductPlacement": False},
    }


def find_videos(paths):
    """The given videos, or all the complete ones; the test scenes (--scene) have no description."""
    videos = [path.resolve() for path in paths] or sorted(path for path in BUILD.glob("*/*.mp4")
                                                          if path.with_suffix(".txt").is_file() and path.parent.name != "cache")
    if not videos:
        raise UploadError(f"no video in {BUILD}: create one with build.sh")
    for video in videos:
        if video.suffix != ".mp4" or not video.is_relative_to(BUILD):
            raise UploadError(f"{video}: not a video of {BUILD}")
        for file in (video, video.with_suffix(".txt"), video.with_suffix(".srt")):
            if not file.is_file():
                raise UploadError(f"{file}: file not found")
    return videos


def login():
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    credentials = Credentials.from_authorized_user_file(TOKEN, SCOPES) if TOKEN.exists() else None
    if credentials and not credentials.valid:
        try:
            credentials.refresh(Request())
        except RefreshError:                        # after 7 days while the Google application is in "Testing" mode
            credentials = None
    if not credentials:
        if not SECRET.exists():
            raise UploadError(f"{SECRET}: file not found, download it from the Google Cloud console")
        credentials = InstalledAppFlow.from_client_secrets_file(SECRET, SCOPES).run_local_server(port=0)
    TOKEN.write_text(credentials.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=credentials)


def send_video(youtube, video, body):
    from googleapiclient.http import MediaFileUpload

    media = MediaFileUpload(video, mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
    request = youtube.videos().insert(part=",".join(body), body=body, media_body=media)
    response = None
    while response is None:
        progress, response = request.next_chunk(num_retries=5)
        if progress:
            print(f"    {progress.progress():.0%}", flush=True)
    return response


def send_subtitles(youtube, video, identifier):
    from googleapiclient.http import MediaFileUpload

    media = MediaFileUpload(video.with_suffix(".srt"), mimetype="application/octet-stream")
    body = {"snippet": {"videoId": identifier, "language": "en", "name": "English"}}
    youtube.captions().insert(part="snippet", body=body, media_body=media).execute(num_retries=5)


def find_playlist(youtube, title):
    """Identifier of the playlist of the channel with exactly this title, or None."""
    request = youtube.playlists().list(part="snippet", mine=True, maxResults=50)
    while request:
        response = request.execute(num_retries=5)
        for playlist in response["items"]:
            if playlist["snippet"]["title"] == title:
                return playlist["id"]
        request = youtube.playlists().list_next(request, response)
    return None


def create_playlist(youtube, title, privacy):
    body = {"snippet": {"title": title, "defaultLanguage": "en"}, "status": {"privacyStatus": privacy}}
    return youtube.playlists().insert(part="snippet,status", body=body).execute()["id"]


def add_to_playlist(youtube, playlist, identifier):
    body = {"snippet": {"playlistId": playlist, "resourceId": {"kind": "youtube#video", "videoId": identifier}}}
    youtube.playlistItems().insert(part="snippet", body=body).execute()


def complete(done, playlist):
    """Is there nothing left to send for this entry of `uploads`?"""
    return bool(done and done["subtitles"] and (not playlist or playlist in done.get("playlists", [])))


def upload(youtube, video, body, uploads, playlist=None, playlist_id=None):
    """Send what is missing; `uploads` is saved after each step, so that a new run never sends a video twice."""
    key = str(video.relative_to(BUILD).with_suffix(""))
    if key not in uploads:
        response = send_video(youtube, video, body)
        uploads[key] = {"id": response["id"], "subtitles": False}
        save(uploads)
        print(f"    https://youtu.be/{response['id']} ({response['status']['privacyStatus']})", flush=True)
    if not uploads[key]["subtitles"]:
        send_subtitles(youtube, video, uploads[key]["id"])
        uploads[key]["subtitles"] = True
        save(uploads)
        print("    subtitles sent", flush=True)
    if not complete(uploads[key], playlist):
        add_to_playlist(youtube, playlist_id, uploads[key]["id"])
        uploads[key].setdefault("playlists", []).append(playlist)
        save(uploads)
        print(f"    added to the playlist {playlist}", flush=True)


def save(uploads):
    UPLOADS.write_text(json.dumps(uploads, indent=2) + "\n", encoding="utf-8")


def refusal(error):
    """What to tell the user when YouTube answers with an error."""
    if "uploadLimitExceeded" in error:
        return ("Error: YouTube accepts no more videos from this channel for now, it limits the uploads per day.\n"
                "Run the same command again in 24 hours: it sends only what is missing.\n"
                "Verifying the phone number of the channel can raise the limit: https://www.youtube.com/verify")
    return f"YouTube refused the request: {error}\nRun the same command again later to send what is missing"


def main():
    parser = argparse.ArgumentParser(description="Upload the created videos to YouTube.")
    parser.add_argument("videos", type=Path, nargs="*", help="videos to upload (default: all those of build/videos)")
    parser.add_argument("--privacy", choices=("private", "unlisted", "public"), default="private",
                        help="who can see the videos (default: %(default)s)")
    parser.add_argument("--playlist", metavar="TITLE", help="add the videos to this playlist of the channel, created if missing")
    parser.add_argument("--dry-run", action="store_true", help="show what would be sent, without connecting to YouTube")
    arguments = parser.parse_args()

    uploads = json.loads(UPLOADS.read_text(encoding="utf-8")) if UPLOADS.exists() else {}
    todo = []
    for video in find_videos(arguments.videos):
        done = uploads.get(str(video.relative_to(BUILD).with_suffix("")))
        if done:
            print(f"Already on YouTube: {video.name} https://youtu.be/{done['id']}")
        if complete(done, arguments.playlist):
            continue
        todo.append((video, metadata(video.with_suffix(".txt").read_text(encoding="utf-8"), arguments.privacy)))
    for video, body in todo:
        print(f"{video.name} ({video.stat().st_size / 1e6:.0f} MB): {body['snippet']['title']}")
        if arguments.dry_run:
            print(json.dumps(body, indent=2, ensure_ascii=False))
    if arguments.playlist and todo:
        print(f"Playlist: {arguments.playlist}")
    if arguments.dry_run or not todo:
        return

    os.umask(0o077)                                 # the token gives access to the channel
    youtube = login()
    channels = youtube.channels().list(part="snippet", mine=True).execute().get("items")
    if not channels:
        raise UploadError(f"this Google account has no YouTube channel; delete {TOKEN} to choose another one")
    playlist_id = find_playlist(youtube, arguments.playlist) if arguments.playlist else None
    if arguments.playlist and not playlist_id:
        print(f"This playlist does not exist yet, it will be created as {arguments.privacy}")
    question = f"Send {len(todo)} video(s) as {arguments.privacy} to the channel \"{channels[0]['snippet']['title']}\"? [y/N] "
    if input(question).strip().lower() != "y":
        raise UploadError(f"nothing sent; to choose another channel, delete {TOKEN}")
    if arguments.playlist and not playlist_id:
        playlist_id = create_playlist(youtube, arguments.playlist, arguments.privacy)
    for video, body in todo:
        print(f"==> {video.name}", flush=True)
        upload(youtube, video, body, uploads, arguments.playlist, playlist_id)


if __name__ == "__main__":
    try:
        main()
    except UploadError as error:
        sys.exit(f"Error: {error}")
    except KeyboardInterrupt:
        sys.exit("\nInterrupted: run the same command again to send what is missing")
    except Exception as error:                      # HttpError, without importing the Google libraries for the tests
        if "HttpError" not in [kind.__name__ for kind in type(error).__mro__]:
            raise
        sys.exit(refusal(str(error)))
