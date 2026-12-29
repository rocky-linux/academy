---
title: Linux commands: yum-utils, psmisc, watch, install
course: Rocky Linux Academy · Admin Guide · Chapter 4
voice: af_heart
speed: 1.0
pronounce: yum-utils = yum utils, dnf-utils = D-N-F utils, dnf = D-N-F, repoquery = repo query, yumdownloader = yum downloader, --requires = requires, --destdir = dest-dir, --resolve = resolve, psmisc = P-S-misc, pstree = P-S-tree, killall = kill-all, fuser = F-user, httpd = H-T-T-P-D, PID = P-I-D, /etc/passwd = et-see pass W-D, mkdir = make-deer, chmod = C-H-mod, cp = C-P, SELinux = S-E Linux, rpm = R-P-M, VI = V-I
---

# Linux commands: yum-utils, psmisc, watch, install

Video version of `decks/admin_guide/04-advanced-commands.md`, part 2: yum-utils, psmisc, watch and install.

## Advanced commands

layout: cover
subtitle: Part 2: yum-utils, psmisc, watch and install
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about advanced commands, we look at two packages of utilities, and at two commands: watch and install.

## The yum-utils package

layout: cards
kicker: Packages
chapter: The yum-utils package

> The yum-utils package is a collection of utilities, built for yum by various authors, which make it easier and more powerful to use.

- fa-toolbox | A collection of **utilities** | Built for `yum` by various authors

> While yum has been replaced by dnf in Rocky Linux 8, the package name has remained yum-utils. It can be installed as dnf-utils as well.

- fa-tag | One package, **two names** | `yum-utils` or `dnf-utils`

> These are the classic yum utilities, implemented on top of dnf, to maintain backwards compatibility with yum 3.

- fa-layer-group | On top of **dnf** | Backwards compatible with `yum-3`

## The repoquery command

layout: terminal
kicker: yum-utils

> Here are some examples of these utilities. The repoquery command is used to query the packages in the repository.

> With the --requires option, it displays the dependencies of a package, installed or not. It is equivalent to dnf deplist.

```bash
$ repoquery --requires <package-name>
$ dnf deplist <package-name>
```

- --requires | Dependencies | Package installed or not

## The files of a package

layout: terminal
kicker: repoquery

> With the -l option, it displays the files provided by a package. For an installed package, it is equivalent to rpm -ql.

```bash
$ repoquery -l yum-utils
/usr/bin/debuginfo-install
/usr/bin/find-repos-of-install
/usr/bin/needs-restarting
/usr/bin/package-cleanup
/usr/bin/repo-graph
...
```

- -l | List | The files of the package

## The yumdownloader command

layout: terminal
kicker: yum-utils

> The yumdownloader command downloads RPM packages from the repositories. It is equivalent to dnf download.

> In this example, it will download the samba package, and its dependencies.

```bash
$ yumdownloader --destdir /var/tmp --resolve samba
```

> And here is the same thing, with dnf.

```bash
$ dnf download --downloadonly --downloaddir /var/tmp --resolve samba
```

> This command is very useful to quickly build a local repository of a few packages!

## The options of yumdownloader

layout: options
kicker: yumdownloader

> Let's look at the two options of this example. The downloaded packages will be stored in the folder specified by --destdir.

- --destdir | Store the packages in the specified folder

> And --resolve also downloads the package dependencies.

- --resolve | Also download the package dependencies

## The psmisc package

layout: cards
kicker: Packages
chapter: The psmisc package

> The psmisc package contains utilities for managing system processes. The pstree command displays the current processes on the system, in a tree-like structure.

- fa-sitemap | `pstree` | The processes, in a tree

> The killall command sends a kill signal to all processes identified by name.

- fa-circle-xmark | `killall` | Kill processes by name

> And the fuser command identifies the PID of processes that use the specified files or file systems.

- fa-magnifying-glass | `fuser` | Who uses this file, or this file system?

## The tree of processes

layout: terminal
kicker: psmisc

> Here is an example of the pstree command, which displays the processes as a tree.

```bash
$ pstree
systemd─┬─NetworkManager───2*[{NetworkManager}]
        ├─agetty
        ├─auditd───{auditd}
        ├─crond
        ├─dbus-daemon───{dbus-daemon}
        ├─firewalld───{firewalld}
        ...
        ├─systemd-journal
        ├─systemd-logind
        ├─systemd-udevd
        └─tuned───4*[{tuned}]
```

## Kill processes

layout: terminal
kicker: psmisc

> This command kills all the processes named httpd.

```bash
[root]# killall httpd
```

- killall | By name | All the processes called `httpd`

> And with its -k option, fuser kills the processes that access a file. Here, the configuration file of httpd.

```bash
[root]# fuser -k /etc/httpd/conf/httpd.conf
```

- fuser -k | By file | All the processes that access it

## The watch command

layout: terminal
kicker: Repeat a command
chapter: The watch command

> The watch command regularly executes a command, and displays the result in the terminal, in full screen.

> The -n option allows you to specify the number of seconds between each execution. This example displays the end of the /etc/passwd file, every 5 seconds.

```bash
$ watch -n 5 tail -n 3 /etc/passwd
```

> Here is the result. To exit the watch command, you must type Control C, to kill the process.

```bash
Every 5.0s: tail -n 3 /etc/passwd     rockstar.rockylinux.lan: Thu Jul  1 15:43:59 2021
sssd:x:996:993:User for sssd:/:/sbin/nologin
chrony:x:995:992::/var/lib/chrony:/sbin/nologin
sshd:x:74:74:Privilege-separated SSH:/var/empty/sshd:/sbin/nologin
```

## Other examples

layout: terminal
kicker: watch

> Here are two other examples. This one monitors the number of files in a folder, every second.

```bash
$ watch -n 1 'ls | wc -l'
```

- -n 1 | Interval | Every second

> And this one displays a clock. The -t option turns off the header.

```bash
$ watch -t -n 1 date
```

- -t | No header | Only the result

## The install command

layout: terminal
kicker: Copy files
chapter: The install command

> Contrary to what its name might suggest, the install command is not used to install new packages.

> It combines file copying and directory creation, like cp and mkdir, with rights management, like chmod and chown, and other useful functionalities, like backups.

> It copies a source to a destination, copies several sources to a directory, or creates a directory.

```bash
install source dest
install -t directory source [...]
install -d directory
```

## The options of install

layout: options
kicker: install

> The -b option creates a backup of the destination file.

- -b | Create a backup of the destination file

> The lowercase -d option treats the arguments as directory names. The capital -D creates all the leading components of the destination, before copying.

- -d | Treat the arguments as directory names

- -D | Create the leading components, then copy

> The -g and -o options set the group and the owner, and -m sets the permissions.

- -g, -o | Set the ownership

- -m | Set the permissions

> The -p option preserves the timestamps of the source files, and -t copies all the sources to a directory. There are also options for managing the SELinux context: see the manual page.

- -p | Preserve the timestamps of the source files

- -t | Copy all the sources to a directory

## Create, then copy

layout: terminal
kicker: Examples of install

> Let's look at some examples. Create a directory, with the -d option.

```bash
$ install -d ~/samples
```

> Then, copy a file to this directory.

```bash
$ install src/sample.txt ~/samples/
```

## In a single command

layout: terminal
kicker: Examples of install

> These two operations could have been carried out with a single command.

```bash
$ install -v -D -t ~/samples/ src/sample.txt
install: creating directory '~/samples'
'src/sample.txt' -> '~/samples/sample.txt'
```

## Owner, group and rights

layout: terminal
kicker: Examples of install

> This command already saves time. Now, let's combine it with owner, owner group and rights management.

```bash
$ sudo install -v -o rocky -g users -m 644 -D -t ~/samples/ src/sample.txt
```

> In this case, sudo is required to make property changes.

## Back up the existing files

layout: terminal
kicker: Examples of install

> You can also create a backup of existing files, thanks to the -b option. The install command creates a backup file, with a tilde appended to the original file name.

```bash
$ install -v -b -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '~/samples/sample.txt' (backup: '~/samples/sample.txt~')
```

> The suffix can be specified, thanks to the capital -S option.

```bash
$ install -v -b -S ".bak" -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '~/samples/sample.txt' (backup: '~/samples/sample.txt.bak')
```

## End of the chapter

layout: end
subtitle: Next chapter: the VI text editor

> This chapter is now finished, and you know some advanced Linux commands. In the next chapter, we will learn how to work with a text editor: VI.

> Thank you for watching, and see you there!
