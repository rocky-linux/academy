---
title: File systems: structure
course: Rocky Linux Academy · Admin Guide · Chapter 7
voice: af_heart
speed: 1.0
pronounce: inode = I-node, inodes = I-nodes, mkfs = make F-S, fsck = F-S-check, fsck.mode=force = F-S-check mode equals force, xfs_repair = X-F-S repair, XFS = X-F-S, ext4 = ext-4, ext2 = ext-2, NTFS = N-T-F-S, FAT32 = fat 32, BtrFS = butter-F-S, GRUB = grub, MBR = M-B-R, RAM = ram, swap = swop, /lost+found = lost and found
---

# File systems: structure

Video version of `decks/admin_guide/07-file-systems.md`, part 3: mkfs, boot sector, super block, inodes, data blocks and fsck.

## The file system

layout: cover
subtitle: Part 3: structure of a file system
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this third part about file systems, we will create a file system, see what it is made of, and repair it.

## What does a file system do?

layout: cards
kicker: Structure of a file system
chapter: The role of a file system

> A file system is in charge of several actions. It secures the access and modification rights to the files.

- fa-lock | Secure the **rights** | Access and modification

> It allows you to manipulate the files: to create, read, modify and delete them.

- fa-file-pen | **Manipulate** the files | Create, read, modify, delete

> It locates the files on the disk,

- fa-location-dot | **Locate** the files | On the disk

> and it manages the space of the partition.

- fa-chart-pie | Manage the **space** | Of the partition

## Many file systems

layout: quote
kicker: Structure of a file system

> Linux is able to use many file systems, such as ext4, BtrFS, or those of Windows, FAT32 and NTFS. On Rocky Linux, the default one is XFS.

- fa-hard-drive | `ext4`, `BtrFS`, `FAT32`, `NTFS`, ...

- fa-check | By default: `XFS`

## The mkfs command

layout: terminal
kicker: Structure of a file system
chapter: The mkfs command

> The mkfs command, for make file system, creates a Linux file system. The -t option indicates its type.

```bash
mkfs [-t fstype] filesys
```

- -t | Type of the file system

> Here, we create an ext4 file system on a partition.

```bash

[root]# mkfs -t ext4 /dev/sda1
```

> Without a file system, it is not possible to use the disk space.

- fa-triangle-exclamation | Required | To use the disk space

## The parts of a file system

layout: cards
kicker: Structure of a file system
chapter: The parts of a file system

> Each file system has the same structure, on each partition: a boot sector,

- fa-power-off | **Boot** sector | To start the system

> a super block,

- fa-id-card | **Super** block | Describes the file system

> an inode table,

- fa-table-list | **Inode** table | Describes the files

> and the data blocks.

- fa-cubes | **Data** blocks | The contents of the files

> The only exception is the swap partition, used by the virtual memory.

## The boot sector

layout: options
kicker: Boot sector
subtitle: 512 bytes: the first sector of a bootable disk

> The boot sector is the first sector of a bootable storage media. A sector has 512 bytes, and this one has three parts. The first 446 bytes contain the boot loader, such as GRUB, which will load the kernel.

- 446 bytes | Boot loader | `MBR`

> The next 64 bytes are the partition table, which records the partitions of the disk.

- 64 bytes | Partition table | `DPT`

> And the last two bytes determine whether the device can be used to boot.

- 2 bytes | Boot signature | `BRID`

## The super block

layout: list
kicker: Super block

> The super block is present on each partition, and describes the file system. It contains its name, its type, its status and its size,

- fa-id-card | The file **system** | Name, type, status, size

> the number of free blocks, and where to find them,

- fa-cubes | The free **blocks** | Number, and location

> and the information about the inodes: the size of their list, and the free ones.

- fa-table-list | The **inodes** | Size of the list, free inodes

## The inode table

layout: cards
kicker: Inode table

> The inode table consists of records, called inodes. Each file is managed by its inode, whose number is unique within the file system.

- fa-hashtag | One file, one **number** | Unique in the file system

> The inode contains the addresses of the data blocks that make up the file.

- fa-map-location-dot | The **addresses** | Of the data blocks

> In ext4, the size of this table is defined at its creation, and determines the maximum number of files. XFS creates its inodes when they are needed.

- fa-file-circle-plus | How many **files**? | Fixed with `ext4`, not with `XFS`

## Inside an inode

layout: list
kicker: Inode table

> What does an inode contain? Its number, the type of the file, and its access permissions.

- fa-hashtag | Number, type, permissions

> The identification numbers of the owner, and of the owner group.

- fa-user | Owner and owner group

> The number of links on this file, and its size, in bytes.

- fa-link | Number of links, and size

> Three dates: the last access, the last modification of the file, and the last modification of the inode itself.

- fa-calendar-days | Three dates

> And the pointers to the blocks that contain the pieces of the file. But not the name of the file!

- fa-map-location-dot | Pointers to the data blocks

## The data blocks

layout: quote
kicker: Data blocks

> The data blocks use the rest of the space of the partition. This area contains the catalogs of the directories, and the contents of the files.

- fa-folder | The catalogs of the **directories**

- fa-file-lines | The contents of the **files**

## A copy in memory

layout: list
kicker: Consistency
chapter: Consistency

> A copy of the super block and of the inode table is loaded in memory when the system starts. All the operations use this copy.

- fa-memory | A copy in **memory** | Used by all the operations

> When a user creates or modifies a file, this copy is updated first. Then, the system saves it to the disk periodically. The sync command does it immediately.

- fa-floppy-disk | Saved **periodically** | Or with the `sync` command

> And it is saved when the system stops.

- fa-power-off | Saved at **shutdown**

> But in the event of a sudden stop, the file system may lose its consistency, and data may be lost.

- fa-triangle-exclamation | A sudden **stop** | Data may be lost

## The fsck command

layout: terminal
kicker: Repair a file system
chapter: Repair a file system

> The fsck command checks the consistency of a file system. If there are errors, it proposes solutions to repair them. The partition must be unmounted.

```bash
[root]# fsck /dev/sda1
```

- fa-eject | Unmounted | Before the check

> After the repair, the files that have lost their name are attached to the /lost+found directory of the file system.

- fa-box-archive | `/lost+found` | Files without a name

> With XFS, fsck does nothing: the command is xfs_repair.

```bash
[root]# xfs_repair /dev/sda1
```

- fa-wrench | With `XFS` | `xfs_repair`

## Check the root partition

layout: terminal
kicker: Repair a file system

> The root partition is always mounted, so it is checked at startup. On older systems, an empty file named forcefsck was created at the root. Today, a kernel parameter replaces it: fsck.mode=force.

```bash
fsck.mode=force
```

> In the boot menu, press the E key, add this parameter at the end of the line that starts with linux, and start the system.

- 1 | Boot menu | Press `e`

- 2 | `linux` line | Add the parameter

- 3 | Start | `Ctrl` + `x`

## Up next

layout: end
subtitle: Part 4: organization of a file system

> You now know what a file system is made of. In the next part, we will explore the tree structure of Linux, and mount the file systems.

> Thank you for watching!
