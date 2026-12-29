---
title: User management: groups
course: Rocky Linux Academy · Admin Guide · Chapter 6
voice: af_heart
speed: 1.0
pronounce: groupadd = group-add, groupmod = group-mod, groupdel = group-dell, /etc/passwd = et-see pass W-D, /etc/shadow = et-see shadow, /etc/group = et-see group, /etc/gshadow = et-see G-shadow, /etc/skel = et-see skell, /etc/default/useradd = et-see default user-add, /etc/login.defs = et-see login defs, useradd = user-add, userdel = user-dell, UID = U-I-D, GID = G-I-D, GIDs = G-I-Ds, chgrp = C-H-group, -a = eh
---

# User management: groups

Video version of `decks/admin_guide/06-users.md`, part 1: generalities and group management.

## User management

layout: cover
subtitle: Part 1: groups
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this chapter, you will learn how to manage users. This first part is about the groups.

## Objectives

layout: list
kicker: User management

> In this chapter, future Linux administrators will learn how to add, delete or modify a group and a user,

- fa-users | **Groups** and **users** | Add, delete, modify

> understand the files associated with them, and change the owner or the group owner of a file.

- fa-file-lines | The associated **files** | And the owners of a file

> They will also learn how to secure user accounts,

- fa-lock | **Secure** the accounts | Passwords and expiry

> and how to change identity.

- fa-user-secret | Change **identity** | The `su` command

## Primary and supplementary groups

layout: cards
kicker: Generalities
chapter: Generalities

> Each user must have a group, which is called the user's primary group.

- fa-user | **Primary** group | Each user must have one

> Several users can be part of the same group.

- fa-users | A shared group | Several users can be part of it

> The groups other than the primary group are called the user's supplementary groups. A user can be invited into one or more of them.

- fa-user-plus | **Supplementary** groups | One or more invitations

## Two unique numbers

layout: cards
kicker: Generalities

> Groups and users are managed by their unique numerical identifiers. The UID is the user identifier.

- fa-user | `UID` | User IDentifier

> The GID is the group identifier.

- fa-users | `GID` | Group IDentifier

> The kernel recognizes these numbers, and not the names. So the super administrator is not necessarily the user named root: it is the user whose UID is 0.

- fa-crown | `uid=0` | The super administrator

## The files of users and groups

layout: options
kicker: Generalities

> Here are the files related to users and groups. The accounts are in /etc/passwd and /etc/shadow,

- /etc/passwd | The users

- /etc/shadow | The security information of the users

> and the groups, in /etc/group and /etc/gshadow.

- /etc/group | The groups

- /etc/gshadow | The security information of the groups

> The others are used when a user is created: /etc/skel, /etc/default/useradd, and /etc/login.defs. We will come back to all of them.

- /etc/skel/ | The template of the login directories

- /etc/default/useradd | The default values of a new user

- /etc/login.defs | The settings of the accounts

## Always use the administration commands

layout: quote
kicker: Danger!

> Be careful: you should always use the administration commands, instead of manually editing these files.

- fa-triangle-exclamation | Do not edit the files **manually**

## The groupadd command

layout: terminal
kicker: Group management
chapter: Create a group

> The groupadd command adds a group to the system.

```bash
groupadd [-f] [-g GID] group
```

> Here, we create GroupB, with the GID 1012.

```bash

$ sudo groupadd -g 1012 GroupB
```

> It adds a line to /etc/group, and another one to /etc/gshadow.

- fa-file-lines | Two files | `/etc/group` and `/etc/gshadow`

## The options of groupadd

layout: options
kicker: groupadd

> The -g option specifies the GID of the group to create.

- -g GID | The `GID` of the group to create

> With the -f option, the system chooses a GID, if the one specified by -g already exists.

- -f | The system chooses, if this `GID` already exists

> And the -r option creates a system group. Its GID is between two values, defined in the /etc/login.defs file.

- -r | Create a system group | From `SYS_GID_MIN` to `SYS_GID_MAX`

## Name a group

layout: list
kicker: groupadd

> There are some rules for naming a group. Do not use accents or special characters.

- fa-font | No **accents** | Or special characters

> And the name must be different from the name of an existing user, or of a system file.

- fa-clone | A **different** name | From the users and the system files

> By the way, under Debian, the administrator should use the addgroup and delgroup commands.

- fa-brands fa-debian | Under Debian | `addgroup` and `delgroup`

## The groupmod command

layout: terminal
kicker: Group management
chapter: Modify a group

> The groupmod command allows you to modify an existing group.

```bash
groupmod [-g GID] [-n name] group
```

> The -g option gives a new GID to the group.

```bash

$ sudo groupmod -g 1016 GroupP
```

- -g | New `GID`

> And the -n option gives it a new name. Here, GroupB becomes GroupC.

```bash
$ sudo groupmod -n GroupC GroupB
```

- -n | New name

> It is possible to change the name, the GID, or both simultaneously.

## The files of the group

layout: terminal
kicker: groupmod

> But after a change of GID, the files belonging to the group keep the old number, which is now unknown. They must be reassigned to the new GID.

> The find command looks for the files of the old GID, here 1002. And for each of them, chgrp assigns the new one, 1016.

```bash
$ sudo find / -gid 1002 -exec chgrp 1016 {} \;
```

- 1002 | The old `GID`

- 1016 | The new `GID`

## The groupdel command

layout: terminal
kicker: Group management
chapter: Delete a group

> The groupdel command is used to delete an existing group.

```bash
$ sudo groupdel GroupC
```

> But the primary group of a user cannot be deleted.

```bash

$ sudo useradd testa
$ sudo groupdel testa
groupdel: cannot remove the primary group of user 'testa'
```

- fa-ban | Primary group | It cannot be deleted

> On the other hand, if it is only a supplementary group, it is deleted, without any prompt.

```bash

$ sudo groupadd testb
$ sudo usermod -G testb root
$ sudo groupdel testb
```

- fa-check | Supplementary | It is deleted

## Good to know

layout: cards
kicker: Group management

> When you delete a user, their primary group is also deleted, if it has the same name, and no other members.

- fa-user-minus | With its user | The primary group is deleted

> A user is necessarily part of a group. So it is best to create the groups before adding the users. That is why a group may not have any members.

- fa-list-ol | Groups **first** | Then, the users

## The values of the GID

layout: options
kicker: Group management

> Each group has a unique GID. By convention, the GID of the super administrator is 0.

- 0 | The super administrator

> From 201 to 999, they are reserved for the groups of some services: they are called system groups.

- 201 - 999 | The system groups

> And for the users, the GID is usually greater than or equal to 1000. These limits are defined in /etc/login.defs, which we will talk about later.

- 1000 and more | The groups of the users

## The /etc/group file

layout: terminal
kicker: Files
chapter: The files of the groups

> The /etc/group file contains the group information. Each line corresponds to a group, and the fields are separated by a colon.

```bash
$ sudo tail -n 1 /etc/group
GroupP:x:516:patrick
```

> The first field is the name of the group. The x stands for its password, which is stored in /etc/gshadow.

- 1 | Name of the group

- 2 | `x`: the password

> Then, there is the GID, and the supplementary users in the group. The users whose primary group it is are not listed here: this information is in /etc/passwd.

- 3 | `GID`

- 4 | Supplementary users

## The /etc/gshadow file

layout: terminal
kicker: Files

> The /etc/gshadow file contains the security information about the groups.

```bash
$ sudo grep GroupA /etc/gshadow
GroupA:$6$2,9,v...SBn160:alain:rockstar
```

> The first field is the name of the group, and the second one, the encrypted password.

- 1 | Name of the group

- 2 | Encrypted password

> Then, the name of the group administrator, and the supplementary users in the group.

- 3 | Administrator

- 4 | Supplementary users

## Two rules about /etc/gshadow

layout: cards
kicker: Files

> Each line in the /etc/group file must have a corresponding line in the /etc/gshadow file.

- fa-equals | **One** for one | A line in each file

> And an exclamation mark in the password indicates that it is locked: no user can use the password to access the group. The group members do not need it.

- fa-lock | An exclamation mark | The password is locked

## Up next

layout: end
subtitle: Part 2: users

> You can now create, modify and delete groups. In the next part, we will do the same with the users.

> Thank you for watching!
