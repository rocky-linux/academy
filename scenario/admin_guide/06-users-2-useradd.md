---
title: User management: create a user
course: Rocky Linux Academy · Admin Guide · Chapter 6
voice: af_heart
speed: 1.0
pronounce: useradd = user-add, /etc/passwd = et-see pass W-D, /etc/shadow = et-see shadow, /etc/gshadow = et-see G-shadow, /etc/group = et-see group, /etc/skel = et-see skell, /etc/default/useradd = et-see default user-add, /etc/login.defs = et-see login defs, adduser = add-user, deluser = dell-user, nologin = no-login, UID = U-I-D, GID = G-I-D
---

# User management: create a user

Video version of `decks/admin_guide/06-users.md`, part 2: the users and the useradd command.

## User management

layout: cover
subtitle: Part 2: create a user
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about user management, we will see what defines a user, and how to create one, with the useradd command.

## What defines a user?

layout: options
kicker: Definition
chapter: Definition

> A user is defined by a line in the /etc/passwd file. It contains the login name, and an x, which stands for the password. The encrypted password itself is in /etc/shadow.

- 1 | Login name

- 2 | Password identification | `x`

> Then come the UID, the GID of the primary group, and a comment.

- 3 | `UID`

- 4 | `GID` of the primary group

- 5 | Comments

> And finally, the home directory, and the shell.

- 6 | Home directory

- 7 | Shell | `/bin/bash`, `/sbin/nologin`, ...

## Three types of users

layout: cards
kicker: Definition

> There are three types of users. First, root, whose UID is 0: the system administrator.

- fa-crown | **root** | `uid=0`

> The system users have a UID between 201 and 999. The system uses them to manage the access rights of applications.

- fa-gears | **System** users | From 201 to 999

> The regular users have a UID greater than or equal to 1000. These are the other accounts, used to log in to the system.

- fa-user | **Regular** users | From 1000

## The useradd command

layout: terminal
kicker: Create a user
chapter: The useradd command

> The useradd command is used to add a user.

```bash
useradd [-u UID] [-g GID] [-d directory] [-s shell] login
```

> In this example, we create carine, with the UID 1000, the primary group 1013, and a home directory of our choice.

```bash

$ sudo useradd -u 1000 -g 1013 -d /home/GroupC/carine carine
```

> The command adds a line to /etc/passwd, and another one to /etc/shadow.

## Identifiers and groups

layout: options
kicker: useradd

> Let's look at the options. The -u option gives the UID of the user, and the lowercase -g, the GID of the primary group.

- -u UID | The `UID` of the user

- -g GID | The primary group | `GID` or name

> The capital -G gives the supplementary groups, separated by commas. For both options, a group name also works.

- -G GID1,GID2 | The supplementary groups | `GID` or name

> And the -d option, the home directory.

- -d directory | The home directory

## The other options

layout: options
kicker: useradd

> The -s option specifies the shell, and -c adds a comment.

- -s shell | The shell

- -c comment | A comment

> The capital -U creates a group with the same name as the user. It is already the default behavior.

- -U | Create a group with the same name | default

> With the capital -M, the home directory of the user is not created.

- -M | Do not create the home directory

> And the -r option creates a system account.

- -r | Create a system account

## Without any options

layout: cards
kicker: useradd

> When the useradd command does not have any options, it creates a home directory, and a primary group, both with the same name as the user.

- fa-house | Home **directory** | Same name

- fa-users | Primary **group** | Same name

> The default shell is bash.

- fa-terminal | Shell | `/bin/bash`

> And the UID and the GID are chosen automatically, from 1000. They are usually the same.

- fa-hashtag | `UID` and `GID` | From 1000

## What useradd adds to the files

layout: terminal
kicker: useradd

> Let's create a user called test1, and look at the last line of each file. In /etc/passwd, we find the UID, the GID, the home directory and the shell.

```bash
[root]# useradd test1
[root]# tail -n 1 /etc/passwd
test1:x:1000:1000::/home/test1:/bin/bash
```

> In /etc/shadow, the exclamation mark means that the account has no password, and is locked.

```bash
[root]# tail -n 1 /etc/shadow
test1:!:20816:0:99999:7:::
```

> And here is its primary group.

```bash
[root]# tail -n 1 /etc/group ; tail -n 1 /etc/gshadow
test1:x:1000:
test1:!::
```

## No password, no login

layout: quote
kicker: useradd

> Remember this: at creation, the account has no password, and it is locked. A password must be assigned to unlock it.

- fa-key | Assign a **password** to unlock the account

## Name an account

layout: list
kicker: useradd

> There are also rules for naming an account. Do not use accents, capital letters or special characters.

- fa-font | No **accents** or **capitals** | Or special characters

> And choose a name different from the name of an existing group, or of a system file.

- fa-clone | A **different** name | From the groups and the system files

## The home directory

layout: terminal
kicker: useradd

> Be careful with the -d option: the tree of the home directory must already exist, except for the last directory. In our example, we have to create the GroupC directory first.

```bash
$ sudo mkdir /home/GroupC
```

- fa-triangle-exclamation | Parent directory | Create it first

> The last directory is created by useradd, which takes the opportunity to copy the files of /etc/skel into it.

```bash
$ sudo useradd -d /home/GroupC/carine carine
```

- fa-copy | Last directory | A copy of `/etc/skel`

## Several groups

layout: terminal
kicker: useradd

> A user can belong to several groups, in addition to their primary group. Here, the primary group of albert is GroupA, and the supplementary groups are GroupP and GroupC.

```bash
$ sudo useradd -u 1000 -g GroupA -G GroupP,GroupC albert
```

- -g | Primary group | `GroupA`

- -G | Supplementary groups | `GroupP` and `GroupC`

## And under Debian?

layout: cards
kicker: useradd

> Under Debian, the home directory is only created with the -m option.

- fa-house | `useradd -m` | To create the home directory

> And the administrator should rather use the adduser and deluser commands, except in scripts intended to be portable to all distributions.

- fa-brands fa-debian | `adduser`, `deluser` | Except in portable scripts

## The default values

layout: terminal
kicker: Create a user
chapter: The default values

> The default values for user creation are in the /etc/default/useradd file. To change them, use the capital -D option of useradd.

```bash
useradd -D [-b directory] [-g group] [-s shell]
```

> This command sets the default group, the directory where the home directories are created, and the shell.

```bash

$ sudo useradd -D -g 1000 -b /home -s /bin/bash
```

## The options of useradd -D

layout: options
kicker: Default values

> With -D, the -b option sets the base directory of the home directories. We have just seen -g, for the group, and -s, for the shell.

- -b directory | The base directory of the home directories

- -g group | The default group

- -s shell | The default shell

> The -f option sets the number of days between the expiration of the password and the deactivation of the account.

- -f days | From the password expiration to the deactivation

> And the -e option sets the date on which the account will be disabled.

- -e date | The date the account will be disabled

## Up next

layout: end
subtitle: Part 3: modify and delete a user

> You now know how to create a user. In the next part, we will modify and delete users, and look at their files in detail.

> Thank you for watching!
