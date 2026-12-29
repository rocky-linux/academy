---
title: File systems: tree structure and mounts
course: Rocky Linux Academy · Admin Guide · Chapter 7
voice: af_heart
speed: 1.0
pronounce: FHS = F-H-S, /etc/fstab = et-see F-S-tab, umount = U-mount, /boot = boot, /root = root, /home = home, /usr/bin = user bin, /usr/sbin = user S-bin, /usr = user, /bin = bin, /sbin = S-bin, /lib = lib, /var = var, /etc = et-see, /opt = opt, /dev = dev, /proc = prock, /sys = siss, /run = run, /srv = S-R-V, /tmp = temp, /mnt = M-N-T, /media = media, UUID = U-U-I-D, USB = U-S-B, fsck = F-S-check, lsblk = L-S-block, sda7 = S-D-eh 7, swap = swop, -a = eh
---

# File systems: tree structure and mounts

Video version of `decks/admin_guide/07-file-systems.md`, part 4: the directories, /etc/fstab, mount and umount.

## The file system

layout: cover
subtitle: Part 4: tree structure and mounts
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this fourth part about file systems, we will explore the tree structure of Linux, and learn how to mount a file system in it.

## A tree of directories

layout: split
kicker: Organization of a file system
chapter: The tree structure

> By definition, a file system is a tree structure of directories, built from a root directory.

![The root directory, which contains directories, which contain directories and files](../../decks/admin_guide/images/07-file-systems-008.png)

- fa-folder-tree | A **tree** | From the root directory

> A logical device can only contain one file system.

- fa-hard-drive | One **device** | One file system

## Everything is a file

layout: cards
kicker: Organization of a file system

> In Linux, everything is a file. A text document, of course, but also a directory, a program, a partition, the screen, or the keyboard.

- fa-file | **Everything** is a file | Document, disk, keyboard, ...

> Linux meets the FHS, the Filesystem Hierarchy Standard, which defines the names of the folders and their roles. The hier manual page describes it.

- fa-book | A standard: the **FHS** | `man hier`

## The directories of the system

layout: options
kicker: Organization of a file system

> Let's visit the main directories. The slash is the root directory. It contains all the others.

- / | The root directory

> /boot contains the files related to the system startup.

- /boot | Files related to the system startup

> /usr contains the programs and their data. The commands are in /usr/bin, the system administration commands in /usr/sbin, and the shared libraries in /usr/lib.

- /usr/bin | Commands

- /usr/sbin | System administration commands

- /usr/lib | Shared libraries, kernel modules

> You will also see /bin, /sbin and /lib. Today, they are only links to the same directories in /usr.

- /bin, /sbin, /lib | Links to the same directories in `/usr`

## The directories of the users

layout: options
kicker: Organization of a file system

> /home contains the data of the users. But the login directory of the administrator is /root.

- /home | User data

- /root | Login directory of the administrator

> /tmp is for the temporary files, and /etc, for the configuration files.

- /tmp | Temporary files

- /etc | Configuration files

> /var contains the files whose size changes, such as the logs. /opt is specific to some installed applications, and /srv contains the data of the services.

- /var | Variable files, such as the logs

- /opt | Specific to installed applications

- /srv | Data of the services

## Mount points and virtual files

layout: options
kicker: Organization of a file system

> /mnt is used to mount a file system temporarily, and /media, to mount the removable media.

- /mnt | Temporary mounts

- /media | Removable media

> The other ones do not contain ordinary files. /dev contains the special device files.

- /dev | Special device files

> /proc and /sys are virtual file systems, which represent the processes, the kernel and the hardware.

- /proc, /sys | Virtual file systems

> And /run contains the data of the running services. It is empty at each startup.

- /run | Data of the running services

## Before mounting

layout: cards
kicker: Mounts
chapter: Mounts

> Mounting a file system means attaching it to a directory of the tree, called the mount point. Only the administrator can do it.

- fa-user-shield | Who? | The **administrator**

> If the directory is not empty, its contents are not deleted. They are only hidden.

- fa-eye-slash | Not empty? | The contents are **hidden**

> You must not be under the mount point during a mount or an unmount.

- fa-person-walking | Where? | **Not** under the mount point

> And the mount points to be mounted automatically at startup must be entered in the /etc/fstab file.

- fa-power-off | At startup | In `/etc/fstab`

## The /etc/fstab file

layout: terminal
kicker: Mounts
chapter: The /etc/fstab file

> The /etc/fstab file is read at the system startup. Each file system to be mounted is described on a single line. The fields are separated by spaces, or tabs, and the lines are read in order.

```bash
$ cat /etc/fstab
/dev/mapper/rl-root     /       xfs     defaults        0 0
UUID=46...92            /boot   xfs     defaults        0 0
/dev/mapper/rl-home     /home   xfs     defaults        0 0
/dev/mapper/rl-swap     none    swap    defaults        0 0
```

## The six fields

layout: options
kicker: /etc/fstab

> There are six fields. The device, by its name or its unique identifier, the mount point, and the type of the file system.

- 1 | Device | `/dev/sda1`, `UUID=...`

- 2 | Mount point | absolute path, except for swap

- 3 | Type of the file system | `xfs`, `ext4`, `swap`

> Then come the mount options, such as defaults, or ro, for read-only.

- 4 | Options | `defaults`, `ro`

> The fifth field enables the backup by an old command, dump. It is usually 0.

- 5 | Backup with `dump` | 0: no, 1: yes

> And the last one is the order of the checks by fsck: 0 for no check, 1 for the root file system, and 2 for the others.

- 6 | Order of the checks | 0: no check, 1: root, 2: others

## Mount without rebooting

layout: terminal
kicker: /etc/fstab

> The mount command, with the -a option, mounts all the file systems of /etc/fstab. It is a good way to check your changes before the next reboot.

```bash
[root]# mount -a
```

- -a | All | From `/etc/fstab`

> And to find the unique identifier of a partition, or UUID, use the lsblk command.

```bash
[root]# lsblk -o name,uuid
```

- UUID | Universally Unique Identifier

## Removable disks

layout: terminal
kicker: /etc/fstab

> We do not recommend entering a USB key or a removable disk in /etc/fstab. If it is unplugged, the system does not find it at the next startup, and may fail to boot.

> Use a temporary mount instead. Create a mount point, and mount the USB key.

```bash
[root]# mkdir /mnt/usb
[root]# mount -t vfat /dev/sdb1 /mnt/usb
[root]# ls /mnt/usb
```

- 1 | Mount it, use it

> When you no longer need it, unmount it before unplugging it.

```bash
[root]# umount /mnt/usb
```

- 2 | Unmount it, unplug it

## The mount command

layout: terminal
kicker: Mounts
chapter: mount and umount

> So, the mount command mounts a device in a directory of the tree.

```bash
mount [-option] [device] [directory]
```

> Here, the partition sda7 is mounted on /home.

```bash

[root]# mount /dev/sda7 /home
```

> Alone, the mount command displays all the mounted file systems.

```bash
[root]# mount
```

## The options of mount

layout: options
kicker: mount

> The -t option indicates the type of the file system, and -a mounts all those of /etc/fstab.

- -t | Type of the file system

- -a | Mount all the file systems of `/etc/fstab`

> With -r, the file system is mounted read-only, and with -w, read and write. This is the default.

- -r | Read-only | the same as `-o ro`

- -w | Read and write | default, the same as `-o rw`

> And the -o option is followed by a list of options, separated by commas.

- -o | List of options | `remount`, `ro`, ...

## The umount command

layout: terminal
kicker: Mounts

> The umount command unmounts a file system. Be careful, there is no letter N after the U! You can give the mount point, or the device.

```bash
[root]# umount /home
[root]# umount /dev/sda7
```

> If somebody is still under the mount point, the unmount fails: the target is busy.

```bash

[root]# umount /home
umount: /home: target is busy.
```

- fa-ban | Busy | Leave the directory first

## The options of umount

layout: options
kicker: umount

> The -r option remounts the file system as read-only, if the unmount fails.

- -r | If it fails, remount as read-only

> The -f option forces the unmount.

- -f | Force the unmount

> And the -a option unmounts all the file systems, except the virtual ones, such as /proc.

- -a | Unmount all the file systems

## Up next

layout: end
subtitle: Part 5: files and links

> You now know your way around the tree of Linux, and you can mount a file system. In the next part, we will look at the types of files, and at the links.

> Thank you for watching!
