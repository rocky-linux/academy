---
title: Introduction to Linux
course: Rocky Linux Academy · Admin Guide
voice: af_heart
speed: 1.0
pronounce: GNU/Linux = gnu Linux, GNU = gnu, GNOME = guh-nome, HP-UX = H-P-U-X, AIX = A-I-X, Tanenbaum = Tannenbaum, Kernighan = Kernihan, MULTICS = Multics, CentOS = Sent-oss, TCP/IP = TCP IP
---

# Introduction to Linux

Video version of `decks/admin_guide/01-presentation.md`: the complete chapter.

## Introduction to Linux

layout: cover
subtitle: Introduction to the Linux Operating System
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

## The GNU/Linux distributions

layout: list
kicker: Distributions
chapter: The GNU/Linux distributions

> A Linux distribution is a consistent set of software, assembled around the Linux kernel. It is ready to be installed, along with the components needed to manage itself: installation, removal, configuration.

- fa-box-open | A consistent set of software | Assembled around the kernel, ready to be installed

> There are associative or community distributions, such as Debian and Rocky,

- fa-people-group | Community | Debian, Rocky

> and commercial distributions, such as Red Hat and Ubuntu.

- fa-building | Commercial | Red Hat, Ubuntu

## To each their distribution

layout: cards
kicker: Distributions

> Each distribution offers one or more desktop environments, a set of pre-installed software, and a library of additional software.

- fa-box-open | Software | Desktops, pre-installed and additional

> The configuration options are also specific to each one.

- fa-sliders | Configuration | Kernel or services options

> So some distributions are geared to beginners, like Ubuntu or Linux Mint. Others are fully customizable, for advanced users, like Gentoo or Arch.

- fa-seedling | Beginners | Ubuntu, Linux Mint

- fa-user-graduate | Advanced users | Gentoo, Arch

> Some are more adept with servers, like Debian or Red Hat, and others with workstations, like Fedora.

- fa-server | Servers | Debian, Red Hat

- fa-desktop | Workstations | Fedora

## Desktop environments

layout: list
kicker: Desktop environments
chapter: Desktop environments

> There are many graphic environments, such as GNOME, KDE, LXDE and XFCE.

- fa-window-maximize | Many environments | GNOME, KDE, LXDE, XFCE...

> There is something for everyone, and their ergonomics hold their own against Microsoft or Apple systems.

- fa-users | Something for everyone | Ergonomics that rival Microsoft or Apple

## Why so little enthusiasm?

layout: cards
kicker: Desktop environments

> So why is there so little enthusiasm for Linux, when this system is less targeted by viruses?

> Could it be because many editors, like Adobe, do not provide a version of their software for GNU/Linux?

- fa-puzzle-piece | Software | No version from editors like Adobe

> Or because manufacturers, like Nvidia, long kept their drivers closed?

- fa-microchip | Drivers | Long kept closed, as with Nvidia

> Perhaps it's fear of change, or the difficulty of finding where to buy a Linux computer.

- fa-shuffle | Fear of change | New habits to take

- fa-store | Where to buy? | Linux computers are hard to find

> Or too few games? That last excuse, at least, should no longer be true, with the gaming platform Steam for Linux.

- fa-gamepad | Games | Steam is available for Linux

## GNOME

layout: list
kicker: Desktop environments

> Since version 3, GNOME no longer uses the concept of desktop, but that of GNOME Shell, not to be confused with the command line shell.

- fa-window-maximize | GNOME Shell | Not to be confused with the command line shell

> GNOME is based on the GTK component library.

- fa-cubes | GTK | The component library of GNOME

## GNOME Shell on Rocky Linux

layout: screenshot
kicker: Desktop environments

![The GNOME desktop on Rocky Linux](../../decks/admin_guide/images/01-presentation-gnome.png)

> Here is GNOME Shell. It serves as a desktop, a dashboard, a notification area and a window selector.

## KDE on Rocky Linux

layout: screenshot
kicker: Desktop environments

![The KDE desktop on Rocky Linux](../../decks/admin_guide/images/01-presentation-kde.png)

> And here is KDE, based on the Qt component library. It is traditionally recommended for users familiar with a Windows environment.

## The price of a license

layout: cards
kicker: Free / Open Source
chapter: Free / Open Source

> A user of a Microsoft or Mac operating system must purchase a license. This license has a cost, usually included in the price of the computer.

- fa-tag | Microsoft or Mac | A license, included in the price of the computer

> In the GNU/Linux world, the Free Software movement provides distributions that mostly cost nothing.

- fa-brands fa-linux | GNU/Linux | Distributions that mostly cost nothing

## Free does not mean free!

layout: quote
kicker: Free / Open Source

> But be careful: free does not mean free! In free software, the word free is about freedom, not about price.

- fa-scale-balanced | Free as in **freedom**

- fa-tag | Not as in **price**

## Free or open source?

layout: cards
kicker: Free / Open Source

> Open source means that the source code is available. It is possible to consult it, and to modify it under certain conditions.

- fa-code | Open source | The source code is available

> A free software is necessarily open source.

- fa-scale-balanced | Free software | Necessarily open source

> But the opposite is not always true. Open source software is distinct from the freedom offered by the GPL license.

- fa-shuffle | The opposite | Not always true

## The GNU GPL

layout: cards
kicker: GNU General Public License
chapter: The GNU GPL

> The GPL is the GNU General Public License. It guarantees the author of a software their intellectual property.

- fa-user | The author | Keeps their intellectual property

> But it allows third parties to modify, redistribute or resell the software,

- fa-share-nodes | Third parties | Modify, redistribute or resell

> provided that the source code comes with it.

- fa-code | One condition | The source code comes with the software

> This license came out of the GNU Project, which was instrumental in creating Linux.

- fa-terminal | Its origin | The GNU Project

## The four freedoms

layout: list
kicker: GNU GPL

> The GPL implies four freedoms. The freedom to run the program, for any purpose.

- fa-play | **Run** the program | For any purpose

> The freedom to study how the program works, and adapt it to your needs.

- fa-book-open | **Study** and adapt it | To suit your needs

> The freedom to redistribute copies.

- fa-copy | **Redistribute** copies

> And the freedom to improve the program, and publish those improvements, for the benefit of the whole community.

- fa-people-group | **Improve** it and publish | For the benefit of the whole community

## Products under the GPL can have a cost

layout: quote
kicker: GNU GPL

> On the other hand, even products licensed under the GPL can have a cost. This is not for the product itself.

> It is the guarantee that a team of developers will continue to work on it, to make it evolve and troubleshoot errors,

- fa-code | A team that keeps **working** on it

> or even provide support to users.

- fa-headset | **Support** for users

## Areas of use

layout: cards
kicker: Areas of use
chapter: Areas of use

> A Linux distribution excels in many areas. First, servers: web, email, groupware, file sharing, and so on.

- fa-server | Servers | HTTP, email, groupware, file sharing

> Then, security: gateways, firewalls, routers or proxies.

- fa-shield-halved | Security | Gateway, firewall, router, proxy

> The central computers of banks, insurance companies and industry.

- fa-building | Central computers | Banks, insurance, industry

> And embedded systems, such as routers, internet boxes and smart TVs.

- fa-microchip | Embedded systems | Routers, internet boxes, smart TVs

## Linux can do just about anything

layout: quote
kicker: Areas of use

> Linux is a suitable choice for hosting databases or websites, or as a mail server, a DNS server or a firewall.

- fa-database | Databases and websites

- fa-envelope | Mail server

- fa-network-wired | DNS

- fa-shield-halved | Firewall

> In short, Linux can do just about anything. This explains the quantity of specific distributions.

## The command interface

layout: list
kicker: Shell
chapter: Shell

> The shell is also known as the command interface. It allows users to send commands to the operating system.

- fa-terminal | Command interface | Sends commands to the operating system

> It is less visible today, since the implementation of graphical interfaces.

- fa-window-maximize | Less visible | Since the graphical interfaces

> But it remains a privileged means on Linux. Not all systems have a graphical interface, and services do not always have an interface for their settings.

- fa-server | Still a privileged means | Not every system or service has a graphical interface

## A real programming language

layout: cards
kicker: Shell

> The shell offers a real programming language. It includes classical structures, such as loops and alternatives,

- fa-rotate | Structures | Loops, alternatives

> and common constituents: variables, passing of parameters, and sub-programs.

- fa-code | Constituents | Variables, parameters, sub-programs

> It allows the creation of scripts, to automate certain actions, such as backups, the creation of users, or system monitoring.

- fa-gears | Scripts | Backups, creation of users, system monitoring

## Several types of shells

layout: options
kicker: Shell

> There are several types of shells, available and configurable on a platform, or according to the user's preference. Here are a few examples. First, the POSIX standard shell.

- sh | The POSIX standard shell

> Then the C shell, a command-oriented shell with a syntax close to the C language.

- csh | The C shell, with a syntax close to the C language

> And Bash, the Bourne-Again shell, the shell of Linux.

- bash | The Bourne-Again shell, the Linux shell

## Shell functionalities

layout: list
kicker: Shell

> What does the shell do? It checks the command given, and executes it.

- fa-terminal | **Command** execution | Checks the command and executes it

> It redirects input and output, for example to return data to a file instead of writing it on the screen.

- fa-shuffle | Input/Output **redirection** | To a file instead of the screen

> It manages the user's connection.

- fa-user | **Connection** process | Manages the user's connection

> It is an interpreted programming language, for the creation of scripts.

- fa-code | Interpreted **language** | Allows the creation of scripts

> And with environment variables, it gives access to information specific to the system during operation.

- fa-sliders | **Environment** variables | Information specific to the system

## Shell principle

layout: list
kicker: Shell

> Here is the principle of the shell. You enter your username and your password. If they are wrong, you start again.

- 1 | Login | Username and password, again if wrong

> If they are correct, the system displays a general message, then a local message.

- 2 | Messages | General message, then local message

> Then comes the prompt: a hash sign or a dollar sign. The shell is waiting for you.

- 3 | Prompt | `#` or `$`

> You enter a command, the shell displays the result, and the prompt comes back.

- 4 | Command | The result, then back to the prompt

> Finally, Control D, or the exit command, takes you back to the login.

- 5 | End | `CTRL + D` or `exit`: back to the login

## An operating system manages the resources of a computer

layout: quiz
kicker: Check your knowledge
chapter: Check your knowledge

> Now, let's check your knowledge, with nine questions. First one: an operating system is a set of programs for managing the available resources of a computer. True or false?

- [x] | True

- [ ] | False

> True. It is the very definition of an operating system.

## The operating system is necessary to…

layout: quiz
kicker: Check your knowledge

> What is the operating system necessary for? There are several right answers.

- [x] | Manage physical and virtual memory

- [ ] | Allow direct access to peripherals

- [ ] | Subcontract the management of tasks to the processor

- [x] | Collect information about the programs used or in use

> It manages the memory, and collects information about programs. But it intercepts the access to peripherals, and it schedules the tasks itself.

## Who participated in the development of UNIX?

layout: quiz
kicker: Check your knowledge

> Among these personalities, which ones participated in the development of UNIX?

- [ ] | Linus Torvalds

- [x] | Ken Thompson

- [ ] | Lionel Richie

- [x] | Brian Kernighan

- [ ] | Andrew Stuart Tanenbaum

> Ken Thompson and Brian Kernighan, together with Dennis Ritchie. Not to be confused with Lionel Richie!

## What is Linus Torvalds' original nationality?

layout: quiz
kicker: Check your knowledge

> What is the original nationality of Linus Torvalds, creator of the Linux kernel?

- [ ] | Swedish

- [x] | Finnish

- [ ] | Norwegian

- [ ] | Flemish

- [ ] | French

> Finnish. Linus Torvalds was a student in Finland when Linux was created, in 1991.

## Which distribution is the oldest?

layout: quiz
kicker: Check your knowledge

> Which of the following distributions is the oldest?

- [ ] | Debian

- [x] | Slackware

- [ ] | Red Hat

- [ ] | Arch

> Slackware. It was released in July 1993, just before the creation of Debian, in August of the same year.

## The Linux kernel is…

layout: quiz
kicker: Check your knowledge

> How would you describe the Linux kernel? There may be several right answers.

- [x] | Multi-tasking

- [x] | Multi-user

- [x] | Multi-processor

- [x] | Multi-core

- [x] | Cross-platform

- [x] | Open

> All of them! The Linux kernel is multi-tasking, multi-user, multi-processor, multi-core, cross-platform and open.

## Is free software necessarily open source?

layout: quiz
kicker: Check your knowledge

> Is free software necessarily open source? True or false?

- [x] | True

- [ ] | False

> True. The freedom to study and adapt a program requires its source code.

## Is open source software necessarily free?

layout: quiz
kicker: Check your knowledge

> And is open source software necessarily free? True or false?

- [ ] | True

- [x] | False

> False. The source code is available, but this is distinct from the freedom offered by the GPL license.

## Which of these is not a shell?

layout: quiz
kicker: Check your knowledge

> Last question: which of the following is not a shell? There are two right answers.

- [x] | Jason

- [x] | Jason-Bourne shell (jbsh)

- [ ] | Bourne-Again shell (bash)

- [ ] | C shell (csh)

- [ ] | Korn shell (ksh)

> Jason, and the Jason-Bourne shell, do not exist. The Bourne-Again shell, the C shell and the Korn shell are real shells.

## End of the chapter

layout: end
subtitle: Next chapter: Installation
chapter: Up next

> This chapter is now finished. In the next chapter, we will install Linux. Thank you for watching!
