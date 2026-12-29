---
title: Backup and restore: check and restore with tar
course: Rocky Linux Academy · Admin Guide · Chapter 9
voice: af_heart
speed: 1.0
pronounce: "z" = Z, "j" = J, tvf = T-V-F, xvf = X-V-F, xvfP = X-V-F-P, gzip = G-zip, bzip2 = B-zip 2, .conf = dot conf, --wildcards = wildcards, etc/exports = et-see exports, /etc = et-see, "t" = T, "d" = D, "x" = X, "v" = V, "W" = capital W, "P" = capital P
---

# Backup and restore: check and restore with tar

Video version of `decks/admin_guide/09-backups.md`, part 3: list, check and extract a backup with tar.

## Backup and restore

layout: cover
subtitle: Part 3: check and restore with tar
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this third part about backups, we will list the contents of a tar backup, check its integrity, and restore the files.

## List the contents

layout: terminal
kicker: View a backup
chapter: List the contents

> It is possible to view the contents of a backup, without extracting it, with the "t" key.

```bash
$ tar tvf backup.tar
```

- t | List | Compressed or not

> If there are many files, pipe the result to a pager, such as less.

```bash
$ tar tvf backup.tar | less
```

- \| less | Page by page

## With a compressed backup

layout: terminal
kicker: View a backup

> You can give the compression key: "z" for gzip, or "j" for bzip2.

```bash
$ tar tvfz backup.tar.gz
$ tar tvfj backup.tar.bz2
```

- z, j | Compression | `gzip`, `bzip2`

> But it is not necessary: tar recognizes the compression by itself, to list, and also to extract.

```bash
$ tar tvf backup.tar.gz
```

- fa-wand-magic-sparkles | Automatic | To list and to extract

## Always check your backups

layout: quote
kicker: View a backup

> Always check the contents of a backup: after you have created it, and before you restore it.

- fa-magnifying-glass | **After** the creation

- fa-magnifying-glass | **Before** the restoration

## Check at the creation

layout: terminal
kicker: Integrity
chapter: Check the integrity

> The integrity of a backup can be checked at the time of its creation, with the capital "W" key. Each file is verified, just after the writing.

```bash
$ tar cvfW file_name.tar dir/
dir/
dir/file1
dir/file2
Verify dir/
Verify dir/file1
Verify dir/file2
```

- W | Verify | During the creation

> But this key does not work with a compressed backup.

- fa-ban | Compressed | Not possible

## Check after the creation

layout: terminal
kicker: Integrity

> After the creation, use the "d" key. It compares the backup with the files on the disk, and displays the differences.

```bash
$ tar vfd file_name.tar dir/
dir/
dir/file1
dir/file1: Mod time differs
dir/file1: Size differs
dir/file2
```

- d | Compare | With the files on the disk

> This key also works with a compressed backup.

```bash
$ tar dfz file_name.tgz
$ tar dfj file_name.tar.bz2
```

- z, j | Compressed | It works too

## More details

layout: terminal
kicker: Integrity

> With a second "v", the details of the archived files are also displayed. Here, the config file has been modified since the backup.

```bash
$ tar vvfd /tmp/quodlibet.tar .quodlibet/
drwxr-x--- rockstar/rockstar     0 2021-05-21 00:11 .quodlibet/
-rw-r--r-- rockstar/rockstar     0 2021-05-19 00:59 .quodlibet/queue
[...]
-rw------- rockstar/rockstar  3323 2021-05-21 00:11 .quodlibet/config
.quodlibet/config: Mod time differs
.quodlibet/config: Size differs
[...]
```

## Extract everything

layout: terminal
kicker: Extract a backup
chapter: Extract a backup

> Now, let's restore a backup, with the "x" key. This command extracts all the files into the current directory. So go to the right place first!

```bash
[root]# tar xvf /backups/home.133.tar.bz2
```

- x | Extract | Into the current directory

> Here again, the compression keys are optional.

```bash
$ tar xvfz backup.tar.gz
$ tar xvfj backup.tar.bz2
```

- z, j | Compression | Optional

## Restore to the original place

layout: terminal
kicker: Extract a backup

> To restore the files to their original directory, use the capital "P" key.

```bash
[root]# tar xvfP /backups/etc.133.P.tar
```

- P | Absolute mode | The original directory

> It only works if the backup was also created with this key. And be careful: the existing files are overwritten. So check the contents of the backup before.

- fa-triangle-exclamation | Existing files | Overwritten!

## Extract one file

layout: terminal
kicker: Extract a backup
chapter: Extract a part

> To extract only one file, specify its name at the end of the command. Here, we extract the etc/exports file.

```bash
[root]# tar xvf /backups/etc.133.tar etc/exports
```

- fa-file | One file | At the end of the command

> It is restored in the etc directory of the current directory, which is created if necessary. Write the name exactly as it is in the backup.

- fa-spell-check | Its name | As in the backup

## Extract directories

layout: terminal
kicker: Extract a backup

> It is the same for a directory, with its subdirectories and its files.

```bash
$ tar xvf backup.tar path/to/dir/
```

- 1 | One directory

> And to extract several directories, write their names one after the other.

```bash
$ tar xvf backup.tar path/to/dir1/ path/to/dir2/
```

- 2 | Several directories

## Extract a group of files

layout: terminal
kicker: Extract a backup

> You can also extract the files that match a pattern, with the --wildcards option. This example extracts all the files with the .conf extension.

```bash
$ tar xvf backup.tar --wildcards '*.conf'
```

- fa-asterisk | Pattern | `*.conf`

> Write the pattern between quotes, so that the shell does not replace it.

- ' ' | Quotes | Required

## Up next

layout: end
subtitle: Part 4: cpio and compression

> You can now check and restore a backup with tar. In the next part, we will use another command, cpio, and compress our backups.

> Thank you for watching!
