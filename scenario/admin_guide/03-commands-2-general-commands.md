---
title: General commands
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: whatis = what-is, .bash_history = bash history, /dev = dev, -a = eh, passwd = pass W-D
---

# General commands

Video version of `decks/admin_guide/03-commands.md`, part 2: apropos, whatis, man, shutdown and history.

## General commands

layout: cover
subtitle: Linux commands, part 2: help, shutdown and history
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about Linux commands, we look at the general commands: how to find help, stop the system, and use the history.

## A manual for every command

layout: cards
kicker: apropos, whatis and man
chapter: Finding help

> It is impossible for an administrator, at any level, to know all the commands and options in detail.

- fa-circle-question | All commands and options | Impossible to know in detail

> Fortunately, a manual is usually available for all installed commands.

- fa-book | A manual | Usually available for all installed commands

## The apropos command

layout: terminal
kicker: Search by keyword

> The apropos command allows you to search by keyword within these manual pages. Let's look for everything about the word clear.

```bash
$ apropos clear
clear (1)            - clear the terminal screen
clearenv (3)         - clear the environment
clearerr (3)         - check and reset stream status
clearerr_unlocked (3) - nonlocking stdio functions
feclearexcept (3)    - floating-point rounding and exception handling
klogctl (3)          - read and/or clear kernel message ring buffer; set cons...
syslog (2)           - read and/or clear kernel message ring buffer; set cons...
...
```

> Each line gives the name of a page, the section of the manual in brackets, and a short description.

## The options of apropos

layout: options
kicker: apropos

> The search can be limited to some sections of the manual, with the -s option.

- `-s`, `--sections list` | Limited to manual sections

> And the -a option displays only the items that match all the provided keywords.

- `-a`, `--and` | Only the items matching all the keywords

## Which command changes a password?

layout: terminal
kicker: apropos

> For example, let's find the command that changes the password of an account. We ask for the exact word password, and also the word change.

```bash
$ apropos --exact password -a change
chage (1)            - change user password expiry information
passwd (1)           - change user password
```

> There are only two answers, and the second one, passwd, is the command we need.

## The whatis command

layout: terminal
kicker: A short description

> The whatis command displays the description of the command passed as argument.

```bash
$ whatis clear
clear (1)            - clear the terminal screen
```

> Here, we learn in one line that clear is used to clear the terminal screen.

## The man command

layout: options
kicker: The sections of the manual
chapter: The manual

> Once found by apropos or whatis, the manual is read by man. Man is your friend! This set of manuals is divided into 9 sections, grouping information by topic. The default section is the first one: the executable programs and commands.

- 1 | Executable programs or commands

> Then come the system calls, given by the kernel, and the library calls.

- 2 | System calls | given by the kernel

- 3 | Library calls | given by the library

> Section 4 is about special files, usually found in /dev, and section 5 about file formats, such as configuration files.

- 4 | Special files | usually found in `/dev`

- 5 | File formats and conventions | such as `/etc/passwd`

## The other sections of the manual

layout: options
kicker: The man command

> Next, the games, such as character-based applications, and the miscellaneous pages.

- 6 | Games | such as character-based applications

- 7 | Miscellaneous

> Section 8 contains the system administration commands, usually only for root. 
- 8 | System administration commands | usually only for root

> Finally, section 9 is for the kernel routines, which are non-standard.

- 9 | Kernel routines | non-standard

## Choosing a section

layout: terminal
kicker: The man command

> This command tells the administrator about the passwd command, its options, and so on.

```bash
$ man passwd
```

- fa-terminal | The command | Its options, its use

> With the number 5, it is section 5 of the manual that opens, about the file related to the command.

```bash
$ man 5 passwd
```

- fa-file-lines | The file | `/etc/passwd`, in section 5

> And to get information about a section, ask for its introduction, with the page called intro.

```bash
$ man 5 intro
```

- fa-book-open | The section | `man x intro`, `x` is its number

## Moving in the manual

layout: options
kicker: The man command

> Navigate through the manual with the up and down arrows.

- ↑ | Move up in the manual

- ↓ | Move down in the manual

> And exit the manual by pressing the q key.

- q | Exit the manual

## The shutdown command

layout: terminal
kicker: Stopping the system
chapter: Stopping the system

> The shutdown command allows you to electronically shut down a Linux server, either immediately, or after a certain period of time.

```bash
shutdown [-h] [-r] time [message]
```

> Specify a precise time, with hours and minutes,

- fa-clock | `hh:mm` | A precise time

> or a delay in minutes, with a plus sign.

- fa-hourglass-half | `+mm` | A delay in minutes

> To force an immediate stop, use the word now in place of the time.

- fa-power-off | `now` | An immediate stop

## Shut down, or restart

layout: terminal
kicker: The shutdown command

> The -h option shuts down the system electronically. In this example, the server will stop at half past midnight, and the users receive a message.

```bash
[root]# shutdown -h 0:30 "Server shutdown at 0:30"
```

- `-h` | Shut down | Electronically

> The -r option restarts the system. Here, in five minutes.

```bash
[root]# shutdown -r +5
```

- `-r` | Restart | Here, in five minutes

## The history command

layout: terminal
kicker: Commands already entered
chapter: The history

> The history command displays the history of the commands that have been entered by the user. Each one has a number.

```bash
$ history
...
  147  man ls
  148  man history
```

> The commands are stored in the .bash_history file, in the login directory of the user.

- fa-file-lines | `.bash_history` | In the user's login directory

## The options of history

layout: options
kicker: The history command

> The -w option writes the current history to the history file.

- `-w` | Write the current history to the history file

> The -c option deletes the history of the current session, but not the contents of the .bash_history file.

- `-c` | Delete the history of the current session only

## Manipulating the history

layout: options
kicker: The history command

> There are shortcuts to recall a command from the prompt, without typing it again. Two exclamation marks recall the last command.

- !! | Recall the last command

> One exclamation mark and a number recall the command that has this number in the list.

- !n | Recall the command by its number in the list

> With the beginning of a word instead, you recall the most recent command that starts with it.

- !string | Recall the most recent one beginning with string

> Finally, the up arrow navigates through your history, working backward in time from the most recent command, and the down arrow works forward in time.

- ↑ | Navigate backward in time

- ↓ | Navigate forward in time

## Auto-completion

layout: cards
kicker: A great help
chapter: Auto-completion

> Auto-completion is a great help. It completes commands, entered paths, or file names.

- fa-wand-magic-sparkles | It completes | Commands, paths and file names

> In the case of a single solution, press the Tab key to complete the entry.

- fa-check | One solution | Press **Tab**

> In the case of multiple solutions, press Tab a second time to see the options.

- fa-list | Several solutions | Press **Tab** a second time

> And if pressing Tab twice presents no options, then there is no solution to the current completion.

- fa-ban | Nothing appears | There is no solution

## Up next

layout: end
subtitle: Part 3: display and identification

> You now know how to get help, shut down a system, and use the history. In the next part, we will look at the commands for display and identification.

> Thank you for watching!
