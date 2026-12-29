---
title: System startup: systemd and the services
course: Rocky Linux Academy · Admin Guide · Chapter 10
voice: af_heart
speed: 1.0
pronounce: systemd = system-D, systemctl = system-control, SysV = system five, Red Hat = red hat, HOME = home, PATH = path, D-Bus = D-bus, httpd = H-T-T-P-D, .service = dot service, .target = dot target, .automount = dot auto-mount, nfs-server = N-F-S server, multi-user.target = multi-user target, ExecStart = exec start, WantedBy = wanted by, --all = all, --type = type, --after = after, --before = before
---

# System startup: systemd and the services

Video version of `decks/admin_guide/10-boot.md`, part 2: systemd, its units, and the systemctl command.

## System startup

layout: cover
subtitle: Part 2: systemd and the services
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about the system startup, we will see what systemd is, and how to manage the services with the systemctl command.

## What is systemd?

layout: cards
kicker: systemd
chapter: What is systemd?

> systemd is a service manager for the Linux operating systems. It is the default initialization system since version 7 of Red Hat and CentOS.

- fa-gears | A **service manager** | By default since version 7

> It was developed to remain compatible with the older initialization scripts, called SysV, while providing many new features.

- fa-scroll | **Compatible** | With the old scripts

> For example, it starts the services in parallel, activates the daemons on demand, and manages the dependencies between the services.

- fa-bolt | New **features** | Parallel start, on demand, dependencies

## The units

layout: options
kicker: systemd
chapter: The units

> systemd introduces the concept of units. The extension of a unit file gives its type. A service unit is a system service.

- .service | Service unit | a system service

> A target unit is a group of units.

- .target | Target unit | a group of units

> And an automount unit is an automatic mount point for a file system.

- .automount | Automount unit | an automatic mount point

> There are other types: device, mount, path, scope, slice, socket, swap and timer.

- ... | Device, mount, path, scope, slice, socket, swap, timer

## No message is lost

layout: cards
kicker: systemd

> At startup, systemd creates the listening sockets of the services that support it. Then, it passes these sockets to the services, when they start.

- fa-plug | The **sockets** | Created by `systemd`

> So a service can be restarted without losing a single message from the network. During its unavailability, the messages are queued.

- fa-envelopes-bulk | **Restart** a service | The messages are queued

## Good to know

layout: list
kicker: systemd

> The services that use D-Bus, to communicate with other processes, can be started on demand, the first time that they are used.

- fa-bolt | Start **on demand** | With D-Bus

> systemd only stops, or restarts, the services that are running.

- fa-stop | Stop only the **running** services

> The services do not inherit any context, such as the HOME and PATH variables of the user. Each one operates in its own execution context.

- fa-box | Their own **context** | Not the one of the user

> And if a service takes too long to start or to stop, systemd gives up. By default, on Rocky Linux 10, after 90 seconds. So a malfunctioning service does not freeze the system.

- 90 s | A **timeout** | To start, or to stop

## Start and stop a service

layout: terminal
kicker: Manage the services
chapter: Manage the services

> The systemctl command manages the services. The start command starts a service, and stop, stops it.

```bash
[root]# systemctl start httpd.service
[root]# systemctl stop httpd.service
```

- start | Start

- stop | Stop

> restart stops it, then starts it again. And reload only reads its configuration again.

```bash
[root]# systemctl restart httpd.service
[root]# systemctl reload httpd.service
```

- restart | Stop, then start

- reload | Read the configuration

## Without the extension

layout: terminal
kicker: Manage the services

> The .service extension can be omitted. These two commands have the same effect.

```bash
[root]# systemctl stop nfs-server.service
[root]# systemctl stop nfs-server
```

- fa-equals | The same service

## The status of a service

layout: options
kicker: Manage the services
subtitle: `systemctl COMMAND name.service`

> The status command checks if a service is running, and displays its last messages.

- status | Check if the service is running

> And try-restart only restarts a service if it is already running.

- try-restart | Restart the service, only if it is running

## Enable a service

layout: terminal
kicker: Manage the services
chapter: Enable a service

> Do not confuse start and enable. The start command starts a service now. The enable command activates it at the next startups.

```bash
[root]# systemctl enable httpd.service
```

- enable | Start it at boot

> And the disable command deactivates it. The service will not start at boot any more, but if it is running now, it is not stopped.

```bash
[root]# systemctl disable bluetooth.service
```

- disable | Do not start it at boot

## List the services

layout: terminal
kicker: Manage the services

> To list the services that are loaded, use the list-units command. With --all, the inactive ones are displayed too.

```bash
$ systemctl list-units --type service
$ systemctl list-units --type service --all
```

> And list-unit-files lists all the services installed, and shows if they are enabled.

```bash
$ systemctl list-unit-files --type service
```

## The dependencies

layout: terminal
kicker: Manage the services

> The list-dependencies command shows the order of the units. With --after, it lists those that start before the specified unit.

```bash
$ systemctl list-dependencies --after httpd.service
```

> And with --before, those that start after it. Read it like this: this service starts after these ones, or before those ones.

```bash
$ systemctl list-dependencies --before httpd.service
```

## Inside a unit file

layout: terminal
kicker: Example: the postfix service
chapter: A unit file

> What does a unit file look like? Here is an extract of the one of Postfix, a mail server. The Unit section contains a description, the units that must start before, and those that cannot run at the same time.

```bash
$ systemctl cat postfix.service
[Unit]
Description=Postfix Mail Transport Agent
After=syslog.target network.target
Conflicts=sendmail.service exim.service
```

- [Unit] | Description | And order

> The Service section contains the commands to start, reload and stop the service.

```bash
[Service]
Type=forking
ExecStart=!/usr/sbin/postfix start
ExecReload=!/usr/sbin/postfix reload
ExecStop=!/usr/sbin/postfix stop
```

- [Service] | Commands

> And the Install section gives the target that will start this service, once it is enabled.

```bash
[Install]
WantedBy=multi-user.target
```

- [Install] | Target

## Up next

layout: end
subtitle: Part 3: targets and logs

> You can now manage the services with systemctl. In the next part, we will look at the targets, and at the logs of the system.

> Thank you for watching!
