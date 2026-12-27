---
title: Introduction to Linux, part 2
course: Rocky Linux Academy · Admin Guide · Chapter 1
voice: af_heart
speed: 1.0
pronounce: GNU/Linux = gnu Linux, GNU = gnu, GNOME = guh-nome, HP-UX = H-P-U-X, AIX = A-I-X, Tanenbaum = Tannenbaum, Kernighan = Kernihan, MULTICS = Multics, CentOS = Sent-oss, TCP/IP = TCP IP
---

# Introduction to Linux, part 2

Video version of `decks/admin_guide/01-presentation.md`, part 2: distributions, desktop environments, free software, areas of use, shell and quiz.

## Introduction to Linux

layout: cover
subtitle: Part 2: distributions, free software and shell
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part of the introduction to Linux, we look at the distributions, free software, the areas of use and the shell.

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
