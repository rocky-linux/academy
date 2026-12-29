---
title: Backup and restore: generalities
course: Rocky Linux Academy · Admin Guide · Chapter 9
voice: af_heart
speed: 1.0
pronounce: cpio = C-P-I-O, inode = I-node, pax = packs, dd = D-D
---

# Backup and restore: generalities

Video version of `decks/admin_guide/09-backups.md`, part 1: why, what and how to back up and restore.

## Backup and restore

layout: cover
subtitle: Part 1: generalities
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this chapter, you will learn how to back up and restore your data with Linux. In this first part, we will talk about methods, before using the commands.

## Objectives

layout: list
kicker: Backup and restore

> In this chapter, future Linux administrators will learn how to use the tar and cpio commands to make a backup,

- fa-box-archive | Make a **backup** | With `tar` and `cpio`

> check their backups, and restore data,

- fa-rotate-left | **Check** and **restore**

> and compress or decompress their backups.

- fa-file-zipper | **Compress** and decompress

## Why back up?

layout: cards
kicker: Introduction
chapter: Why back up?

> A backup protects you from several events. The destruction, and the deletion of the data, voluntary or not. The cause may be human, or technical, such as a virus.

- fa-explosion | **Destruction** | Voluntary or not

- fa-trash | **Deletion** | Voluntary or not

> And the loss of integrity, when the data becomes unusable.

- fa-file-circle-xmark | **Integrity** | The data is unusable

> No system is infallible, and no human is infallible. So the data must be backed up, to be able to restore it after a problem.

## Take care of the media

layout: cards
kicker: Introduction

> The backup media should be kept in another room, or in another building. That way, a disaster does not destroy both the server and its backups.

- fa-building | Another **building** | Or another room, at least

> And the administrator must regularly check that the media are still readable.

- fa-magnifying-glass | Regular **checks** | Is the media still readable?

## A word about the device

layout: quote
kicker: Introduction

> Throughout this chapter, the word device means the place where the backup is written, or read when restoring. It can be either an external media, or a local file.

- fa-hard-drive | An external **media**

- fa-file | A local **file**

## Backup or archive?

layout: cards
kicker: Generalities
chapter: Backup methods

> There are two principles: the backup, and the archive. The backup preserves the source of information after the operation.

- fa-copy | **Backup** | The source is preserved

> The archive destroys it.

- fa-box-archive | **Archive** | The source is destroyed

## Ask the right questions

layout: cards
kicker: The process

> Backups require a lot of discipline and rigor. Ask yourself some questions. What should be backed up, on which medium, and with which method?

- fa-circle-question | **What?** | And with which method?

- fa-compact-disc | On which **medium**?

> How many copies, how often, and how long will it take?

- fa-clone | How **many** copies?

- fa-calendar-days | How **often**? | And how long will it take?

> Will it be automatic, or manual? And where, and for how long, will the backups be kept?

- fa-robot | **Automatic**, or manual?

- fa-warehouse | Kept **where**? | And for how long?

## Backup methods

layout: options
kicker: Generalities

> There are four methods. A complete backup contains one or more file systems: the system, the data, the utilities.

- Complete | One or more **file systems**

> A partial backup contains only some files, such as the configurations.

- Partial | One or more **files**

> A differential backup contains the files modified since the last complete backup.

- Differential | Files modified since the last **complete** backup

> And an incremental backup, those modified since the last backup, whatever it is.

- Incremental | Files modified since the last **backup**

## When?

layout: cards
kicker: Generalities

> A backup can be done at a given time, before a system update, for example.

- fa-calendar-check | At a given **time** | Before an update

> Or it can be periodic: daily, weekly, or monthly.

- fa-calendar-days | **Periodic** | Daily, weekly, monthly

> There is no point in backing up, every day, data that only changes every month.

- fa-lightbulb | The right **rhythm** | The one of the changes

## Restoration methods

layout: cards
kicker: Generalities
chapter: Restoration

> It is possible to restore a whole backup, or only a part of it: a part of a tree, or some files.

- fa-folder-tree | **Complete** restoration | Whole trees

- fa-file | **Selective** restoration | Some files

> But the files created after the backup are not deleted by the restoration. To recover a directory as it was, it is necessary to delete its contents first.

- fa-triangle-exclamation | **Newer** files | They are not deleted

## The tools

layout: cards
kicker: Generalities
chapter: The tools

> There are many utilities to make backups. Some are provided by software editors, others are graphical, and others work on the command line. We will use two commands: tar and cpio.

- fa-screwdriver-wrench | Many **tools** | Editors, graphical, command line

> The tar command is easy to use, and allows you to add files to an existing backup.

- fa-box-archive | `tar` | Easy, and can add files

> The cpio command retains the owners, the groups, the dates and the rights. It skips the damaged files, and can back up a complete file system.

- fa-boxes-packing | `cpio` | Keeps everything, skips damaged files

## Name your backups

layout: options
kicker: Naming convention

> With a naming convention, you know the contents of a backup file at once, and you avoid hazardous restorations. The name should give the directory, and the utility used.

- home | Name of the **directory**

- tar | **Utility** used

> And also the options, and the date.

- A | **Options** used

- 2026-12-29 | **Date**

## Extensions are for humans

layout: quote
kicker: Naming convention

> Under Linux, the extensions are not required: they are for the human operator. If you see .tar.gz, or .tgz, you know how to deal with the file.

- fa-user | `.tar.gz` or `.tgz` tells you what to do

## What is in a backup?

layout: list
kicker: Generalities

> Besides the contents of the files, a backup contains their names, their owners, and their size,

- fa-file | **Name**, contents, size

- fa-user | **Owner**

> their permissions, and the date of the last modification.

- fa-lock | **Permissions**

- fa-calendar-days | **Date** of modification

> But one thing is missing: the inode number.

- fa-ban | No **inode** number

## Where to store it?

layout: cards
kicker: Storage modes

> There are two storage modes: a file on a disk,

- fa-file | A **file** on a disk

> or directly a device, such as a tape.

- fa-tape | A **device**

## Up next

layout: end
subtitle: Part 2: create a backup with tar

> You now know the principles of a good backup. In the next part, we will create our first backups, with the tar command.

> Thank you for watching!
