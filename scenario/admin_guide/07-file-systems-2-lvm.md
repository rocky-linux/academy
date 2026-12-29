---
title: File systems: Logical Volume Manager (LVM)
course: Rocky Linux Academy · Admin Guide · Chapter 7
voice: af_heart
speed: 1.0
pronounce: LVM = L-V-M, PV = P-V, PVs = P-Vs, VG = V-G, LV = L-V, LVs = L-Vs, PE = P-E, PEs = P-Es, LE = L-E, RAID = raid, BIOS = bye-oss, pvcreate = P-V-create, vgcreate = V-G-create, lvcreate = L-V-create, pvscan = P-V-scan, pvs = P-V-S, vgs = V-G-S, lvs = L-V-S, pvdisplay = P-V-display, vgdisplay = V-G-display, lvdisplay = L-V-display, vgextend = V-G-extend, /dev = dev, /boot = boot, sdb = S-D-B
---

# File systems: Logical Volume Manager (LVM)

Video version of `decks/admin_guide/07-file-systems.md`, part 2: the Logical Volume Manager.

## The file system

layout: cover
subtitle: Part 2: Logical Volume Manager
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about file systems, we look at the Logical Volume Manager, better known as LVM.

## The limit of the partitions

layout: quote
kicker: Why LVM?
chapter: Why LVM?

> The size of a standard partition is fixed: once it is mounted, it cannot be adjusted dynamically. It can be expanded or shrunk with some techniques, but it is easy to lose data. On a server, this constraint is unacceptable.

- fa-lock | The capacity of a standard partition is **fixed**

## What LVM offers

layout: cards
kicker: Why LVM?

> LVM solves this problem. The capacity is more flexible, and the data can be moved online, while the system is running.

- fa-up-right-and-down-left-from-center | **Flexible** capacity

- fa-right-left | **Online** data movement

> The disks can be used in stripe mode, or as mirrored volumes, that is to say with a copy of the data.

- fa-bars-staggered | Disks in **stripe** mode

- fa-clone | **Mirrored** volumes

> And LVM can take snapshots of the volumes.

- fa-camera | Volume **snapshots**

## The principle

layout: stack
kicker: How it works
chapter: How it works

> The principle of LVM is very simple. A logical abstraction layer is added, between the file systems and the physical disks.

- fa-folder-tree | File systems | The files of the users

> The file systems are created on logical volumes, or LV, which are similar to partitions.

- LV | Logical volumes | Similar to partitions

> The logical volumes are built on top of a volume group, or VG, which is similar to a large disk.

- VG | Volume groups | Similar to a large disk

> And a volume group merges one or more physical volumes, or PV. These are the whole disks, the partitions, or the RAID arrays, prepared for LVM.

- PV | Physical volumes | Disks, partitions, or RAID arrays

## Physical extents

layout: split
kicker: How it works

> A physical volume is divided into physical extents, or PE. It is the smallest unit of storage that can be allocated. By default, its size is 4 megabytes, but you can specify another one.

![Two physical volumes merged into a volume group](../../decks/admin_guide/images/07-file-systems-004.png)

- PE | Physical extent | 4 MB by default

> A logical volume is made of logical extents, or LE. In the same volume group, they have the same size, and correspond one to one.

- LE | Logical extent | The same size

## Two warnings

layout: cards
kicker: How it works

> LVM has a disadvantage. If one of the physical volumes fails, all the logical volumes that use it are lost. So it is better to use LVM on RAID disks.

- fa-heart-crack | A disk **fails** | Use LVM on RAID disks

> And LVM is only managed by the operating system. So the computer needs at least one partition without LVM to boot.

- fa-power-off | To **boot** | A partition without LVM

## A word about storage units

layout: options
kicker: How it works

> Do not confuse the storage units. The smallest unit of a physical disk is the sector.

- Sector | A physical disk

> In a file system, it is the block. In Windows, it is called a cluster.

- Block | A file system | called cluster in Windows

> And in a RAID array, it is the chunk.

- Chunk | A RAID array

## Linear volumes

layout: split
kicker: The writing mechanism of LVM
chapter: Writing the data

> There are several mechanisms to write the data to a logical volume. By default, the volumes are linear.

![Linear volumes: two physical volumes, a volume group, and two logical volumes](../../decks/admin_guide/images/07-file-systems-005.png)

- fa-arrow-right-long | **Linear** volumes | One physical volume after the other

> The physical volumes are used one after the other. As you can see, a logical volume can be larger than each of the disks.

## Stripe mode

layout: split
kicker: The writing mechanism of LVM

> In stripe mode, the data is cut into pieces, distributed over several physical volumes.

![Volumes in stripe mode: the pieces 1 and 3 go to a disk, 2 and 4 to the other](../../decks/admin_guide/images/07-file-systems-006.png)

- fa-bars-staggered | **Stripe** mode | The pieces are distributed

> Here, pieces 1 and 3 are written to the first one, and pieces 2 and 4, to the second one.

## Mirrored volumes

layout: split
kicker: The writing mechanism of LVM

> With mirrored volumes, each piece is written to all the physical volumes. If one of them fails, there is still a copy.

![Mirrored volumes: the pieces 1 and 2 go to both disks](../../decks/admin_guide/images/07-file-systems-007.png)

- fa-clone | **Mirrored** volumes | A copy on each disk

## The LVM commands

layout: options
kicker: LVM commands
chapter: The LVM commands

> The LVM commands are easy to remember. They start with pv, vg or lv, for the physical volumes, the volume groups, and the logical volumes.

> Then comes the action. The commands scan, create, display, or remove an element.

- scan | `pvscan` | `vgscan` `lvscan`

- create | `pvcreate` | `vgcreate` `lvcreate`

- display | `pvdisplay` | `vgdisplay` `lvdisplay`

- remove | `pvremove` | `vgremove` `lvremove`

> The volume groups and the logical volumes can also be extended, or reduced.

- extend | `vgextend` | `lvextend`

- reduce | `vgreduce` | `lvreduce`

> And pvs, vgs and lvs display a summary.

- summary | `pvs` | `vgs` `lvs`

## The pvcreate command

layout: terminal
kicker: LVM commands

> The pvcreate command turns a partition into a physical volume.

```bash
[root]# pvcreate /dev/sdb1
  Physical volume "/dev/sdb1" successfully created.
```

- fa-chart-pie | A partition | `/dev/sdb1`

> You can also use a whole disk. In a virtual environment, for example, it makes the increase of the disk size easier.

```bash
[root]# pvcreate /dev/sdb
```

- fa-hard-drive | A whole disk | `/dev/sdb`

> And you can create several physical volumes at the same time.

```bash
[root]# pvcreate /dev/sd{b,c,d}1
```

> The -f option forces the creation, if the disk is already a physical volume. Use it with extreme caution!

- -f | Force | Be careful!

## The vgcreate command

layout: terminal
kicker: LVM commands

> The vgcreate command groups one or more physical volumes into a volume group. Give the name of the group first, then its physical volumes.

```bash
vgcreate <VG_name> <PV_name...> [option]
```

> Here, volume1 contains only one physical volume.

```bash

[root]# vgcreate volume1 /dev/sdb1
  Volume group "volume1" successfully created
```

- 1 | One physical volume

> And vg01 contains three of them.

```bash
[root]# vgcreate vg01 /dev/sd{b,c,d}1
```

- 3 | Three physical volumes

## The lvcreate command

layout: terminal
kicker: LVM commands

> The lvcreate command creates the logical volumes. The file systems are then created on them. This example creates a logical volume of 600 megabytes in the volume1 group.

```bash
[root]# lvcreate -L 600M -n VolLog1 volume1
  Logical volume "VolLog1" created.
```

> The capital -L option gives the size of the volume, and the -n option, its name.

- -L | Size | In `K`, `M` or `G`

- -n | Name

> Instead of a size, the lowercase -l option gives a number of physical extents.

- -l | Number of `PE` | Instead of the size

## Name of a logical volume

layout: terminal
kicker: LVM commands

> The logical volume is available in the /dev directory, under the name of its volume group. This file is a symbolic link, which points to the real device.

```bash
[root]# ls -l /dev/volume1/VolLog1
lrwxrwxrwx. 1 root root 7 Dec 29 10:23 /dev/volume1/VolLog1 -> ../dm-0
```

## Display the volumes

layout: terminal
kicker: LVM commands

> To view the information about the volumes, use the display commands. The pvdisplay command, for a physical volume,

```bash
[root]# pvdisplay /dev/sdb1
```

- PV | Physical volume

> vgdisplay, for a volume group,

```bash
[root]# vgdisplay volume1
```

- VG | Volume group

> and lvdisplay, for a logical volume.

```bash
[root]# lvdisplay /dev/volume1/VolLog1
```

- LV | Logical volume

## Prepare a disk with LVM

layout: options
kicker: With LVM
chapter: Prepare a disk with LVM

> With LVM, the preparation of a disk has three more steps. First, as before, set up the disk, and create the partitions.

- 1 | Set up the physical disk

- 2 | Create the partitions

> Then, create the physical volumes, the volume groups, and the logical volumes.

- 3 | Create the **physical volumes**

- 4 | Create the **volume groups**

- 5 | Create the **logical volumes**

> And finally, create the file systems, mount them, and manage the user access.

- 6 | Create the file systems

- 7 | Mount the file systems, and manage the user access

## Up next

layout: end
subtitle: Part 3: structure of a file system

> You now know the principle of LVM, and its main commands. In the next part, we will create a file system, and see what it is made of.

> Thank you for watching!
