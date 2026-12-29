---
title: Backup and restore: cpio and compression
course: Rocky Linux Academy · Admin Guide · Chapter 9
voice: af_heart
speed: 1.0
pronounce: cpio = C-P-I-O, gzip = G-zip, gunzip = G-unzip, bzip2 = B-zip 2, bunzip2 = B-unzip 2, ls = L-S, /etc/passwd = et-see pass W-D, /etc/shadow = et-see shadow, /etc = et-see, -A = capital eh, -E = capital E, --no-absolute-filenames = no absolute filenames, .gz = dot G-Z, .bz2 = dot B-Z 2, .tgz = dot T-G-Z
---

# Backup and restore: cpio and compression

Video version of `decks/admin_guide/09-backups.md`, part 4: cpio, gzip, bzip2, gunzip and bunzip2.

## Backup and restore

layout: cover
subtitle: Part 4: cpio and compression
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this last part about backups, we will use the cpio command, and the utilities that compress the files.

## The cpio command

layout: cards
kicker: CoPy Input Output
chapter: The cpio command

> The cpio command, for copy input output, can save on several successive media, and extract all or part of a backup.

- fa-boxes-packing | Several **media** | Without specific options

> Unlike tar, it needs a list of the files to back up. This list is provided by another command.

- fa-list | A **list** of files | From another command

> And it has no option to compress the backup. So it is done in two steps: backup, and compression.

- fa-file-zipper | No **compression** | A second step

## The list of files

layout: options
kicker: cpio

> Three commands can provide the list. The find command browses a tree,

- find | Browse a tree | recursive or not

> ls lists a directory,

- ls | List a directory | without `-l` or `-R`

> and cat reads a file that contains the list.

- cat | Read a file that contains the list

> But cpio requires a simple list of names. So do not use the -l and -R options of ls.

## Create a backup

layout: terminal
kicker: cpio
chapter: Create a backup

> Let's create a backup of /etc. The find command sends the list of the files to cpio, through a pipe. The -o option creates the backup, and -v displays the names. The result is redirected to a file.

```bash
[root]# find /etc | cpio -ov > /backups/etc.cpio
```

- -o | Output | Create a backup

- -v | Verbose | Display the names

> Instead of the redirection, you can use the -F option, followed by the name of the backup. Do not forget one or the other!

```bash
[root]# find /etc | cpio -ovF /backups/etc.cpio
```

- -F | Name of the backup | Instead of `>`

> The backup can also be written to a device, such as a tape drive.

```bash
[root]# find /etc | cpio -ov > /dev/st0
```

- st0 | A tape drive

## Relative or absolute?

layout: terminal
kicker: cpio

> The path given to the find command decides the mode. Here, the path is relative, so the backup is relative too.

```bash
[root]# cd /
[root]# find etc | cpio -o > /backups/etc.cpio
```

- etc | Relative path | Relative backup

> And here, the path is absolute, so the backup is absolute.

```bash
[root]# find /etc | cpio -o > /backups/etc.A.cpio
```

- /etc | Absolute path | Absolute backup

## Add files, and compress

layout: terminal
kicker: cpio

> To add files to an existing backup, use the -A option, with -F. This is only possible with a backup on a disk.

```bash
[root]# find /etc/shadow | cpio -o -AF SystemFiles.A.cpio
```

- -A | Add | To an existing backup

> To compress a backup, you can save it, then compress it. The gzip utility renames the file, with the .gz extension.

```bash
[root]# find /etc | cpio -o > /backups/etc.A.cpio
[root]# gzip /backups/etc.A.cpio
```

- 1 | Save, **then** compress

> Or you can do both at once, with a second pipe.

```bash
[root]# find /etc | cpio -o | gzip > /backups/etc.A.cpio.gz
```

- 2 | Save **and** compress

## Read a backup

layout: terminal
kicker: cpio
chapter: Read and restore

> The -t option reads the contents of a backup, and -v displays the attributes of the files. Read a backup after its creation, to be sure that there were no errors, and also before a restoration.

```bash
$ cpio -tv < /backups/etc.152.cpio | less
```

- -t | Read | The list of the files

- -v | Attributes | Rights, owner, size, date

## Restore a backup

layout: options
kicker: cpio

> To restore a backup, use the -i option. With -E, only the files whose names are in a list are restored.

- -i | Restore a backup

- -E file | Only the files of this list

> The -d option rebuilds the missing directories.

- -d | Rebuild the missing directories

> By default, a file is not restored if there is a more recent version on the disk, or a version of the same age. The -u option replaces it anyway.

- -u | Replace the files, even if they are more recent

> And --no-absolute-filenames restores an absolute backup in a relative way.

- --no-absolute-filenames | An absolute backup, in a relative way

## Restoration examples

layout: terminal
kicker: cpio

> Here is the restoration of a relative backup, into the current directory.

```bash
[root]# cpio -iv < etc.cpio
```

- 1 | Relative backup

> For an absolute backup, the files go to their original place. Add -u, to overwrite the existing files.

```bash
[root]# cpio -ivF home.A.cpio
[root]# cpio -iuvF home.A.cpio
```

- 2 | Absolute backup

> And here, the slash at the beginning of the paths is removed. The files are restored into the current directory, where the -d option creates the directories.

```bash
[root]# cpio --no-absolute-filenames -divuF home.A.cpio
```

- 3 | Absolute backup, relative restoration

## Restore a single file

layout: terminal
kicker: cpio

> To restore a particular file, create a list that contains its name, give this list to the -E option, and then delete it.

```bash
[root]# echo "/etc/passwd" > tmp
[root]# cpio -iuE tmp -F etc.A.cpio
[root]# rm -f tmp
```

- 1 | Create the list

- 2 | Restore

- 3 | Delete the list

## Compress during or after the backup?

layout: cards
kicker: Compression
chapter: The compression utilities

> Let's finish with the compression. Using it during a backup has some drawbacks. The backup and the restoration are longer,

- fa-hourglass-half | **Longer** | To back up and to restore

> and it is impossible to add files to the backup.

- fa-ban | No **additions** | To a compressed backup

> So it is better to make the backup, and to compress it afterwards.

- fa-list-ol | Back up **first** | And then, compress

## Compress a file

layout: terminal
kicker: Compression

> The gzip command compresses a file, which receives the .gz extension. It keeps the same rights and the same dates.

```bash
$ gzip usr.tar
$ ls
usr.tar.gz
```

- gzip | Faster

> The bzip2 command also compresses a file, with the .bz2 extension. Its compression is better, but it takes longer.

```bash
$ bzip2 usr.cpio
$ ls
usr.cpio.bz2  usr.tar.gz
```

- bzip2 | Smaller files

## Decompress a file

layout: terminal
kicker: Compression

> The gunzip command decompresses a file compressed by gzip, and removes its extension.

```bash
$ gunzip usr.tar.gz
$ ls
usr.cpio.bz2  usr.tar
```

- gunzip | For `gzip` files

> And bunzip2 does the same for bzip2.

```bash
$ bunzip2 usr.cpio.bz2
$ ls
usr.cpio  usr.tar
```

- bunzip2 | For `bzip2` files

## Other extensions

layout: options
kicker: Decompression

> These commands also recognize some other extensions. For gunzip, a dot, a dash or an underscore, followed by z.

- gunzip | `.z` `-z` `_z`

> And for bunzip2, the short extensions of the compressed tar archives.

- bunzip2 | `.bz` `.tbz2` `.tbz`

## End of the chapter

layout: end
subtitle: Next chapter: system startup

> This chapter is now finished, and you can back up, check, compress and restore your data. In the next chapter, we will see how the system starts.

> Thank you for watching, and see you there!
