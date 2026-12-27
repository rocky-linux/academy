---
title: Files and directories
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: mkdir = make-deer, rmdir = R-M-deer, rm = R-M, mv = M-V, cp = C-P, /tmp = the temp directory
---

# Files and directories

Video version of `decks/admin_guide/03-commands.md`, part 5: mkdir, touch, rmdir, rm, mv and cp.

## Files and directories

layout: cover
subtitle: Linux commands, part 5: create, delete, move and copy
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this fifth part about Linux commands, we learn how to create, delete, move and copy files and directories.

## The mkdir command

layout: terminal
kicker: Create a directory
chapter: Create: mkdir and touch

> The mkdir command creates a directory, or a directory tree.

```bash
mkdir [-p] directory [directory] [...]
```

> For example, let's create a directory called work, in the home directory of rockstar.

```bash

$ mkdir /home/rockstar/work
```

> The rockstar directory must exist, to create the work directory in it.

- fa-folder-open | Parent directory | It must exist

> Otherwise, use the -p option. It creates the parent directories, if they do not exist.

- `-p` | Parents | Created if they do not exist

## Choose good names

layout: quote
kicker: mkdir

> A word of warning. It is not recommended to use Linux command names as directory or file names.

- fa-triangle-exclamation | No Linux **command names** for files and directories

## The touch command

layout: terminal
kicker: Timestamp and empty files

> The touch command changes the timestamp of a file, or creates an empty file if the file does not exist.

```bash
touch [-t date] file
```

> Here, it creates myfile, in the home directory of rockstar.

```bash

$ touch /home/rockstar/myfile
```

- fa-file | No such file? | An empty file is created

> The -t option changes the date of last modification of the file, with the specified date.

- `-t` | Specified date | `[YYYY]MMDDhhmm[.ss]`

## Touch and backups

layout: cards
kicker: touch

> The touch command is primarily used to create an empty file.

- fa-file | Empty file | The primary use of `touch`

> But it can be useful for incremental or differential backups, for example. Indeed, the only effect of a touch on a file will be to force it to be saved during the next backup.

- fa-floppy-disk | Backups | Forces the file to be saved next time

## The rmdir command

layout: terminal
kicker: Delete an empty directory
chapter: Delete: rmdir and rm

> The rmdir command deletes an empty directory.

```bash
$ rmdir /home/rockstar/work
```

> With the -p option, it also removes the parent directories provided, if they are empty.

- `-p` | Parents | Removed if they are empty

> To delete both a non-empty directory and its contents, use the rm command.

- fa-lightbulb | Not empty? | Use the `rm` command

## The rm command

layout: terminal
kicker: Delete files and directories

> The rm command deletes a file or a directory.

```bash
rm [-f] [-r] file [file] [...]
```

> Be careful: any deletion of a file or directory is final!

- fa-triangle-exclamation | Danger | Any deletion is **final**

## The options of rm

layout: options
kicker: rm

> With the -f option, rm does not ask whether to delete.

- `-f` | Do not ask whether to delete

> With the -i option, it asks.

- `-i` | Ask whether to delete

> And the -r option deletes a directory and, recursively, its subdirectories. It is required to delete a folder with rm, whether the folder is empty or not.

- `-r` | Delete a directory and its subdirectories

## Does rm ask for confirmation?

layout: terminal
kicker: rm

> The rm command itself does not ask for confirmation when deleting files. However, with a Red Hat or Rocky distribution, it does ask the root user for confirmation. That is because, for root, rm is an alias of the same command with the -i option.

```bash
[root]# alias rm
alias rm='rm -i'
```

> Don't be surprised if, on another distribution, like Debian for example, you don't get a confirmation request.

## The end of the options

layout: terminal
kicker: rm

> The end of the options is signaled by a double dash. Let's see why it is useful, with an empty file whose name starts with a dash.

```bash
$ > -hard-hard
```

- fa-file | An odd name | It starts with a dash

> Without the double dash, rm interprets the name of the file as options, and complains.

```bash
$ rm -f -hard-hard
rm: invalid option -- 'h'
...
```

- fa-ban | Without `--` | The name is read as options

> With the double dash, what follows is not an option any more, and the file is deleted.

```bash
$ rm -f -- -hard-hard
```

- fa-check | With `--` | The file is deleted

## The mv command

layout: terminal
kicker: Move and rename
chapter: Move: mv

> The mv command moves and renames a file.

```bash
mv file [file ...] destination
```

> In this first example, file1 is renamed to file2. If file2 already exists, its contents are replaced with those of file1.

```bash

$ mv /home/rockstar/file1 /home/rockstar/file2
```

> In this second one, the destination is a directory. So file1 and file2 are both moved into /tmp.

```bash
$ mv /home/rockstar/file1 /home/rockstar/file2 /tmp
```

## The options of mv

layout: options
kicker: mv

> Two options decide what happens when the destination file already exists. With -f, mv does not ask for confirmation before overwriting it.

- `-f` | Overwrite the destination without confirmation

> With -i, it requests confirmation. On Rocky Linux, this is the default for root, thanks to an alias.

- `-i` | Request confirmation | default for root

## Move, rename, or both

layout: terminal
kicker: mv

> A few concrete cases will help you understand the difficulties that can arise. Let's say that a directory called repexist exists, at the root.

> Here, file1 is moved into repexist, and renamed file2.

```bash
[root]# mv file1 /repexist/file2
```

- 1 | Moved and renamed | `file2`, in `/repexist`

> Here, file1 is simply renamed to file2.

```bash
[root]# mv file1 file2
```

- 2 | Renamed | `file2`, in the same directory

> If the destination directory exists, file1 is moved into it.

```bash
[root]# mv file1 /repexist
```

- 3 | Moved | `file1`, in `/repexist`

> But if the destination directory does not exist, file1 is moved to the root directory, and renamed wrongrep. That is probably not what you wanted!

```bash
[root]# mv file1 /wrongrep
```

- 4 | Wrong destination! | A file named `/wrongrep`

## The cp command

layout: terminal
kicker: Copy
chapter: Copy: cp

> The cp command copies a file.

```bash
cp file [file ...] destination
```

> It can also copy a directory, with its files and subdirectories, thanks to the -r option. Here, the home directory of rockstar is copied into /tmp.

```bash

$ cp -r /home/rockstar /tmp
```

## The options of cp

layout: options
kicker: cp

> As with mv, the -i option requests confirmation before overwriting a file, and it is the default for root. The -f option does not ask.

- `-i` | Request confirmation | default for root

- `-f` | Overwrite the destination without confirmation

> The -p option keeps the owner, the permissions and the timestamp of the copied file.

- `-p` | Keep the owner, permissions and timestamp

> As we have just seen, -r copies a directory.

- `-r` | Copy a directory, its files and subdirectories

> And -s creates a symbolic link, rather than copying.

- `-s` | Create a symbolic link rather than copying

## Where does the copy go?

layout: terminal
kicker: cp

> The destination follows the same rules as with mv. Here, file1 is copied to repexist, under the name file2.

```bash
[root]# cp file1 /repexist/file2
```

- 1 | Copied, new name | `file2`, in `/repexist`

> Here, file1 is copied as file2, in this directory.

```bash
[root]# cp file1 file2
```

- 2 | Copied here | `file2`, in the same directory

> If the destination directory exists, file1 is copied into it.

```bash
[root]# cp file1 /repexist
```

- 3 | Copied elsewhere | `file1`, in `/repexist`

> If it does not exist, file1 is copied to the root directory, under the name wrongrep.

```bash
[root]# cp file1 /wrongrep
```

- 4 | Wrong destination! | A file named `/wrongrep`

## Up next

layout: end
subtitle: Part 6: visualization

> You can now create, delete, move and copy files and directories. In the next part, we will display the contents of files.

> Thank you for watching!
