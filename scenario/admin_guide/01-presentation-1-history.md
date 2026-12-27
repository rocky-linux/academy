---
title: Introduction to Linux, part 1
course: Rocky Linux Academy · Admin Guide · Chapter 1
voice: af_heart
speed: 1.0
pronounce: GNU/Linux = gnu Linux, GNU = gnu, GNOME = guh-nome, HP-UX = H-P-U-X, AIX = A-I-X, Tanenbaum = Tannenbaum, Kernighan = Kernihan, MULTICS = Multics, CentOS = Sent-oss, TCP/IP = TCP IP
---

# Introduction to Linux

Video version of `decks/admin_guide/01-presentation.md`, part 1: operating system, history, architecture and philosophy.

## Introduction to Linux

layout: cover
subtitle: Part 1: history, architecture and philosophy
chapter: Welcome

> Hello, and welcome to the Rocky Linux Academy.

> In this chapter, you will learn about GNU/Linux distributions.

## Objectives

layout: list
kicker: Introduction to Linux
chapter: Objectives

> You will learn to describe the features and possible architectures of an operating system.

- fa-gears | Features of an **operating system**

> Recount the history of UNIX and GNU/Linux.

- fa-clock | **History** of UNIX and GNU/Linux

> Choose the right Linux distribution for your needs.

- fa-list-check | The right Linux **distribution**

> Explain the philosophy of free and open source software.

- fa-people-group | **Free and Open-source** Software

> And discover the usefulness of the shell.

- fa-terminal | Usefulness of the **shell**

## What is an operating system?

layout: section
subtitle: A set of programs that manages the available resources of a computer
chapter: What is an operating system?

> Linux, UNIX, BSD, Windows and macOS are all operating systems.

> An operating system is a set of programs that manages the available resources of a computer.

## Role of the system

layout: stack
kicker: What is an operating system?

> At the top are the human users.

- fa-users | Human users | Use applications, or the system directly

> They work with application software, or directly with the operating system.

- fa-window-maximize | Application software | Relies on the operating system

> The operating system is at the center of all the exchanges.

- fa-gears | **Operating system** | At the center of the exchanges

> It reaches the hardware directly, or through other system software.

- fa-layer-group | Other system software | Between the system and the hardware

- fa-microchip | Hardware | The resources of the computer

## Managing the memory

layout: cards
kicker: Management of resources

> The operating system has to manage the physical and virtual memory.

> The physical memory, made up of the RAM bars and the processor cache, is used to execute programs.

- fa-memory | Physical memory | RAM bars and processor cache memory

> The virtual memory uses a location on the hard disk: the swap partition. It can unload the physical memory, and save the current state of the system during a shutdown.

- fa-hard-drive | Virtual memory | The **swap** partition, on the hard disk

## Managing the resources

layout: cards
kicker: Management of resources

> It also has to intercept access to peripherals. Software is rarely allowed to access hardware directly, except for graphics cards, for very specific needs.

- fa-plug | Peripherals | Intercept access to the hardware

> It provides task management, by scheduling the processes that occupy the processor.

- fa-list-check | Task management | Schedule processes on the processor

> It protects files from unauthorized access.

- fa-lock | Files | Protect from unauthorized access

> And it collects information about programs in use or in progress.

- fa-chart-line | Information | Collect data about running programs

## From user to hardware

layout: stack
kicker: What is an operating system?

> To sum up, the user works with an application.

- fa-user | User | Works with the application

> The application calls on the operating system.

- fa-window-maximize | Application | Calls on the operating system

> The operating system drives the hardware.

- fa-gears | **Operating system** | Drives the hardware

> And the answer goes back up, from the hardware to the user.

- fa-microchip | Hardware | Its answer goes back up to the user

## Generalities UNIX - GNU/Linux

layout: section
subtitle: History
chapter: Generalities UNIX - GNU/Linux

> Let's continue with the history of UNIX and GNU/Linux.

## The birth of UNIX

layout: timeline
kicker: UNIX

> From 1964, MULTICS is developed for MIT, Bell Labs and General Electric.

- 1964 | MULTICS | **Mult**iplexed **I**nformation and **C**omputing **S**ervice

> Bell withdraws from the project in 1969, followed by General Electric. Two developers, Ken Thompson and Dennis Ritchie, later joined by Brian Kernighan, judge MULTICS too complex. They begin the development of UNIX.

- 1969 | UNIX | **Un**iplexed **I**nformation and **C**omputing **S**ervice

> UNIX was originally created in assembly language. Its creators develop the B language, then, from 1971, the C language, and rewrite UNIX.

- 1971 | The C language | After the B language, used to rewrite UNIX

## The epoch and the C language

layout: cards
kicker: UNIX

> UNIX was developed around 1970. The start of time of UNIX and Linux systems, called the epoch, is set at January 1, 1970.

- fa-calendar-day | January 1, 1970 | The epoch: start of time of UNIX/Linux systems

> The C language remains one of the most popular programming languages today.

- fa-code | The C language | Still one of the most popular languages

> It is a low-level language, close to the hardware. The system can be adapted to any machine architecture that has a C compiler.

- fa-microchip | Close to the hardware | Adapts to any machine that has a C compiler

## An open and evolving system

layout: quote
kicker: UNIX

> UNIX is an open and evolving operating system, that has played a major role in the history of computing.

> It is the basis or the model for many other systems, such as Linux, BSD, macOS, and more.

- fa-sitemap | Linux, BSD, macOS

> And UNIX is still in use today, with HP-UX, AIX or Solaris.

- fa-server | HP-UX, AIX, Solaris

## The GNU Project

layout: timeline
kicker: History

> In January 1984, Richard Stallman launches the development of GNU, which stands for GNU's Not Unix. The project aims to establish a free and open, Unix-like system. Its tools include the GCC compiler, the Bash shell and the Emacs editor.

- 1984 | GNU's Not Unix | A **free** and **open** Unix-like system: gcc, bash, Emacs

> GNU's own kernel, the GNU Hurd, was started in 1990, before Linux.

- 1990 | The GNU Hurd | GNU's own kernel, started before Linux

## MINIX

layout: cards
kicker: History

> In 1987, Andrew Tanenbaum develops MINIX, a simplified UNIX, to teach operating systems in a simple way.

- 1987 | MINIX | A simplified UNIX, for teaching

> He makes the source code of his operating system available.

- fa-code | Source code | Made available by its author

## 1991: Linux

layout: list
kicker: Linux

> In 1991, a Finnish student, Linus Torvalds, creates an operating system that runs on his personal computer. It is named Linux.

- fa-user | Linus Torvalds | A Finnish student

> He publishes his first official version, called 0.02, on the Usenet discussion forum. Other developers help him improve it.

- fa-comments | Version 0.02 | Published on the Usenet discussion forum

> The term Linux is a play on words between the founder's first name, Linus, and UNIX.

- fa-brands fa-linux | Linus + UNIX | A play on words

## Debian and Red Hat

layout: timeline
kicker: Linux

> In 1993, Debian is created: a non-commercial, community-based distribution. Well suited for servers, it is also a universal system, usable on a personal computer. It forms the basis for many others, such as Mint or Ubuntu.

- 1993 | Debian | Non-commercial, community-based and universal

> In 1994, the commercial distribution Red Hat is created by the company Red Hat, today a leading distributor of GNU/Linux. Red Hat supports the community version, Fedora, and until recently, the free distribution CentOS Linux.

- 1994 | Red Hat | Commercial distribution. Supports the Fedora community version

## KDE and GNOME

layout: cards
kicker: Linux

> In 1996, the KDE desktop environment is created. It is based on the Qt component library, and the C++ development language.

- 1996 | KDE | Based on Qt and C++ | ../../decks/admin_guide/images/kde.png

> In 1997 comes GNOME, based on the GTK component library.

- 1997 | GNOME | Based on GTK+ | ../../decks/admin_guide/images/gnome.png

## Arch, Ubuntu, Rocky

layout: timeline
kicker: Linux

> In 2002, the Arch distribution is created. Its distinctive feature is the rolling release, a continuous update.

- 2002 | Arch | Rolling release: continuous update

> In 2004, Ubuntu is created by Mark Shuttleworth's company, Canonical. It is based on Debian, but includes free and proprietary software.

- 2004 | Ubuntu | Based on Debian, with free and proprietary software

> And in 2021, Rocky Linux is released, based on the Red Hat distribution.

- 2021 | **Rocky Linux** | Based on the Red Hat distribution

## Linux, or GNU/Linux?

layout: quote
kicker: Dispute over the name

> There is a dispute over the name. People are accustomed to saying Linux, but strictly speaking, Linux is a kernel.

- fa-brands fa-linux | **Linux** is strictly a kernel

> We must not forget the contribution of the GNU Project to the open source cause. So we prefer to call it the GNU/Linux operating system.

- fa-terminal | **GNU/Linux** is the operating system

## Market share

layout: list
kicker: Market share
chapter: Market share

> Despite its prevalence, Linux remains relatively unknown by the general public. It is hidden within smartphones, televisions, internet boxes, and more.

- fa-mobile-screen | Smartphones

- fa-tv | Televisions

- fa-network-wired | Internet boxes

## Linux in numbers

layout: cards
kicker: Market share

> Among the websites whose operating system is known, more than 90 percent are hosted on a Linux or UNIX server!

- 90%+ | Websites | Hosted on a Linux or UNIX server

> Linux equips about 6 percent of personal computers,

- 6% | Personal computers | Desktops and laptops

> but more than 70 percent of smartphones. The Android operating system, for example, uses a Linux kernel.

- 70%+ | Smartphones | Android uses a Linux kernel

> And since 2018, Linux equips 100 percent of the top 500 supercomputers. These computers are designed to achieve the highest possible performance, especially with regard to computing speed.

- 100% | Supercomputers | The whole top 500, since 2018

## The kernel

layout: cards
kicker: Architectural design
chapter: Architectural design

> Let's look at the architectural design. The kernel is the first software component. It is the heart of the Linux system.

- fa-heart | The **heart** of the system | The first software component

> It manages the hardware resources of the system.

- fa-microchip | Hardware resources | Managed by the kernel

> The other software components must go through it to access the hardware.

- fa-route | A mandatory step | Other components go through it to reach the hardware

## The shell

layout: list
kicker: Architectural design

> The shell is a utility that interprets user commands, and ensures their execution.

- fa-terminal | Interprets commands | And ensures their execution

> The main shells are the Bourne shell, the C shell, the Korn shell, and the Bourne-Again shell, better known as Bash.

- fa-list-check | Main shells | Bourne, C, Korn and Bourne-Again shell (**bash**)

## The applications

layout: cards
kicker: Architectural design

> Applications are user programs. They include, but are not limited to, internet browsers, word processors and spreadsheets.

- fa-globe | Internet browsers

- fa-file-lines | Word processors

- fa-table | Spreadsheets

## Multi-task

layout: list
kicker: A time-sharing system
chapter: Multi-task, multi-user, multi-platform

> Linux is a time-sharing operating system. It divides processing time between several programs, switching from one to another in a transparent way for the user.

> This implies the simultaneous execution of several programs,

- fa-layer-group | Several programs | Executed simultaneously

> with a scheduler that distributes the CPU time.

- fa-clock | The scheduler | Distributes the CPU time

> A failed application causes fewer problems.

- fa-shield-halved | Failed application | Fewer problems for the system

> But performance is reduced if too many programs are running.

- fa-chart-line | Too many programs | Reduced performance

## Multi-user, multi-processor

layout: cards
kicker: Several users, several processors

> The purpose of MULTICS was to allow several users to work from several terminals, on a single computer, very expensive at the time.

- fa-display | MULTICS | Several terminals, a single computer

> Linux kept this ability: several users work simultaneously and independently.

- fa-users | Linux | Simultaneous and independent users

> Each one has their own user account, with memory space, and access rights to files and software.

- fa-user | User account | Memory space and access rights

> Linux is also able to work with multi-processor computers, or with multi-core processors.

- fa-microchip | Multi-processor | Or multi-core processors

## Multi-platform

layout: cards
kicker: One system, many machines

> Linux is written in a language that can be adapted to different types of platforms during compilation. This allows it to run on home computers and servers,

- fa-laptop | Home computers | PC and laptop

- fa-server | Servers | Data and applications

> on smartphones and tablets, on embedded systems, like car computers,

- fa-mobile-screen | Portable computers | Smartphones and tablets

- fa-car | Embedded systems | Car computers

> on routers and switches, and even on household appliances, such as TVs and refrigerators.

- fa-network-wired | Network elements | Routers and switches

- fa-tv | Appliances | TVs and refrigerators

## Open

layout: quote
kicker: Recognized standards

> Linux is open. It is based on recognized standards, such as POSIX, TCP/IP and NFS, and on Samba.

- fa-book-open | POSIX

- fa-network-wired | TCP/IP

- fa-hard-drive | NFS and Samba

> They allow it to share data and services with other systems.

- fa-share-nodes | Data and services | Shared with other systems

## The UNIX/Linux philosophy

layout: list
kicker: Philosophy
chapter: The UNIX/Linux philosophy

> The UNIX and Linux philosophy fits in four principles. Treat everything as a file.

- fa-file | Treat everything as a **file**

> Value portability.

- fa-laptop | Value **portability**

> Do one thing, and do it well.

- fa-bullseye | Do **one thing** and do it well

> And KISS: Keep It Simple, Stupid.

- fa-heart | **KISS**: Keep It Simple Stupid

## “UNIX is basically a simple operating system, but you have to be a genius to understand the simplicity.”

layout: quote
kicker: Philosophy

> UNIX is basically a simple operating system, but you have to be a genius to understand the simplicity. This quote is attributed to Dennis Ritchie.

- fa-user | Attributed to **Dennis Ritchie**

> And there is another well-known one: Unix is user-friendly. It just isn't promiscuous about which users it's friendly with.

- fa-users | Unix is **user-friendly**...

## Up next

layout: end
subtitle: Part 2: distributions, free software and shell
chapter: Up next

> You now know what an operating system is, and the history, the architecture and the philosophy of Linux. In the next part, we will look at the distributions, free software and the shell.

> Thank you for watching!
