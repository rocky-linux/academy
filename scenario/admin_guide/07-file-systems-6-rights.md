---
title: File systems: access rights
course: Rocky Linux Academy · Admin Guide · Chapter 7
voice: af_heart
speed: 1.0
pronounce: chmod = C-H-mod, umask = U-mask, ugo = U-G-O, ls = L-S, cd = C-D, cp = C-P, rwx = R-W-X, /etc/login.defs = et-see login defs, /etc/profile = et-see profile, /etc/bashrc = et-see bash R-C, .bashrc = dot bash R-C, SUID = S-U-I-D, "a" = eh
---

# File systems: access rights

Video version of `decks/admin_guide/07-file-systems.md`, part 6: file attributes, chmod, default rights and umask.

## The file system

layout: cover
subtitle: Part 6: access rights
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this last part about file systems, we will learn how to read and change the access rights of the files, and how the default rights are defined.

## Who can access a file?

layout: cards
kicker: File attributes
chapter: File attributes

> Linux is a multi-user operating system, where the control of access to files is essential. For each file, there are three types of users. The letter u represents the owner of the file.

- u | **User** | The owner

> The letter g represents its owner group.

- g | **Group** | The owner group

> The letter o represents the others: all those who are not concerned by the previous cases.

- o | **Others** | Everybody else

> And in some commands, the letter "a" represents all of them.

- a | **All** | `a` = `ugo`

## The rights on a file

layout: options
kicker: Basic permissions

> There are three rights. On a file, r, for read, allows you to read the file, and to copy it.

- r | Read | read or copy the file: `cat`, `less`, `cp`

> The letter w, for write, allows you to modify its contents.

- w | Write | modify the contents: `vim`, `>>`

> And x, for execute, allows you to run it, if it is a program or a script.

- x | Execute | run a program or a script

> A dash means: no right.

- - | No right

## The rights on a directory

layout: options
kicker: Basic permissions

> On a directory, the same letters have another meaning. With r, you can read the list of its contents.

- r | Read | list the contents: `ls`

> With w, you can create and delete files and directories in it.

- w | Write | create and delete: `mkdir`, `touch`, `rm`

> And with x, you can enter the directory.

- x | Execute | enter the directory: `cd`

> Usually, r and x appear at the same time.

- - | No right

## Delete a protected file

layout: quote
kicker: Basic permissions

> Moving, renaming or deleting a file depends on the rights of the directory, not on those of the file. So a write-protected file can be deleted by another user, if the directory allows it.

- fa-folder-open | To **delete** a file, `w` is required on its **directory**

## Display the rights

layout: terminal
kicker: Attribute management
chapter: Display the rights

> To display the rights, use ls -l. After the type of the file, there are 9 characters: 3 times 3 characters.

```bash
[root]# ls -l /tmp/myfile
-rwxrw-r-x. 1 root sys ... /tmp/myfile
```

> The first three are the rights of the owner. Here, root has all the rights.

- rwx | Owner | `root`

> Then, the rights of the group: read and write.

- rw- | Group | `sys`

> And finally, the rights of the others: read and execute.

- r-x | Others

## The chmod command

layout: terminal
kicker: Attribute management
chapter: The chmod command

> The chmod command changes the access permissions of a file. Only the administrator and the owner of the file can use it.

```bash
chmod [option] mode file
```

> The -R option also changes, recursively, the permissions of all the files under a directory.

- -R | Recursive | The directory and its files

> The mode is a number, called the octal representation, or a symbolic representation.

- 744 | Octal | A number

- u+x | Symbolic | Letters

## Octal representation

layout: split
kicker: chmod

> In the octal representation, each right has a value. Read is 4, write is 2, and execute is 1.

![Read is 4, write is 2 and execute is 1; their sums are in the intersections](../../decks/admin_guide/images/07-file-systems-011.png)

- 4 | Read

- 2 | Write

- 1 | Execute

> Add them together, to get the permission of a type of user. For example, 7 gives all the rights, and 5, read and execute.

## Three digits

layout: options
kicker: chmod

> With one digit for each type of user, the mode has three digits: for the owner, the group, and the others. So 777 gives all the rights to everybody.

- 777 | `rwxrwxrwx` | all the rights, for everybody

> 755 gives all the rights to the owner, and the others can only read and execute.

- 755 | `rwxr-xr-x` | the owner can also write

> And with 741, the group can read, and the others can execute.

- 741 | `rwxr----x` | read for the group, execute for the others

> Sometimes, you will see a fourth digit at the beginning. It is for the special permissions, such as the SUID.

- 4755 | `rwsr-xr-x` | special permission: SUID

## Octal examples

layout: terminal
kicker: chmod

> Let's take two files, and change their rights with numbers.

```bash
[root]# ls -l /tmp/file*
-rwxrwx---. 1 root root ... /tmp/file1
-rwx--x---. 1 root root ... /tmp/file2
[root]# chmod 741 /tmp/file1
[root]# chmod 744 /tmp/file2
```

> Now, the group can only read the first file, and the others can only execute it. As for the second one, everybody can read it, but only the owner can modify or execute it.

```bash
[root]# ls -l /tmp/file*
-rwxr----x. 1 root root ... /tmp/file1
-rwxr--r--. 1 root root ... /tmp/file2
```

## Symbolic representation

layout: split
kicker: chmod

> The symbolic representation associates a type of user, an operator, and rights. The plus sign adds the rights, the minus sign removes them, and the equal sign replaces them.

![Who: u, g, o, a. Operation: +, -, =. Rights: r, w, x](../../decks/admin_guide/images/07-file-systems-014.png)

- + | Add

- - | Remove

- = | Replace

## Symbolic examples

layout: terminal
kicker: chmod

> Let's look at some examples. Here, we give all the rights to the owner, we add write and execute for the group, and we remove read for the others.

```bash
[root]# chmod u+rwx,g+wx,o-r /tmp/file1
```

- , | Several changes | Separated by commas

> Here, the group can only execute the file, whatever its rights were before.

```bash
[root]# chmod g=x,o-r /tmp/file2
```

- = | Replace | The other rights are lost

> And here, the others can only read everything under this directory.

```bash
[root]# chmod -R o=r /tmp/dir1
```

- -R | Recursive

## Default rights

layout: split
kicker: Default rights and mask
chapter: Default rights and mask

> When a file or a directory is created, it already has permissions. They are defined by the default mask, whose value is 022. The principle is to remove the rights of the mask from the maximum rights. So for a directory, 777 becomes 755.

![777 minus the umask 022 gives 755, rwxr-xr-x](../../decks/admin_guide/images/07-file-systems-017.png)

- fa-folder | Directory: **755** | `rwxr-xr-x`

> For a file, the execution rights are removed too, for the sake of security. This gives 644.

- fa-file | File: **644** | `rw-r--r--`

## The umask command

layout: terminal
kicker: Default rights and mask
chapter: The umask command

> The umask command displays and modifies the mask. The capital -S option displays the rights that remain, with letters.

```bash
$ umask 025
$ umask
0025
$ umask -S
u=rwx,g=rx,o=w
```

- -S | Symbolic | The rights that remain

> These are the rights of the next directories. For a file, remove the execution right. So with 025, the group can read the new file, and the others can write to it.

```bash
$ touch umask_025
$ ls -l umask_025
-rw-r---w-. 1 rockstar rockstar 0 Nov  4 16:44 umask_025
```

- fa-file | New file | Without `x`

## Good to know

layout: cards
kicker: umask

> The umask command does not affect the existing files.

- fa-file-circle-plus | **New** files | Not the existing ones

> It is only valid until the disconnection.

- fa-clock | **Temporary** | Until the disconnection

> And it is a built-in command of bash. So to display its help, type help umask, and not man umask.

- fa-circle-question | `help umask` | A `bash` built-in

## Keep the value

layout: options
kicker: umask

> The default value is in the /etc/login.defs file. To keep another value, add the umask command to a profile file: /etc/profile or /etc/bashrc, for all the users,

- /etc/login.defs | The default value | `022`

- /etc/profile, /etc/bashrc | All the users

> or the .bashrc file, for a particular user.

- ~/.bashrc | One user

> To improve the security of the system, you can use 027, or 077.

- 027, 077 | More secure values

## End of the chapter

layout: end
subtitle: Next chapter: process management

> This chapter is now finished. You can manage disks, file systems, files and access rights. In the next chapter, we will learn how to work with processes.

> Thank you for watching, and see you there!
