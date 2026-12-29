---
title: File systems: file names, types and links
course: Rocky Linux Academy · Admin Guide · Chapter 7
voice: af_heart
speed: 1.0
pronounce: ls = L-S, ln = L-N, inode = I-node, inodes = I-nodes, ASCII = ask-ee, tar = tar, cpio = C-P-I-O, gzip = G-zip, .jpg = dot jay-peg, FIFO = fie-foe, tty0 = T-T-Y zero, sda = S-D-eh, passwd = pass W-D, slink1 = S-link 1, Afile = eh file, -al = eh L
---

# File systems: file names, types and links

Video version of `decks/admin_guide/07-file-systems.md`, part 5: naming, details of a file, types of files, and links.

## The file system

layout: cover
subtitle: Part 5: file names, types and links
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this fifth part about file systems, we will see how to name the files, which types of files exist, and how to create links.

## The rules

layout: list
kicker: File naming convention
chapter: File names

> To find your way through the tree, it is important to respect the naming rules. The name of a file can have up to 255 characters.

- 255 | **Characters** maximum

> All the characters can be used, except the slash.

- / | The only **forbidden** visible character

> Uppercase and lowercase letters are different.

- Aa | **Uppercase** and lowercase are different

> And a dot at the beginning of the name hides the file from a simple ls.

- fa-eye-slash | A **dot** first | A hidden file

## Avoid the spaces

layout: terminal
kicker: File naming convention

> If a name contains spaces, it must be enclosed in quotation marks.

```bash
[root]# mkdir "working dir"
```

- fa-quote-left | Quotation marks | Around the spaces

> It works, but it is a best practice to avoid the spaces, and to replace them with underscores.

```bash
[root]# mkdir working_dir
```

- _ | Underscores | A best practice

## Extensions

layout: options
kicker: File naming convention

> In the Linux world, most extensions are not required. But there are some agreements, to recognize the files. In C language, .c is a source file, .h, a header file, and .o, an object file.

- .c, .h, .o | C language: source, header, object

> The archives end with .tar or .cpio, the name of their utility.

- .tar, .cpio | Archive | made with `tar` or `cpio`

> A file compressed with gzip ends with .gz, and a compressed tar archive, with .tgz.

- .gz | Compressed with `gzip`

- .tgz | `tar` archive, compressed with `gzip`

> And .html is a web page.

- .html | Web page

## The details of a file

layout: terminal
kicker: Details of a file name
chapter: Details of a file

> The ls command, with these options, displays many details about a file. First, the inode number, which identifies the file.

```bash
$ ls -liah /usr/bin/passwd
266037 -rwsr-xr-x 1 root root 90K May 15 2026 /usr/bin/passwd
```

- 266037 | Inode number

> The next character is the type of the file. A dash means that it is an ordinary file. The 9 other characters are the access rights.

- -rwsr-xr-x | Type and rights

> Then comes the number of hard links. For a directory, it depends on the number of its subdirectories.

- 1 | Hard links

> And finally, the owner, the group, the size, the date of the last update, and the name.

- root root | Owner and group

## The types of files

layout: options
kicker: Details of a file name
chapter: Types of files

> There are seven types of files. The dash represents an ordinary file, whatever it contains: text, a program, or data.

- - | Ordinary file

> The letter d represents a directory.

- d | Directory

> The letters b and c represent the devices: the block devices, such as the disks, and the character devices, such as the keyboard.

- b | Block device | disks, USB keys

- c | Character device | keyboard, mouse

> The letters s and p are for the communication files: the sockets and the pipes.

- s | Socket

- p | Pipe

> And the letter l is for the soft links.

- l | Soft link

## The dot and the double dot

layout: terminal
kicker: Directories

> In each directory, there are two hidden entries. The dot is the current directory. It is useful to execute a script from this directory.

```bash
$ ./script.sh
```

- . | The current directory

> And the double dot is the directory one level above.

```bash
$ cd /etc
$ cd ..
$ pwd
/
```

- .. | The directory above

## Special files

layout: terminal
kicker: Special files

> To communicate with the peripherals, Linux uses special files. They do not contain data, but they specify how to access the device.

> There are two modes. The block mode, here with a disk,

```bash
$ ls -l /dev/sda
brw-rw----. 1 root disk 8, 0 Dec 29 10:23 /dev/sda
```

- b | Block mode | A disk

> and the character mode, here with a terminal.

```bash
$ ls -l /dev/tty0
crw--w----. 1 root tty 4, 0 Dec 29 10:23 /dev/tty0
```

- c | Character mode | A terminal

## Communication files

layout: cards
kicker: Pipes and sockets

> The communication files allow the processes to exchange information. With a pipe file, a process writes information, and another one reads it, in the same order: first in, first out. After the reading, the information is no longer accessible.

- fa-arrow-right-long | **Pipe** file | One way: first in, first out

> With a socket file, the communication goes in both directions, between local processes.

- fa-right-left | **Socket** file | In both directions

## Two types of links

layout: cards
kicker: Link files
chapter: Links

> The links give several names to the same file. There are two types of links. The soft link, or symbolic link, is similar to a shortcut in Windows. It points to the name of the original file.

- fa-link | **Soft** link | Points to a name, like a shortcut

> The hard link, or physical link, is another name for the same inode. So all the hard links share the contents, the rights and the dates.

- fa-equals | **Hard** link | Another name for the same inode

## A soft link

layout: terminal
kicker: Link files

> To create a soft link, use the ln command, with the -s option. The first argument is the original file, and the second one, the link.

```bash
[root]# touch /root/Afile
[root]# ln -s /root/Afile /root/slink1
[root]# ls -l /root/slink1
lrwxrwxrwx. 1 root root 11 Dec 29 10:23 /root/slink1 -> /root/Afile
```

> The type is l, all the rights are displayed, and the arrow shows the original file. But the rights that really apply are those of the original file.

## When the original file is deleted

layout: terminal
kicker: Link files

> If the original file is deleted, the soft link still exists, but it points to nothing. In the terminal, the ls command displays its name in red.

```bash
[root]# rm -f /root/Afile
[root]# ls -l /root/slink1
lrwxrwxrwx. 1 root root 11 Dec 29 10:23 /root/slink1 -> /root/Afile
[root]# cat /root/slink1
cat: /root/slink1: No such file or directory
```

## Inside a soft link

layout: split
kicker: Link files

> On this diagram, the link and the original file have two different inodes. And the data of the link is only the path to the original file.

![The link read has the inode 21, whose data points to the file letter, inode 15](../../decks/admin_guide/images/07-file-systems-010.png)

- fa-2 | Two **inodes** | The link has its own

- fa-route | A **path** | The data of the link

## A hard link

layout: terminal
kicker: Link files

> Without an option, the ln command creates a hard link.

```bash
[root]# ls -li /home/paul/letter
666 -rwxr--r--. 1 root root ... letter
[root]# ln /home/paul/letter /home/jack/read
[root]# ls -li /home/*/*
666 -rwxr--r--. 2 root root ... /home/jack/read
666 -rwxr--r--. 2 root root ... /home/paul/letter
```

- 666 | The same inode

> Both files have the same inode number, and the number of links is now 2.

- 2 | Two hard links

## Inside a hard link

layout: split
kicker: Link files

> Here, there are two names in the directories, but only one inode, and only one copy of the data. If you delete one of the names, the file still exists under the other one.

![The names letter and read have the same inode, 15](../../decks/admin_guide/images/07-file-systems-009.png)

- fa-2 | Two **names** | `letter` and `read`

- fa-1 | One **inode** | And one copy of the data

## The limits of the hard links

layout: terminal
kicker: Link files

> A hard link cannot point to another file system, because an inode number is only unique within its own file system. And it cannot be used for a directory.

```bash
[root]# ln /etc/ /root/etc_hardlink
ln: /etc/: hard link not allowed for directory
```

- fa-hard-drive | Same **file system** | Only

- fa-ban | No **directories**

## Up next

layout: end
subtitle: Part 6: access rights

> You now know the types of files, and the two types of links. In the next and last part of this chapter, we will manage the access rights.

> Thank you for watching!
