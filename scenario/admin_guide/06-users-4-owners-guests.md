---
title: User management: file owners and group members
course: Rocky Linux Academy · Admin Guide · Chapter 6
voice: af_heart
speed: 1.0
pronounce: SHLVL = shell level, chown = C-H-own, chgrp = C-H-group, gpasswd = G pass W-D, newgrp = new-group, usermod = user-mod, /etc/passwd = et-see pass W-D, /etc/group = et-see group, UID = U-I-D, GID = G-I-D, id = I-D, -a = eh, -A = capital eh, -aG = eh G, a.txt = eh dot T-X-T, b.txt = B dot T-X-T
---

# User management: file owners and group members

Video version of `decks/admin_guide/06-users.md`, part 4: chown, chgrp, gpasswd, id and newgrp.

## User management

layout: cover
subtitle: Part 4: file owners and group members
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this fourth part about user management, we will change the owners of a file, manage the members of a group, and switch from one group to another.

## One user, and one group

layout: cards
kicker: File owners
chapter: File owners

> All files necessarily belong to one user, and to one group.

- fa-file | Each file | **One** user, **one** group

> By default, the group that owns the file is the primary group of the user who creates it.

- fa-users | The default group | The primary group of its creator

## The chown command

layout: terminal
kicker: File owners

> The chown command allows you to change the owners of a file.

```bash
chown [-R] [-v] login[:group] file
```

> The -R option changes the owners recursively: those of the directory, and of all the files under it.

- -R | Recursive | The directory and its files

> And the -v option displays the executed changes.

- -v | Verbose | Displays the changes

## User, group, or both

layout: terminal
kicker: chown

> With only a login, chown changes the owner user.

```bash
$ sudo chown albert file
```

- 1 | The user

> With only a group, after a colon, it changes the owner group.

```bash
$ sudo chown :GroupA file
```

- 2 | The group

> And with both, it changes the user and the group.

```bash
$ sudo chown albert:GroupA file
```

- 3 | The user and the group

## Two other uses

layout: terminal
kicker: chown

> If there is nothing after the colon, the group assigned is the primary group of the specified user.

```bash
$ sudo chown albert: file
```

- : | Primary group | Of the specified user

> And here is how to change the owner and the group of all the files in a directory.

```bash
$ sudo chown -R albert:GroupA /dir1
```

- -R | Recursive | All the files

## The chgrp command

layout: terminal
kicker: File owners

> The chgrp command changes the owner group of a file. It has the same two options, -R and -v.

```bash
chgrp [-R] [-v] group file
```

> For example, the owner group of this file becomes group1.

```bash

$ sudo chgrp group1 file
```

## Use another file as a reference

layout: terminal
kicker: File owners

> It is also possible to take as reference the owner and the group of another file. Here, the /etc/passwd file receives the owners of the /etc/group file.

```bash
$ sudo chown --reference=/etc/group /etc/passwd
```

## The gpasswd command

layout: terminal
kicker: Guest management
chapter: The members of a group

> Now, let's see how to manage a group and its guests, with the gpasswd command.

```bash
gpasswd [option] group
```

> Here, root makes alain the administrator of GroupA.

```bash

$ sudo gpasswd -A alain GroupA
```

- -A | Administrator

> Then, alain can add patrick to the group, without the rights of root.

```bash
[alain]$ gpasswd -a patrick GroupA
```

- -a | Add a user

## The options of gpasswd

layout: options
kicker: gpasswd

> The -a option adds a user to the group. For this user, it is a supplementary group.

- -a user | Add the user to the group

> The lowercase -d option removes a user from the group.

- -d user | Remove the user from the group

> The capital -A option sets the list of the administrators of the group.

- -A user,... | Set the administrators

> And the capital -M option sets the list of its members. Be careful: it is a modification, not an addition. The previous members are replaced.

- -M user,... | Set the members | Replaces the previous ones

## The password of a group

layout: terminal
kicker: gpasswd

> Without an option, gpasswd sets the password of the group.

```bash
[root]# gpasswd GroupA
Changing the password for group GroupA
New Password:
Re-enter new password:
```

> And remember that to add a user to a group, you can also use the usermod command, with -aG.

- fa-lightbulb | Another way | `usermod -aG`

## The id command

layout: terminal
kicker: Guest management
chapter: The id command

> The id command displays the group names of a user.

```bash
$ id alain
uid=1000(alain) gid=1000(GroupA) groups=1000(GroupA),1016(GroupP)
```

> First, there is the UID, then the primary group, and finally all the groups of the user.

## The newgrp command

layout: terminal
kicker: Guest management
chapter: The newgrp command

> The newgrp command selects one of the user's supplementary groups, as the new primary group. But it is only temporary.

```bash
newgrp [group]
```

- fa-clock | Temporary | A new primary group

> Each time you use it, a new child shell is started: it is a child process of the current shell.

- fa-terminal | Child shell | A new process

## Before newgrp

layout: terminal
kicker: Example of newgrp

> Let's take an example. The user test1 has two supplementary groups, groupA and groupB.

```bash
$ id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1001(groupA),1002(groupB)
```

> The file a.txt belongs to the primary group, test1.

```bash
$ touch a.txt
$ ls -l
-rw-r--r-- 1 test1 test1 0 Oct  7 14:02 a.txt
```

> And the SHLVL variable, which counts the levels of shell, is 1.

```bash
$ echo $SHLVL
1
```

## After newgrp

layout: terminal
kicker: Example of newgrp

> Now, let's switch to groupA, and create another file.

```bash
$ newgrp groupA
$ touch b.txt
$ ls -l
-rw-r--r-- 1 test1 test1  0 Oct  7 14:02 a.txt
-rw-r--r-- 1 test1 groupA 0 Oct  7 14:02 b.txt
```

> The file b.txt belongs to groupA. And the level of shell is now 2: we are in a child shell.

```bash
$ echo $SHLVL
2
```

> The exit command leaves this child shell, and the primary group is test1 again.

```bash
$ exit
```

## Up next

layout: end
subtitle: Part 5: secure the accounts

> You can now change the owners of a file, and manage the members of a group. In the next part, we will secure the user accounts, with passwords.

> Thank you for watching!
