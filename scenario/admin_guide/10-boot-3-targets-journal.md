---
title: System startup: targets and logs
course: Rocky Linux Academy · Admin Guide · Chapter 10
voice: af_heart
speed: 1.0
pronounce: systemd = system-D, systemctl = system-control, journald = journal-D, journalctl = journal-control, rsyslog = R-sis-log, Syslog = sis-log, GNOME = guh-nome, gdm = G-D-M, D-Bus = D-bus, .target = dot target, multi-user.target = multi-user target, graphical.target = graphical target, basic.target = basic target, rescue.target = rescue target, poweroff.target = power-off target, reboot.target = reboot target, default.target = default target, poweroff = power-off, /var/log/messages = var log messages, RAM = ram, err = E-R-R, emerg = emerge, crit = crit
---

# System startup: targets and logs

Video version of `decks/admin_guide/10-boot.md`, part 3: systemd targets, rescue modes, shutdown, journald and journalctl.

## System startup

layout: cover
subtitle: Part 3: targets and logs
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this last part about the system startup, we will choose the state of the system, with the targets, and read its logs, with journalctl.

## What is a target?

layout: cards
kicker: systemd targets
chapter: The targets

> On the old systems, the state of the system was a run level. The systemd targets have replaced them.

- fa-stairs | Run **levels** | On the old systems

> A target is a unit whose extension is .target. Its only purpose is to group other units, into a chain of dependencies.

- fa-bullseye | A **target** | A group of units

## A chain of targets

layout: stack
kicker: systemd targets

> For example, graphical.target starts a graphical session. It starts services such as the GNOME display manager, and also activates another target: multi-user.target.

- fa-desktop | `graphical.target` | The GNOME display manager, ...

> The multi-user target starts other essential services, such as Network Manager or D-Bus. And it activates basic.target.

- fa-users | `multi-user.target` | NetworkManager, D-Bus, ...

- fa-cube | `basic.target` | The basic system

## The main targets

layout: options
kicker: systemd targets

> Here are the main targets. The first one shuts down the system, and turns it off. The rescue target activates a rescue shell.

- poweroff.target | Shut down, and turn off

- rescue.target | Rescue shell

> The multi-user target is a system without a graphical interface, as on most servers. The graphical target adds this interface.

- multi-user.target | Multi-user system, without a graphical interface

- graphical.target | Multi-user system, with a graphical interface

> And the last one restarts the system.

- reboot.target | Shut down, and restart

## The default target

layout: terminal
kicker: systemd targets
chapter: The default target

> Which target is used at startup? The get-default command displays it.

```bash
$ systemctl get-default
graphical.target
```

- get-default | Display it

> And the set-default command changes it, for the next startups. As you can see, the default target is only a symbolic link.

```bash
[root]# systemctl set-default multi-user.target
Removed '/etc/systemd/system/default.target'.
Created symlink '/etc/systemd/system/default.target'
  → '/usr/lib/systemd/system/multi-user.target'.
```

- set-default | Change it

## List the targets

layout: terminal
kicker: systemd targets

> The systemctl command can also provide the list of the active targets.

```bash
$ systemctl list-units --type target
  UNIT                  LOAD   ACTIVE SUB    DESCRIPTION
  basic.target          loaded active active Basic System
  getty.target          loaded active active Login Prompts
  graphical.target      loaded active active Graphical Interface
  local-fs.target       loaded active active Local File Systems
  multi-user.target     loaded active active Multi-User System
  network-online.target loaded active active Network is Online
  sockets.target        loaded active active Socket Units
  swap.target           loaded active active Swaps
  timers.target         loaded active active Timer Units
...
```

## Change the target now

layout: terminal
kicker: systemd targets

> To switch to another target immediately, use the isolate command. The units that this target does not need are stopped. Here, the graphical interface is stopped.

```bash
[root]# systemctl isolate multi-user.target
```

- isolate | In the current session

> Two targets have their own command: rescue and emergency.

```bash
[root]# systemctl rescue
[root]# systemctl emergency
```

- fa-kit-medical | To repair the system

## Rescue and emergency modes

layout: cards
kicker: Repair the system
chapter: Rescue and emergency

> The rescue mode is a simple environment, to repair a system that cannot start normally. It tries to mount all the local file systems, and starts some important services, but without the network, or other users. It is equivalent to the old single user mode, and requires the root password.

- fa-kit-medical | **Rescue** mode | Local file systems, no network

> The emergency mode is the most minimalist environment, when even the rescue mode is impossible. The root file system is mounted for reading only, and the others are not mounted.

- fa-truck-medical | **Emergency** mode | Only the root file system, read-only

## Shutdown and suspension

layout: options
kicker: systemctl
chapter: Shutdown and suspension

> The systemctl command also manages the power. halt stops the system, without turning off the computer. poweroff turns it off, and reboot restarts it. The old commands with the same names still work.

- halt | Stop the system

- poweroff | Turn it off

- reboot | Restart it

> suspend keeps the system in memory, and hibernate saves it to the disk. hybrid-sleep does both.

- suspend | Suspend, in memory

- hibernate | Hibernate, on the disk

- hybrid-sleep | Hibernate and suspend

## The journald process

layout: cards
kicker: The logs
chapter: The logs

> Now, let's talk about the logs. In addition to rsyslog, they can be managed by journald, a component of systemd.

- fa-gears | `journald` | A component of `systemd`

> It captures the Syslog messages, those of the kernel, those of the startup, and everything that the services write to their standard output, and their error output.

- fa-inbox | **Captures** the messages | Kernel, startup, services

> It stores them in a structured and indexed binary file, with metadata, such as the time, or the user. So the searches are faster.

- fa-database | A **binary** file | Structured and indexed

## The journalctl command

layout: terminal
kicker: The logs
chapter: The journalctl command

> The log is a binary file, so you need a command to read it: journalctl. Alone, it displays all the messages.

```bash
[root]# journalctl
```

- fa-list | All the messages

> With the -f option, the display is continuous. It shows the ten most recent lines, and then the new messages, in real time.

```bash
[root]# journalctl -f
```

- -f | Follow | In real time

## Better than a text file

layout: list
kicker: journalctl

> The result looks like the /var/log/messages file, with some improvements. The priority of the messages is marked visually.

- fa-palette | The **priority** is visible

> The times are converted to your local time zone.

- fa-clock | **Local** time zone

> All the data is displayed, including the rotated logs.

- fa-rotate | Also the **rotated** logs

> And a special line marks the beginning of each boot.

- fa-power-off | A line for each **boot**

## Kept or lost?

layout: quote
kicker: journalctl

> By default, on Rocky Linux, this journal is only kept in memory, and is lost at the next startup.

- fa-memory | By default, only in **memory**

## Filter by priority

layout: terminal
kicker: journalctl
chapter: Filter the messages

> To track an error, filter the messages. The -p option displays those with a given priority, or a higher one. Here, the errors, and everything that is more serious.

```bash
[root]# journalctl -p err
```

- -p | Priority | This one, and the higher ones

> You can use the name of the priority, or its number.

```bash
[root]# journalctl -p 3
```

- 3 | A number | The same as `err`

## The eight priorities

layout: options
kicker: journalctl

> There are eight priorities, from the least to the most serious. debug, info and notice are for information.

- 7 | `debug`

- 6 | `info`

- 5 | `notice`

> warning and err are for the warnings, and the errors.

- 4 | `warning`

- 3 | `err`

> And the most serious ones are crit, alert, and emerg, whose number is 0.

- 2 | `crit`

- 1 | `alert`

- 0 | `emerg`

## End of the chapter

layout: end
subtitle: Next chapter: task management

> This chapter is now finished. You know how Rocky Linux starts, and how to manage its services and its logs. In the next chapter, we will schedule tasks.

> Thank you for watching, and see you there!
