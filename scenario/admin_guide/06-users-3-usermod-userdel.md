---
title: User management: modify and delete a user
course: Rocky Linux Academy · Admin Guide · Chapter 6
voice: af_heart
speed: 1.0
pronounce: useradd = user-add, usermod = user-mod, userdel = user-dell, gpasswd = G pass W-D, /etc/passwd = et-see pass W-D, /etc/shadow = et-see shadow, /etc/gshadow = et-see G-shadow, /etc/group = et-see group, /etc/login.defs = et-see login defs, chown = C-H-own, UID = U-I-D, UIDs = U-I-Ds, GID = G-I-D, -a = eh, -aG = eh G, -G = G, yescrypt = yes-crypt
---

# User management: modify and delete a user

Video version of `decks/admin_guide/06-users.md`, part 3: usermod, userdel, and the files of the users.

## User management

layout: cover
subtitle: Part 3: modify and delete a user
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this third part about user management, we will modify and delete users. Then, we will look at the two files that describe them.

## The usermod command

layout: terminal
kicker: Modify a user
chapter: The usermod command

> The usermod command allows you to modify a user.

```bash
usermod [-u UID] [-g GID] [-d directory] [-m] login
```

> Its options are identical to those of the useradd command. For example, this command changes the UID of carine.

```bash

$ sudo usermod -u 1044 carine
```

## Directory, name and expiry

layout: options
kicker: usermod

> But there are also new options. With -d, the -m option moves the contents of the old login directory to the new one, which is created if it does not exist.

- -m | With `-d`, move the login directory

> The -l option changes the login name. After that, you also need to rename the home directory, to match it.

- -l login | New login name | The directory keeps its name

> And the -e option sets the expiration date of the account.

- -e YYYY-MM-DD | Account expiration date

## Lock and groups

layout: options
kicker: usermod

> The capital -L option locks the account, and the capital -U unlocks it.

- -L | Lock the account

- -U | Unlock the account

> The capital -G modifies the supplementary groups, and overwrites the previous ones.

- -G groups | Replace the supplementary groups

> To append groups instead, add the lowercase -a option. It must be used together with -G.

- -aG groups | Append to the supplementary groups

## Replace or append?

layout: terminal
kicker: usermod

> The difference is important, so let's look at an example. For now, test1 is a member of groupA.

```bash
[root]# id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1002(groupA)
```

> With the -G option, it becomes a member of groupB and groupC. But it is no longer a member of groupA!

```bash
[root]# usermod -G groupB,groupC test1
[root]# id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1003(groupB),1004(groupC)
```

> With -aG, groupD is added, and the other groups remain.

```bash
[root]# usermod -aG groupD test1
[root]# id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1003(groupB),1004(groupC),1005(groupD)
```

## Lock an account

layout: terminal
kicker: usermod

> Now, let's lock an account. An exclamation mark is added at the beginning of the password, in the /etc/shadow file.

```bash
[root]# usermod -L test1
[root]# grep test1 /etc/shadow
test1:!$y$j9T$D6ijQlXI1hc7...HTLoT0:20816:0:99999:7:::
```

- ! | Locked | Before the password

> And unlocking the account removes it.

```bash
[root]# usermod -U test1
[root]# grep test1 /etc/shadow
test1:$y$j9T$D6ijQlXI1hc7...HTLoT0:20816:0:99999:7:::
```

## The files of the user

layout: terminal
kicker: usermod

> To be modified, a user must be disconnected, and have no running processes.

- fa-plug-circle-xmark | Disconnected | No running processes

> When the UID changes, the files in the home directory follow. But the files stored elsewhere keep the old UID, which is now unknown. They must be reassigned to the new one.

> Here, 1000 is the old UID, and 1044 is the new one.

```bash
$ sudo find / -uid 1000 -exec chown 1044: {} \;
```

- 1000 | The old `UID`

- 1044 | The new `UID`

## The userdel command

layout: terminal
kicker: Delete a user
chapter: The userdel command

> The userdel command allows you to delete a user's account.

```bash
$ sudo userdel -r carine
```

> The -r option also deletes the home directory, and the mail file of the user.

- -r | Home directory and mail | Also deleted

> Here again, the user must be logged out, and have no running processes.

- fa-plug-circle-xmark | Logged out | No running processes

## What is deleted?

layout: cards
kicker: userdel

> The userdel command removes the corresponding lines in /etc/passwd, /etc/shadow, /etc/group and /etc/gshadow.

- fa-file-lines | The **lines** | In the four files

> As we have already seen, it also deletes the primary group of the user, if it has the same name and no other members.

- fa-users-slash | The primary **group** | If it has no other members

## The /etc/passwd file

layout: terminal
kicker: Files
chapter: The /etc/passwd file

> Now, let's look at the files in detail. The /etc/passwd file contains the user information, separated by a colon. Here is its first line, for root.

```bash
$ head -n 1 /etc/passwd
root:x:0:0:root:/root:/bin/bash
```

> You already know the seven fields. The login name, the password identification, the UID and the GID,

- 1, 2 | Login, password

- 3, 4 | `UID`, `GID`

> the comments, the home directory, and the shell.

- 5 | Comments

- 6, 7 | Directory, shell

## The /etc/shadow file

layout: terminal
kicker: Files
chapter: The /etc/shadow file

> The /etc/shadow file contains the security information of the users. It has nine fields. The first one is the login name.

```bash
$ sudo head -n 1 /etc/shadow
root:$y$...:20816:0:99999:7:::
```

- 1 | Login name

> The second one is the encrypted password. On Rocky Linux 10, the default algorithm is yescrypt. It is defined in /etc/login.defs.

- 2 | Encrypted password | `$y$`: yescrypt

> The third one is the date of the last change of the password. It is a number of days, since January 1, 1970.

- 3 | Last change | In days since 1970

## The life of the password

layout: options
kicker: /etc/shadow
subtitle: Default values in `/etc/login.defs`

> The next fields are also in days, and their default values come from /etc/login.defs. The fourth one is the minimum lifetime of the password. With 5, for example, it is not allowed to change the password again within 5 days. The default is 0: no restriction.

- 4 | Minimum lifetime | `PASS_MIN_DAYS`

> The fifth one is the maximum lifetime, that is to say the validity period of the password.

- 5 | Maximum lifetime | `PASS_MAX_DAYS`

> And the sixth one is the number of warning days before the password expires. By default, 7 days.

- 6 | Warning before the expiration | `PASS_WARN_AGE`

## The last fields

layout: options
kicker: /etc/shadow

> The seventh field is the number of days of grace, after the password expiration.

- 7 | Days of grace after the password expiration

> The eighth one is the expiration date of the account, in days since 1970.

- 8 | Expiration date of the account

> And the ninth one is reserved for future use.

- 9 | Reserved for future use

## Two expirations

layout: cards
kicker: /etc/shadow

> Do not confuse the two expirations. When the account has expired, the user is not allowed to log in at all.

- fa-user-slash | Expired **account** | No login at all

> When only the password has expired, the user is not allowed to log in using this password.

- fa-key | Expired **password** | No login with this password

## Convert a date

layout: terminal
kicker: /etc/shadow

> How do you read these dates? The date command converts a number of days into a date,

```bash
$ date -u -d "1970-01-01 17718 days" +%F
2018-07-06
```

> and a date into a number of days. A day has 86400 seconds.

```bash
$ echo $(($(date -u -d "2018-07-06" +%s)/86400))
17718
```

> And remember: for each line in the /etc/passwd file, there must be a corresponding line in the /etc/shadow file.

- fa-equals | One for one | A line in each file

## Up next

layout: end
subtitle: Part 4: file owners and guests

> You can now modify and delete users, and read their files. In the next part, we will change the owners of a file, and manage the members of a group.

> Thank you for watching!
