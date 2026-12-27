---
title: Linux commands: generalities
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: /etc/passwd = et-see pass W-D, /etc/shadow = et-see shadow, /etc/bashrc = et-see bash R-C, ls = L-S, -a = eh, UID = U-I-D, GID = G-I-D, passwd = pass W-D
---

# Linux commands: generalities

Video version of `decks/admin_guide/03-commands.md`, part 1: generalities, the users and the shell.

## Linux commands

layout: cover
subtitle: Part 1: generalities, the users and the shell
chapter: Welcome

> Hello, and welcome to the Rocky Linux Academy.

> In this chapter, you will learn Linux commands, and how to use them.

## Objectives

layout: list
kicker: Linux commands

> In this chapter, future Linux administrators will learn how to move within the system tree.

- fa-folder-tree | **Move** within the system tree

> How to create a text file, display its contents, and modify it.

- fa-file-lines | **Create**, **display**, **modify** | A text file

> And how to use the most useful Linux commands.

- fa-terminal | **Use** the most useful commands

## Why the command line?

layout: list
kicker: Generalities
chapter: Generalities

> Current Linux systems have graphical utilities dedicated to the work of an administrator. However, it is important to be able to use the command line, for several reasons.

> The majority of system commands are common to all Linux distributions. This is not the case for graphical tools.

- fa-terminal | Common commands | To all Linux distributions

> It can also happen that the system does not start correctly, but that a backup command interpreter remains accessible.

- fa-triangle-exclamation | When the system fails | A backup command interpreter may remain accessible

## The daily work of an administrator

layout: cards
kicker: Generalities

> Remote administration is done on the command line, with an SSH terminal.

- fa-network-wired | Remote access | On the command line, with an SSH terminal

> To preserve server resources, the graphical interface is either not installed, or launched on demand.

- fa-server | Server resources | No graphical interface, or only on demand

> And administration is done by scripts.

- fa-file-lines | Scripts | Administration is done by scripts

## What these commands are for

layout: list
kicker: Generalities

> Learning these commands allows the administrator to connect to a Linux terminal,

- fa-terminal | **Connect** to a Linux terminal

> to manage its resources and files,

- fa-folder-open | **Manage** its resources and files

> and to identify the station, the terminal, the connected users, and so on.

- fa-id-card | **Identify** | The station, the terminal, the connected users

## The users

layout: terminal
kicker: /etc/passwd
chapter: The users

> The user of a Linux system is defined in the /etc/passwd file. Here is the line of a user called rockstar.

```bash
$ grep rockstar /etc/passwd
rockstar:x:1000:1000::/home/rockstar:/bin/bash
```

> It starts with a login name, more commonly called login, containing no spaces.

- fa-user | Login name | Contains no spaces

> Then come two numeric identifiers: UID, the user identifier, and GID, the group identifier.

- fa-hashtag | UID and GID | User and group identifiers

> At the end of the line, we find a connection directory, that is to say the home directory,

- fa-house | Home directory | The connection directory

> and a command interpreter, or shell, which can be different from one user to another.

- fa-terminal | Shell | The command interpreter

## Password and prompt

layout: cards
kicker: The users

> In other files, the user is also defined by a password, which is encrypted before being stored in /etc/shadow.

- fa-key | Password | Encrypted, then stored in `/etc/shadow`

> And by a command prompt, set in /etc/bashrc. It is symbolized by a hash sign for administrators, and a dollar sign for other users.

- fa-terminal | Prompt | `#` for administrators, `$` for others (`/etc/bashrc`)

> Depending on the security policy of the system, the password will require a certain number of characters, and meet certain complexity requirements.

- fa-shield-halved | Security policy | Length and complexity of the password

## The command interpreters

layout: cards
kicker: The users

> Among the existing command interpreters, the Bourne-Again Shell, or Bash, is the one most frequently used. It is assigned by default to new users.

- fa-terminal | Bourne-Again Shell | `/bin/bash`, assigned by default to new users

> For various reasons, advanced Linux users can choose alternative shells, such as the Korn Shell or the C Shell.

- fa-shuffle | Alternative shells | Korn Shell (`ksh`), C Shell (`csh`), etc.

## The login directory

layout: list
kicker: The users

> By convention, the login directory of the user is stored in the home directory of the workstation.

- fa-house | Stored in **/home** | By convention

> It contains the personal data of the user, and the configuration files of their applications.

- fa-folder-open | **Personal data** | And the configuration files of applications

> By default, at login, it is selected as the current directory.

- fa-location-dot | The **current directory** at login

## Physical and virtual terminals

layout: cards
kicker: The users

> Linux being multi-user, it is possible to connect several users, several times, on different terminals. A workstation, with a graphical interface, starts this interface on terminal 1.

> There are physical terminals, called TTY,

- fa-display | TTY | Physical terminals

> and virtual terminals, called PTS, which are available within a graphical environment.

- fa-window-maximize | PTS | Virtual terminals, in a graphical environment

> To switch from one physical terminal to another, press Alt and a function key from the command line, or Control, Alt and a function key from the graphical interface.

- fa-keyboard | Switch terminal | **Alt + Fx**, or **Ctrl + Alt + Fx**

## The loop of the shell

layout: list
kicker: The shell
chapter: The shell

> Once the user is connected to a console, the shell displays the command prompt. It then behaves like an infinite loop, and repeats the same pattern with each statement entered.

- 1 | Displays the command **prompt**

> It reads the command,

- 2 | **Reads** the command

> analyzes the syntax,

- 3 | **Analyzes** the syntax

> substitutes the special characters,

- 4 | **Substitutes** special characters

> executes the command,

- 5 | **Executes** the command

> and displays the command prompt again.

- 6 | Displays the **prompt** again

## Ctrl + C

layout: quote
kicker: The shell

> One key sequence is worth remembering right now. Control C is used to interrupt a running command.

- fa-hand | **Interrupts** a running command

## The syntax of a command

layout: terminal
kicker: The shell

> The use of a command generally follows this sequence. First its name, then its options, and finally its arguments.

```bash
command [option(s)] [argument(s)]
```

> The name of the command is often lower case, and a space separates each item.

- fa-font | Name | Often **lower case**

- fa-text-width | Space | Separates each item

> Short options begin with one dash, while long options begin with two dashes.

- fa-minus | Options | `-l` is short, `--list` is long

> A double dash, on its own, indicates the end of the option list.

- `--` | End of options | Alone, it closes the list

## Grouping the options

layout: terminal
kicker: The shell

> It is possible to group some short options together. For example, this command has three options, each with its own dash.

```bash
$ ls -l -i -a
```

> And this one is equivalent, with a single dash.

```bash
$ ls -lia
```

> There can also be several arguments after an option. Here, three directories are listed by one command.

```bash
$ ls -lia /etc /home /var
```

## How to read the documentation

layout: cards
kicker: The shell

> In the literature, the term option is equivalent to the term parameter, which is more commonly used in programming.

- fa-book-open | Option, parameter | Two equivalent terms

> The optional side of an option or argument is symbolized by enclosing it in square brackets.

- `[ ]` | Square brackets | The item is optional

> And when more than one option is possible, a vertical bar, called a pipe, separates them.

- `[a\|e\|i]` | Vertical bar | Separates the possible options

## Up next

layout: end
subtitle: Part 2: general commands

> You now know what defines a user, and how the shell works. In the next part, we will look at the general commands: how to find help, stop the system, and use the history.

> Thank you for watching!
