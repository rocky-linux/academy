---
title: Process management: view the processes
course: Rocky Linux Academy · Admin Guide · Chapter 8
voice: af_heart
speed: 1.0
pronounce: PID = P-I-D, PPID = P-P-I-D, UID = U-I-D, UIDs = U-I-Ds, GID = G-I-D, SUID = S-U-I-D, SGID = S-G-I-D, ps = P-S, systemd = system-D, STIME = S-time, TTY = T-T-Y, CMD = C-M-D, sshd = S-S-H-D, --sort = sort, --headers = headers, --format = format
---

# Process management: view the processes

Video version of `decks/admin_guide/08-process.md`, part 1: generalities, ps, types of processes, rights, states, priority and modes.

## Process management

layout: cover
subtitle: Part 1: view the processes
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this chapter, you will learn how to work with processes. In this first part, we will see what a process is, and how to view the processes.

## Objectives

layout: list
kicker: Process management

> In this chapter, future Linux administrators will learn how to recognize the PID and the PPID of a process,

- fa-hashtag | Recognize the `PID` and the `PPID`

> view and search for processes,

- fa-magnifying-glass | **View** and **search** for processes

> and manage these processes.

- fa-sliders | **Manage** processes

## What is a process?

layout: cards
kicker: Generalities
chapter: Generalities

> An operating system consists of processes, which are related to each other. Some are focused on the user environment, and others on the hardware environment.

- fa-gears | An operating **system** | Consists of processes

> When a program runs, the system places its code and its data in memory, and creates a process. So a process is an instance of a program.

- fa-play | A **process** | A running program

> It has its own processor environment, and its own memory environment.

- fa-memory | Its **environment** | Processor and memory

## Two identifiers

layout: cards
kicker: Generalities

> Each process has a PID, the process identifier. It is unique at a given time. When the process finishes, the number is available again. So if you run the same command several times, its PID is different each time.

- fa-hashtag | `PID` | Process IDentifier

> It also has a PPID, the identifier of its parent process.

- fa-people-roof | `PPID` | Parent Process IDentifier

## Parents and children

layout: list
kicker: Generalities

> A process is always created by a parent process, and a parent process can have multiple child processes.

- fa-sitemap | One parent, several **children**

> To create a child, the parent calls a function named fork, which duplicates its own code. The parent receives the PID of the child, so it can talk to it.

- fa-code-fork | The `fork()` function | Duplicates the parent

> And the first process, whose PID is 1, is the ancestor of all the others. It was called init, and on Rocky Linux, it is systemd.

- 1 | The **ancestor** of all | `init`, today `systemd`

## Processes and threads

layout: cards
kicker: Generalities

> Do not confuse the processes with the threads. Each process has its own memory context.

- fa-box | **Processes** | Each one has its own memory

> The threads of the same process share this context.

- fa-boxes-stacked | **Threads** | They share the same memory

## The ps command

layout: terminal
kicker: Viewing processes
chapter: The ps command

> The ps command displays the status of the running processes. Without an option, it only displays those of the current terminal.

```bash
ps [-e] [-f] [-u login]
```

- fa-terminal | No option | The current terminal

> This example displays the processes of root, with additional information.

```bash

# ps -fu root
```

- -f | More information

- -u root | Processes of `root`

## Choose the processes

layout: options
kicker: ps

> Some options choose the processes to display: -e for all of them, -u for those of a user,

- -e | All the processes

- -u login | The processes of a user

> the lowercase -g for those of a group, -t for those of a terminal,

- -g group | The processes of a group

- -t tty | The processes of a terminal

> and -p, for a single process, chosen by its PID.

- -p PID | One process

## Choose the display

layout: options
kicker: ps

> Other options change the display. With -f and -l, there is additional information, and with the capital -H, the processes are in a tree structure.

- -f, -l | Additional information

- -H | Tree structure

> --sort sorts the result according to a column, and --headers repeats the header on each page.

- --sort col | Sort by a column

- --headers | A header on each page

> And --format customizes the columns.

- --format "%a %b %c" | Choose the columns

## All the processes

layout: terminal
kicker: ps

> With -e and -f, all the processes are displayed, in columns. Let's read them.

```bash
# ps -ef
UID     PID  PPID  C STIME TTY       TIME CMD
root      1     0  0 Jan01 ?     00:00:03 /sbin/init
...
```

## Read the result

layout: options
kicker: ps -ef

> The first column is the owner. Then, there are the identifiers of the process, and of its parent.

- UID | Owner

- PID, PPID | Identifiers of the process and of its parent

> C is the processor utilization, and STIME, the start time.

- C | Processor utilization

- STIME | Start time

> TTY is the terminal. A question mark means that there is none. TIME is the processor time used, and CMD, the command executed.

- TTY | Terminal

- TIME, CMD | Processor time, and command

## A customized display

layout: terminal
kicker: ps

> Here is an example of a customized display. Only four columns are chosen: the PPID, the PID, the command, and the priority. And the result is sorted by the parent process.

```bash
# ps -e --format "%P %p %c %n" --sort ppid --headers
   PPID     PID COMMAND          NI
      0       1 systemd           0
      0       2 kthreadd          0
      1     516 systemd-journal   0
      1     538 systemd-udevd     0
      1     643 auditd           -4
      1     668 rtkit-daemon      1
      1     670 sssd              0
```

## Two types of processes

layout: cards
kicker: Types of processes
chapter: Types of processes

> There are two types of processes. The user processes are started from a terminal, associated with a user. They access the resources through requests, or daemons.

- fa-user | **User** process | Started from a terminal

> The system processes are called daemons. They are started by the system, and often owned by root. They are loaded at boot time, stay in memory, and wait for a call.

- fa-gears | **System** process | A daemon, started by the system

> They are not associated with any terminal. And their name often ends with the letter d, like sshd.

- fa-d | The letter **d** | `sshd`, `crond`, ...

## Permissions and rights

layout: cards
kicker: Permissions and rights
chapter: Permissions and rights

> When a command is executed, the credentials of the user are passed to the process. So by default, the effective UID and GID of the process are identical to the real ones, those of the user.

- fa-user | By default | Rights of the **user**

> But if a SUID is set on the command, the effective UID becomes that of the owner of the command. With a SGID, it is the same for the group.

- fa-user-shield | With a `SUID` | Rights of the **owner** of the command

> Each time a file is accessed, the system checks the rights of the process, according to its effective identifiers.

- fa-magnifying-glass | At each access | The **effective** identifiers are checked

## Sharing the processor

layout: quote
kicker: Process management
chapter: Process management

> A process cannot occupy the processor indefinitely, because it would prevent multitasking. So the processing time is divided into small ranges, and the processes access the processor in turn.

- fa-clock | Each process has a small **range** of time

## The states of a process

layout: options
kicker: Process management

> During its life, a process takes several states. Ready: it waits for the processor. In execution: it uses it.

- Ready | Waits for the processor

- In execution | Uses the processor

> Suspended: it waits for an input or an output. Stopped: it waits for a signal from another process.

- Suspended | Waits for an input or an output

- Stopped | Waits for a signal

> Zombie: it is finished, but its parent has not yet read its result. And finally, dead.

- Zombie | Finished, its parent has not read its result

- Dead | Removed from the system

## The end of a process

layout: list
kicker: Process management

> When a process ends, the system closes its open files, releases its memory, and sends a signal to its parent.

- 1 | Close the open **files**

- 2 | Release the **memory**

- 3 | Send a **signal** to the parent

> If a parent process dies before its children, they are called orphans. They are then adopted by the first process, systemd, which will clean them up when they end.

- fa-child | **Orphans** | Adopted by `systemd`

## The priority of a process

layout: options
kicker: Process management

> The processes are classified by priority. The value varies from minus 20, the highest priority, to plus 19, the lowest one.

- -20 | The highest priority

- +19 | The lowest priority

> The default priority of a process is 0.

- 0 | The default priority

## Two modes of operation

layout: cards
kicker: Process management
chapter: Modes of operation

> Processes can run in two ways. In synchronous mode, the user loses access to the shell during the execution. The prompt reappears at the end.

- fa-hourglass-half | **Synchronous** | The prompt comes back at the end

> In asynchronous mode, the process runs in the background, and the prompt is displayed again immediately.

- fa-bolt | **Asynchronous** | The prompt comes back immediately

## The constraints of the asynchronous mode

layout: list
kicker: Process management

> The asynchronous mode has some constraints. The command must not wait for a keyboard input,

- fa-keyboard | No **keyboard** input

> and it should not display its result on the screen.

- fa-display | No result on the **screen**

> And if you close the terminal, the process may be stopped too.

- fa-rectangle-xmark | Stopped with the **terminal**

## Up next

layout: end
subtitle: Part 2: control the processes

> You now know what a process is, and how to view the processes. In the next part, we will control them, with kill, nice, top, and other commands.

> Thank you for watching!
