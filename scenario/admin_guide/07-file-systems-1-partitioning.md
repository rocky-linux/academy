---
title: File systems: partitioning
course: Rocky Linux Academy · Admin Guide · Chapter 7
voice: af_heart
speed: 1.0
pronounce: LVM = L-V-M, MBR = M-B-R, GPT = G-P-T, SCSI = scuzzy, SATA = say-ta, IDE = I-D-E, fdisk = F-disk, cfdisk = C-F-disk, parted = part-ed, gparted = G-part-ed, udev = U-dev, /dev = dev, sda5 = S-D-eh 5, sda1 = S-D-eh 1, hda5 = H-D-eh 5, hda = H-D-eh, sda = S-D-eh
---

# File systems: partitioning

Video version of `decks/admin_guide/07-file-systems.md`, part 1: partitions, device names, fdisk, parted and cfdisk.

## The file system

layout: cover
subtitle: Part 1: partitioning
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this chapter, you will learn how to work with file systems. This first part is about the partitions of a disk.

## Objectives

layout: list
kicker: The file system

> In this chapter, future Linux administrators will learn how to manage partitions on a disk,

- fa-chart-pie | Manage **partitions** | On a disk

> use LVM for a better use of the disk resources,

- fa-layer-group | Use **LVM** | For a better use of the disks

> and provide users with a file system, and manage the access rights.

- fa-user-lock | Provide a **file system** | And manage the access rights

> You will also discover how the tree structure is organized, and the different types of files.

- fa-folder-tree | Discover the **tree** | And the types of files

## Why partition a disk?

layout: cards
kicker: Partitioning
chapter: Partitioning

> Partitioning allows the installation of several operating systems on a disk, because they cannot live together on the same logical drive.

- fa-window-restore | Several **systems** | One logical drive each

> It also allows the data to be separated logically, for security, or to optimize the access, for example.

- fa-table-columns | Separate the **data** | Security, optimization, ...

> The division of the disk is recorded in the partition table. With the MBR format, it is stored in the first sector of the disk: the Master Boot Record.

- fa-table | The partition **table** | In the first sector (`MBR`)

## Four primary partitions

layout: split
kicker: Partitioning

> With an MBR partition table, the same physical disk can be divided into a maximum of four partitions. Here, they are four primary partitions, also called main partitions.

![A physical disk divided into four primary partitions](../../decks/admin_guide/images/07-file-systems-001.png)

- fa-chart-pie | **4** partitions maximum | With an `MBR` table

> The largest physical disk that this table can recognize is 2 terabytes.

- fa-hard-drive | **2 TB** maximum | For the disk

## The extended partition

layout: split
kicker: Partitioning

> To go further, one of the four partitions can be an extended partition. There can be only one per physical disk.

![Three primary partitions, and one extended partition that contains logical partitions](../../decks/admin_guide/images/07-file-systems-002.png)

- fa-1 | Only **one** | Extended partition per disk

> It cannot be formatted, or contain data directly. It can only contain logical partitions.

- fa-box-open | Logical partitions | Its only contents

## Names of the disks

layout: options
kicker: Naming conventions
chapter: Names of the devices

> In the world of Linux, everything is a file, even the disks. The SCSI, SATA and USB disks are named sd, followed by a letter: a for the first one, b for the second one, and so on.

- /dev/sd[a-z] | SCSI, SATA and USB disks

> The old IDE disks were named hd, and the virtual disks, vd.

- /dev/hd[a-d] | IDE disks | on old systems

- /dev/vd[a-z] | Virtual disks

> The optical drive is sr0, or cdrom, and the floppy disks start with fd.

- /dev/sr0 | Optical drive | or `/dev/cdrom`

- /dev/fd[0-7] | Floppy disks

> There are names for the printers too: those with 25 pins, and the USB ones.

- /dev/lp[0-2...] | Printers with 25 pins

- /dev/usb/lp[0-15] | USB printers

## The /dev directory

layout: cards
kicker: Naming conventions

> The Linux kernel contains the drivers for most hardware devices.

- fa-microchip | The **kernel** | Contains the drivers

> What we call devices are the files, stored in /dev, that identify the hardware detected.

- fa-folder | `/dev` | One file for each device

> The service called udev is responsible for applying the naming conventions to the devices it detects.

- fa-tag | `udev` | Applies the naming rules

## Number of a partition

layout: split
kicker: Naming conventions

> The number after the name of the disk indicates a partition. On this diagram of an old IDE disk, hda, the primary and extended partitions are numbered from 1 to 4.

![The partitions of the disk hda, from hda1 to hda7](../../decks/admin_guide/images/07-file-systems-003.png)

- 1 - 4 | Primary, extended | `hda1` to `hda4`

> With an MBR partition table, number 5 is always the first logical partition: hda5 here, or sda5 on a more recent disk.

- 5 | First **logical** partition | `hda5`, or `sda5`

## The fdisk command

layout: terminal
kicker: Partition a disk
chapter: The commands

> There are at least two commands for partitioning a disk: fdisk and cfdisk. Both have an interactive menu, and the one of cfdisk is easier to use.

> But fdisk is very useful to list all the disks and their partitions, with the -l option. You can also specify a disk.

```bash
$ sudo fdisk -l
$ sudo fdisk -l /dev/sdc
```

- -l | List | Disks and partitions

> The old versions of fdisk only supported the MBR partition tables. Today, it also supports GPT, the format of the disks larger than 2 terabytes.

- fa-table | Tables | `MBR` and `GPT`

## The parted command

layout: terminal
kicker: Partition a disk

> The parted command, for partition editor, is also able to partition a disk. It can be used either on the command line, or interactively. And it can try to recover a deleted partition.

```bash
parted [-l] [device]
```

> The -l option lists all the disks.

- -l | List | Disks and partitions

> Under a graphical interface, there is the very complete gparted tool.

- fa-desktop | `gparted` | Graphical interface

## The interactive mode of parted

layout: options
kicker: parted

> Alone, the parted command starts an interactive mode, with its own commands. The help command, or an incorrect one, displays them.

- help | Display the commands

> The print all command has the same result as parted -l.

- print all | The same result as `parted -l`

> And quit returns to the prompt.

- quit | Return to the prompt

## The cfdisk command

layout: terminal
kicker: Partition a disk

> The cfdisk command is used to manage the partitions of the device given as an argument. In its menu, you can create, delete or resize a partition, and change its type.

```bash
$ sudo cfdisk /dev/sda
                            Disk: /dev/sda
          Size: 16 GiB, 17179869184 bytes, 33554432 sectors
                  Label: dos, identifier: 0xcf173747

    Device      Boot     Start       End   Sectors   Size  Id Type
>>  /dev/sda1   *         2048   2099199   2097152     1G  83 Linux
    /dev/sda2          2099200  33554431  31455232    15G  8e Linux LVM

 Filesystem: xfs
 Mountpoint: /boot (mounted)

 [Bootable]  [ Delete ]  [ Resize ]  [  Quit  ]  [  Type  ]
 [  Help  ]  [  Write ]  [  Dump  ]
```

> Nothing is changed on the disk until you choose Write.

## Prepare a disk

layout: list
kicker: Without LVM
chapter: Prepare a disk

> Without LVM, the preparation of a disk goes through five steps. First, set up the physical disk. Then, divide it into partitions.

- 1 | Set up the physical **disk**

- 2 | Create the **partitions** | A division of the disk

> The third step is the creation of the file systems. They allow the operating system to manage the files, the tree structure, and the rights.

- 3 | Create the **file systems** | Files, tree, rights

> Then, mount these file systems, to register them in the tree structure.

- 4 | **Mount** them | In the tree structure

> And finally, manage the user access.

- 5 | Manage the user **access**

## Up next

layout: end
subtitle: Part 2: LVM

> You can now divide a disk into partitions. In the next part, we will see a more flexible solution: the Logical Volume Manager, or LVM.

> Thank you for watching!
