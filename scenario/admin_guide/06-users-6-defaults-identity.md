---
title: User management: default settings and identity
course: Rocky Linux Academy · Admin Guide · Chapter 6
voice: af_heart
speed: 1.0
pronounce: useradd = user-add, userdel = user-dell, /etc/default/useradd = et-see default user-add, /etc/login.defs = et-see login defs, /etc/skel = et-see skell, /etc/shadow = et-see shadow, .bash_logout = bash logout, .bash_profile = bash profile, .bashrc = bash R-C, su = S-U, GID = G-I-D, GIDs = G-I-Ds, UIDs = U-I-Ds, umask = U-mask, yescrypt = yes-crypt
---

# User management: default settings and identity

Video version of `decks/admin_guide/06-users.md`, part 6: useradd defaults, login.defs, skel, and the su command.

## User management

layout: cover
subtitle: Part 6: default settings and identity
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this last part about user management, we will look at the default settings of the accounts. Then, we will change identity, with the su command.

## The configuration files

layout: options
kicker: Advanced management
chapter: The default settings

> Three locations contain the settings used to create the accounts. The /etc/default/useradd file is edited with the useradd command.

- /etc/default/useradd | The default values | Edit it with `useradd -D`

> The others are to be modified with a text editor: the /etc/login.defs file, and the files of the /etc/skel directory.

- /etc/login.defs | The settings of the accounts | Use a text editor

- /etc/skel/ | The template of the login directories | Use a text editor

## The /etc/default/useradd file

layout: terminal
kicker: Advanced management

> When creating a user, if the options are not specified, the system uses the default values of this file. The useradd command, with -D and no other option, displays them.

```bash
$ grep -v ^# /etc/default/useradd
GROUP=100
HOME=/home
INACTIVE=-1
EXPIRE=
SHELL=/bin/bash
SKEL=/etc/skel
CREATE_MAIL_SPOOL=yes
```

- useradd -D | Display the values

> And you know how to change them: with -D, followed by the options to modify.

- useradd -D -s | Change the shell

## What do they mean?

layout: options
kicker: /etc/default/useradd

> GROUP is the default primary group. HOME is the parent directory of the home directories.

- GROUP | `GID` of the default primary group

- HOME | Parent directory of the home directories

> INACTIVE is the number of days of grace, after the password expiration. It is the seventh field of the /etc/shadow file. With minus 1, there is no such period.

- INACTIVE | Days of grace after the password expiration

> EXPIRE is the expiration date of the account, the eighth field of the same file.

- EXPIRE | Expiration date of the account

> Then, there is the shell, the template of the login directory, and the creation of the mailbox.

- SHELL | Command interpreter

- SKEL | Template of the login directory

- CREATE_MAIL_SPOOL | Create a mailbox, in `/var/spool/mail/`

## Without a group of the same name

layout: terminal
kicker: /etc/default/useradd

> By default, useradd creates a primary group with the name of the user. If you do not need it, use the capital -N option. The primary group is then the default one, called users, whose GID is 100.

```bash
[root]# useradd -N test2
[root]# id test2
uid=1001(test2) gid=100(users) groups=100(users)
```

- -N | No group | The default one is used

## The /etc/login.defs file

layout: options
kicker: Advanced management
chapter: The /etc/login.defs file

> The /etc/login.defs file contains many settings. Here are the main ones, with their values on Rocky Linux 10. We have already seen the life of the passwords,

- PASS_MAX_DAYS | Maximum lifetime of a password | `99999`

- PASS_MIN_DAYS | Minimum lifetime | `0`

- PASS_WARN_AGE | Warning before the expiration | `7`

> and the limits of the UIDs. There are similar ones for the GIDs.

- UID_MIN, UID_MAX | The regular users | `1000` to `60000`

- SYS_UID_MIN, SYS_UID_MAX | The system users | `201` to `999`

> CREATE_HOME asks for the creation of the home directory, and ENCRYPT_METHOD defines the algorithm used to encrypt the passwords.

- CREATE_HOME | Create the home directory | `yes`

- ENCRYPT_METHOD | Encrypt the passwords | `YESCRYPT`

## The rights of a new file

layout: terminal
kicker: /etc/login.defs

> The umask defines the default permissions. Its value is 022. This means 755 for a new directory.

- fa-folder | Directory | `755`, `rwxr-xr-x`

> But for the sake of security, a new file does not receive the execution right. So its permissions are 644, for root and for the ordinary users.

```bash
$ touch a.txt
$ ls -l
-rw-r--r-- 1 root root 0 Oct  8 13:00 a.txt
```

- fa-file | File | `644`, `rw-r--r--`

## The rights of the home directory

layout: terminal
kicker: /etc/login.defs

> HOME_MODE defines the permissions of the home directory of a user. With 0700, only this user can access it.

```bash
$ grep ^HOME_MODE /etc/login.defs
HOME_MODE       0700
$ ls -ld /home/test1/
drwx------ 2 test1 test1 4096 Oct  8 13:10 /home/test1/
```

- 0700 | Only the owner

> It does not concern the home directory of root.

```bash
$ ls -ld /root
dr-xr-x---. 10 root root 4096 Oct  8 13:12 /root
```

## The group of the same name

layout: quote
kicker: /etc/login.defs

> Do you remember that userdel also deletes the primary group of the user? That is because of another setting: USERGROUPS_ENAB, which is set to yes.

- fa-gear | `USERGROUPS_ENAB yes`

## The /etc/skel directory

layout: cards
kicker: Advanced management
chapter: The /etc/skel directory

> When a user is created, their home directory and environment files are created. These files are automatically copied from the /etc/skel directory.

- fa-copy | `/etc/skel` | Copied to the home directory

> By default, it contains .bash_logout, .bash_profile and .bashrc.

- fa-file-lines | Three files | `.bash_logout`, `.bash_profile`, `.bashrc`

> And all the files and directories that you place there will be copied for the next users.

- fa-plus | Your own files | For the next users

## The su command

layout: terminal
kicker: Identity change
chapter: The su command

> The su command allows you to change the identity of the connected user.

```bash
su [-] [-c command] [login]
```

> With a dash, it loads the complete environment of the new user.

```bash

$ sudo su - alain
```

- - | Complete environment

> With -c, it executes only one command, under this identity. Here, albert changes the password of alain, as root.

```bash
[albert]$ su - root -c "passwd alain"
```

- -c | Only one command

## Good to know

layout: cards
kicker: su

> If the login is not specified, it will be root.

- fa-crown | No login? | It will be `root`

> Standard users will have to type the password of the new identity.

- fa-key | Password | The one of the new identity

> And to go back to the previous identity, use the exit command, or logout.

- fa-door-open | `exit` or `logout` | The previous identity

## Without the dash

layout: terminal
kicker: su

> Attention please! With and without the dash, su is different. Without the dash, test1 becomes root, but stays in the same directory. And the USER, MAIL and LOGNAME variables are still those of test1.

```bash
$ su root
# pwd
/home/test1
# env
...
USER=test1
PWD=/home/test1
HOME=/root
MAIL=/var/spool/mail/test1
LOGNAME=test1
```

- fa-triangle-exclamation | A mix | Still the variables of `test1`

## With the dash

layout: terminal
kicker: su

> With the dash, we are in the home directory of root, and all the variables are those of root.

```bash
$ su - root
# pwd
/root
# env
...
USER=root
PWD=/root
HOME=/root
MAIL=/var/spool/mail/root
LOGNAME=root
```

- fa-check | Complete | The variables of `root`

## Do not lose the dash!

layout: quote
kicker: su

> So, when you want to switch users, remember not to lose the dash. Otherwise, the environment files are not loaded, and there may be problems running some programs.

- fa-terminal | `su -` loads the **environment files**

## End of the chapter

layout: end
subtitle: Next chapter: the file system

> This chapter is now finished, and you can manage the users and the groups of a Rocky Linux system. In the next chapter, we will learn how to work with file systems.

> Thank you for watching, and see you there!
