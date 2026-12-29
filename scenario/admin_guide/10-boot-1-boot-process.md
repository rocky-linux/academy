---
title: System startup: the boot process and GRUB2
course: Rocky Linux Academy · Admin Guide · Chapter 10
voice: af_heart
speed: 1.0
pronounce: GRUB2 = grub 2, GRUB = grub, BIOS = bye-oss, POST = post, MBR = M-B-R, UEFI = U-E-F-I, EFI = E-F-I, systemd = system-D, journald = journal-D, vmlinuz = V-M-linuz, initramfs = init ram F-S, grub.cfg = grub C-F-G, user.cfg = user C-F-G, grub2-mkconfig = grub 2 make-config, grub2-setpassword = grub 2 set-password, /etc/default/grub = et-see default grub, /boot/loader/entries = boot loader entries, /boot/grub2 = boot grub 2, /boot = boot, PID = P-I-D, SELinux = S-E Linux, /proc = prock, --unrestricted = unrestricted, default.target = default target, swap = swop
---

# System startup: the boot process and GRUB2

Video version of `decks/admin_guide/10-boot.md`, part 1: the stages of the boot process, and the protection of GRUB2.

## System startup

layout: cover
subtitle: Part 1: the boot process and GRUB2
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this chapter, you will learn how the system starts. This first part follows the boot process, from the power button to the first process, and protects the boot loader.

## Objectives

layout: list
kicker: System startup

> In this chapter, future Linux administrators will learn the different stages of the boot process, and how Rocky Linux supports it, with GRUB2 and systemd,

- fa-power-off | The **boot** process | With `GRUB2` and `systemd`

> how to protect GRUB2 from an attack,

- fa-shield-halved | **Protect** `GRUB2` | From an attack

> how to manage the services,

- fa-gears | Manage the **services**

> and how to access the logs of journald.

- fa-file-lines | Read the **logs** | From `journald`

## Four stages

layout: timeline
kicker: The boot process
chapter: The boot process

> It is important to understand the boot process, to be able to solve the problems that may occur. First, the firmware of the computer tests the hardware.

- fa-microchip | Firmware | Tests the hardware

> Then, it starts the boot loader, GRUB2.

- fa-list | Boot loader | `GRUB2`

> The boot loader loads the Linux kernel.

- fa-brands fa-linux | Kernel | Drives the hardware

> And the kernel starts the first process, systemd, which starts all the others.

- fa-gears | First process | `systemd`

## The firmware

layout: cards
kicker: The boot process

> The BIOS performs the power on self-test, to detect, test and initialize the hardware components. Then, it loads the Master Boot Record of the disk.

- fa-microchip | **BIOS** | Loads the Master Boot Record

> On most of the recent computers, the BIOS is replaced by UEFI. It plays the same role, but it loads the boot loader from a dedicated partition, the EFI system partition.

- fa-microchip | **UEFI** | Loads a file, from the `EFI` partition

## The Master Boot Record

layout: options
kicker: The boot process
subtitle: With a BIOS: the first 512 bytes of the boot disk

> With a BIOS, the Master Boot Record is the first 512 bytes of the boot disk. It begins with 446 bytes, which load the boot loader into memory, and transfer the control to it.

- 446 bytes | Start the boot loader

> The next 64 bytes contain the partition table of the disk. The last two bytes are a signature.

- 64 bytes | Partition table

- 2 bytes | Signature

## The boot loader

layout: options
kicker: GRUB2
chapter: The boot loader

> The default boot loader of Rocky Linux is GRUB2, for Grand Unified Bootloader. It replaces the old GRUB, also called GRUB legacy.

> Its configuration file is grub.cfg, in the /boot/grub2 directory. But this file should not be edited directly.

- /boot/grub2/grub.cfg | Configuration | do not edit it!

> The settings of the menu are in the /etc/default/grub file. They are used to generate grub.cfg.

- /etc/default/grub | Settings of the menu | edit this one

## The settings of GRUB2

layout: terminal
kicker: GRUB2

> Here is an example of these settings. We can see the time to wait before starting, in seconds, the default entry of the menu, and the parameters given to the kernel.

```bash
# cat /etc/default/grub
GRUB_TIMEOUT=5
GRUB_DEFAULT=saved
GRUB_DISABLE_SUBMENU=true
GRUB_TERMINAL_OUTPUT="console"
GRUB_CMDLINE_LINUX="rd.lvm.lv=rl/root rd.lvm.lv=rl/swap"
GRUB_DISABLE_RECOVERY="true"
GRUB_ENABLE_BLSCFG=true
```

## Apply the changes

layout: terminal
kicker: GRUB2

> If you change one of these settings, run the grub2-mkconfig command, to generate the grub.cfg file again.

```bash
[root]# grub2-mkconfig -o /boot/grub2/grub.cfg
```

> If you have changed the parameters of the kernel, add the --update-bls-cmdline option. Otherwise, the existing entries of the menu keep the old ones.

```bash

[root]# grub2-mkconfig -o /boot/grub2/grub.cfg --update-bls-cmdline
```

## The kernel

layout: list
kicker: The boot process
chapter: The kernel and systemd

> GRUB2 looks for the compressed image of the kernel, the vmlinuz file, in the /boot directory, and loads it into memory.

- fa-brands fa-linux | `vmlinuz` | The compressed kernel

> It also loads the initramfs file. The kernel extracts its contents into a temporary file system, in memory. It contains what is required to access the disks.

- fa-memory | `initramfs` | A temporary system, in memory

> Then, the kernel starts the systemd process, with PID 1.

- 1 | `systemd` | The first process

## The role of systemd

layout: cards
kicker: The boot process

> systemd is the parent of all the system processes. It reads the default.target link, to know which state the system must reach. This target defines the services to be started.

- fa-bullseye | `default.target` | The state to reach

> To reach it, systemd initializes the system. It sets the machine name, the network, and SELinux. It displays the welcome banner, and initializes the hardware.

- fa-sliders | **Initialize** | Name, network, SELinux, hardware

> And it mounts the file systems, including the virtual ones, cleans up some directories, and starts the swap.

- fa-hard-drive | **Prepare** | File systems, cleanup, swap

## Why protect GRUB2?

layout: cards
kicker: Protect GRUB2
chapter: Protect GRUB2

> Why protect the boot loader with a password? First, to prevent the access to the single user mode. An attacker who starts the system in this mode becomes root.

- fa-user-secret | **Single user** mode | The attacker becomes `root`

> Then, to prevent the access to the GRUB console, which can change the configuration, or read files.

- fa-terminal | **Console** of GRUB | Change, or read files

> And finally, to prevent the start of an insecure operating system, installed on the same computer, that would ignore the permissions of the files.

- fa-lock-open | Other **systems** | They ignore the permissions

## Set a password

layout: terminal
kicker: Protect GRUB2

> The grub2-setpassword command sets the password. The user is always root.

```bash
[root]# grub2-setpassword
Enter password:
Confirm password:
```

- fa-user | User | Always `root`

> It creates the user.cfg file, which contains the hash of the password.

```bash
[root]# cat /boot/grub2/user.cfg
GRUB2_PASSWORD=grub.pbkdf2.sha512.10000.CC6F56...A21
```

- fa-key | `user.cfg` | The hashed password

> This command is sufficient to protect the editing of the menu entries, and the access to the console.

- fa-shield-halved | Protected | Editing and console

## A password at each boot

layout: terminal
kicker: Protect GRUB2

> You can go further, and require this password at each boot. Each entry of the menu is described by a file, in the /boot/loader/entries directory. With the word --unrestricted, this entry starts without a password.

```bash
[root]# grep grub_arg /boot/loader/entries/*-6.12.0-*.conf
grub_arg --unrestricted
```

- fa-lock-open | No password | `--unrestricted`

> Remove this word from the files with a text editor. Then, restart the server, and check.

- fa-eraser | Remove it | With a text editor

> And do it again after a kernel update, because each new kernel adds an entry to the menu.

- fa-rotate | New kernel | Remove it again

## Is it a good idea?

layout: cards
kicker: Protect GRUB2

> From now on, enter root, and the password, each time the server starts. The system will not start without somebody at the console.

- fa-keyboard | At each boot | `root`, and the password

> In a remote data center, this may be difficult, or even impossible. In this case, only protect the editing of the menu, and the console.

- fa-building | Remote **data center** | Only protect the editing

## Up next

layout: end
subtitle: Part 2: systemd and the services

> You now know the stages of the boot process, and you can protect GRUB2. In the next part, we will manage the services, with systemd.

> Thank you for watching!
