---
title: Backup and restore: create a backup with tar
course: Rocky Linux Academy · Admin Guide · Chapter 9
voice: af_heart
speed: 1.0
pronounce: gzip = G-zip, bzip2 = B-zip 2, lzip = L-zip, xz = X-Z, cvf = C-V-F, cvfP = C-V-F-P, cvfz = C-V-F-Z, cvfj = C-V-F-J, tvf = T-V-F, xvf = X-V-F, zsh = Z shell, /home = home, /etc/passwd = et-see pass W-D, wc = W-C, "r" = R, "z" = Z, "j" = J, "c" = C, "v" = V, "f" = F, "P" = P, "A" = capital eh
---

# Backup and restore: create a backup with tar

Video version of `decks/admin_guide/09-backups.md`, part 2: create, compress and complete a backup with tar.

## Backup and restore

layout: cover
subtitle: Part 2: create a backup with tar
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about backups, we will create a backup with the tar command, compress it, and add files to it.

## The tar command

layout: cards
kicker: Tape ArchiveR
chapter: The tar command

> The tar command, for tape archiver, is the default utility to create backups on UNIX systems. It can save on several successive media,

- fa-tape | Several **media** | Multi-volume options

> and extract all or part of a backup, view its contents, or check its integrity.

- fa-file-export | **Extract**, view, check | All or part of a backup

> By default, it backs up in relative mode, even if you give an absolute path. But the absolute mode is also possible.

- fa-route | **Relative** mode | By default

## Think before a restoration

layout: cards
kicker: Restoration guidelines

> When you create a backup, think of the restoration. What will be restored: a part, or everything?

- fa-circle-question | **What?** | Partial, or complete

> Where will the data be restored?

- fa-folder-open | **Where?** | The place of the restoration

> And how: in absolute, or in relative mode?

- fa-route | **How?** | Absolute, or relative

> A restoration is often done in a hurry, after a problem. Take the time to choose the right method: a poor restoration can make the situation worse.

## Estimate the size of a backup

layout: terminal
kicker: tar

> This command estimates the size of a backup, in bytes, without creating a file. The dash sends the backup to the standard output, and wc counts the bytes.

```bash
$ tar cf - /directory/to/backup/ | wc -c
20480
```

- fa-box-archive | No compression

> Add "z" for a gzip compression, or "j" for bzip2, and compare.

```bash
$ tar czf - /directory/to/backup/ | wc -c
508
$ tar cjf - /directory/to/backup/ | wc -c
428
```

- z | `gzip`

- j | `bzip2`

> Beware, the dash in the command line can disturb zsh. In this case, switch to bash.

## Name a tar backup

layout: options
kicker: Naming convention
subtitle: And add the date to the name

> Here is an example of a naming convention. The options of tar are called keys. A backup in relative mode, without compression, ends with .tar.

- cvf | `home.tar` | relative, no compression

> The capital A shows that the backup is in absolute mode.

- cvfP | `etc.A.tar` | absolute, no compression

> And the extension also gives the compression.

- cvfz | `usr.tar.gz` | relative, `gzip`

- cvfj | `usr.tar.bz2` | relative, `bzip2`

- cvfPz | `home.A.tar.gz` | absolute, `gzip`

## Relative mode

layout: terminal
kicker: Create a backup
chapter: Create a backup

> Let's create a backup of /home, in relative mode and without compression, with the keys cvf.

```bash
[root]# tar cvf /backups/home.133.tar /home/
```

> The "c" key creates a backup.

- c | Create

> The "v" key displays the name of the processed files.

- v | Display the names

> And the "f" key specifies the name of the backup, which comes just after.

- f | Name of the backup

> The dash in front of the keys is not necessary. And without it, the "f" key does not have to be the last one.

## Absolute mode

layout: terminal
kicker: Create a backup

> To create a backup in absolute mode, add the capital "P" key.

```bash
[root]# tar cvfP /backups/home.133.P.tar /home/
```

- P | Absolute mode

> The path of the files must also be absolute: it starts with a slash. Without these two conditions, the backup is in relative mode.

- / | Absolute path | Required too

## What is the difference?

layout: terminal
kicker: Create a backup

> In relative mode, tar removes the slash at the beginning of the names. So you can restore the files anywhere.

```bash
[root]# tar cvf /backups/home.133.tar /home/
tar: Removing leading `/' from member names
```

- fa-folder-open | Relative | Restore anywhere

> In absolute mode, the slash is kept. So the files can be restored to their original place.

```bash
[root]# tar cvfP /backups/home.133.P.tar /home/
```

- fa-location-dot | Absolute | The original place

## Compress with gzip

layout: terminal
kicker: Compressed backups
chapter: Compress a backup

> To compress the backup with gzip, add the "z" key.

```bash
$ tar cvfz backup.tar.gz dirname/
```

- z | Compress with `gzip`

> The .tgz extension is equivalent to .tar.gz.

- .tgz | The same as `.tar.gz`

> A tip: always keep the keys cvf in the same order, and add the compression key at the end. The commands are easier to understand.

- fa-lightbulb | `cvf` + `z` | Always the same order

## Compress with bzip2

layout: terminal
kicker: Compressed backups

> With bzip2, the key is "j".

```bash
$ tar cvfj backup.tar.bz2 dirname/
```

- j | Compress with `bzip2`

> The .tbz and .tb2 extensions are equivalent to .tar.bz2.

- .tbz, .tb2 | Like `.tar.bz2`

## Which compression?

layout: options
kicker: Compressed backups
subtitle: Text files, from the least to the most efficient

> The compression, and the decompression, take time, and use the processor. Here is a ranking, for text files, from the least to the most efficient. First, compress, a very old utility, and then gzip,

- compress | `.tar.Z`

- gzip | `.tar.gz`

> bzip2, and finally, lzip and xz.

- bzip2 | `.tar.bz2`

- lzip | `.tar.lz`

- xz | `.tar.xz`

## Add files to a backup

layout: terminal
kicker: Complete a backup
chapter: Add files to a backup

> It is possible to add files to an existing backup, with the "r" key. Here, we add /etc/passwd.

```bash
[root]# tar rvf /backups/home.133.tar /etc/passwd
```

- r | Add files at the end

> Adding a directory is similar.

```bash
$ tar rvf backup_name.tar dirtoadd
```

> And the capital "A" key adds the contents of another tar backup.

```bash
$ tar Avf backup_name.tar other.tar
```

- A | Add another backup

## Not with a compressed backup

layout: terminal
kicker: Complete a backup

> But it is not possible to add files to a compressed backup.

```bash
$ tar rvfz backup.tgz filetoadd
tar: Cannot update compressed archives
Try 'tar --help' or 'tar --usage' for more information.
```

## Do not mix the modes

layout: quote
kicker: Complete a backup

> If the backup was made in relative mode, add the files in relative mode. If it was made in absolute mode, add them in absolute mode. Mixing the modes can cause problems when restoring.

- fa-route | Relative with **relative**

- fa-location-dot | Absolute with **absolute**

## Up next

layout: end
subtitle: Part 3: check and restore with tar

> You can now create a backup with tar. In the next part, we will list its contents, check its integrity, and restore the files.

> Thank you for watching!
