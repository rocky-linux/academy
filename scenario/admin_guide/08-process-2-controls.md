---
title: Process management: control the processes
course: Rocky Linux Academy · Admin Guide · Chapter 8
voice: af_heart
speed: 1.0
pronounce: PID = P-I-D, PIDs = P-I-Ds, UID = U-I-D, nohup = no-hup, SIGHUP = sig-hup, SIGINT = sig-int, SIGKILL = sig-kill, SIGTERM = sig-term, SIGCONT = sig-cont, SIGSTOP = sig-stop, fg = F-G, bg = B-G, renice = re-nice, pidof = P-I-D of, xargs = X-args, pgrep = P-grep, pkill = P-kill, sshd = S-S-H-D, tomcat = tom-cat, /dev/null = dev null, /etc/security/limits.conf = et-see security limits conf, CPU = C-P-U
---

# Process management: control the processes

Video version of `decks/admin_guide/08-process.md`, part 2: kill, nohup, jobs, nice, renice, top, pgrep and pkill.

## Process management

layout: cover
subtitle: Part 2: control the processes
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about processes, we will learn how to stop them, put them in the background, change their priority, and watch them in real time.

## The kill command

layout: terminal
kicker: Signals
chapter: The kill command

> The kill command sends a signal to a process. By default, it asks the process to stop.

```bash
kill [-signal] PID
```

> In this example, signal 9 is sent to the process 1664, which is terminated immediately.

```bash

$ kill -9 1664
```

- -9 | The signal

- 1664 | The `PID`

> The signals are the means of communication between processes. The complete list is in the manual.

```bash
$ man 7 signal
```

## The main signals

layout: options
kicker: kill

> Here are the main signals. Number 2, SIGINT, interrupts the process, exactly like Control C.

- 2 | `SIGINT` | Interrupt: `Ctrl` + `C`

> Number 9, SIGKILL, terminates it immediately. Number 15, SIGTERM, asks for a clean termination. This is the default signal, and the one to try first.

- 9 | `SIGKILL` | Immediate termination

- 15 | `SIGTERM` | Clean termination, by default

> Number 19, SIGSTOP, suspends the process, and number 18, SIGCONT, resumes it.

- 18 | `SIGCONT` | Resume

- 19 | `SIGSTOP` | Suspend

## The nohup command

layout: terminal
kicker: Independent of the connection
chapter: The nohup command

> When a user logs out, a signal called SIGHUP is sent to the processes. The nohup command ignores this signal, so the process continues without the connection.

```bash
nohup command
```

> In this example, the script does not wait for the keyboard: its standard input is /dev/null. The ampersand launches it in the background.

```bash

$ nohup myprogram.sh 0</dev/null &
```

- 0< | Standard input | Nothing to read

- & | In the background

> By default, its output is added to a file called nohup.out.

- fa-file-lines | Output | `nohup.out`

## Control Z

layout: cards
kicker: Jobs
chapter: The jobs

> Let's go back to the synchronous and asynchronous modes. When you press Control Z, the synchronous process is suspended.

- fa-pause | `Ctrl` + `Z` | The process is **suspended**

> The number of this job is displayed, and you have access to the prompt again.

- fa-terminal | The **prompt** | Available again

## The ampersand

layout: terminal
kicker: Jobs

> The ampersand, at the end of a command, executes it asynchronously. The command is then called a job, and the prompt is available immediately.

```bash
$ time ls -lR / > list.ls 2> /dev/null &
[1] 15430
$
```

> The job number is displayed in square brackets, followed by the PID.

- [1] | Job number

- 15430 | `PID`

## The fg and bg commands

layout: terminal
kicker: Jobs

> The fg command puts a job in the foreground.

```bash
$ fg 1
time ls -lR / > list.ls 2>/dev/null
```

- fg | Foreground

> There, Control Z suspends it.

```bash
^Z
[1]+ Stopped
```

- ^Z | Suspended

> And the bg command resumes it in the background.

```bash
$ bg 1
```

- bg | Background

> Whether the process was put in the background with the ampersand, or with Control Z, you can always bring it back with fg, and its job number.

## The jobs command

layout: terminal
kicker: Jobs

> The jobs command displays the list of the processes in the background, with their job number, their state, and their command.

```bash
$ jobs
[1]-  Running    sleep 1000 &
[2]+  Running    find / > arbo.txt &
```

> The plus sign shows the job that fg and bg use by default. The minus sign shows the next one, which will take the plus.

- + | The default job

- - | The next one

> The state is running, or stopped, for a suspended process.

- Running | Or `Stopped`

## The nice command

layout: terminal
kicker: Priority
chapter: nice and renice

> The nice command executes a command with a given priority. Here, the find command will be nicer to the other processes, with a lower priority.

```bash
$ nice -n 15 find / -name "file"
```

- -n 15 | Priority | From -20 to 19

> Unlike root, a standard user can only reduce the priority of a process. So only the values between 0 and 19 are accepted.

- fa-user | A user | From 0 to 19

> This limit can be changed for a user, or a group, in the /etc/security/limits.conf file.

- fa-file-lines | The limits | In `limits.conf`

## The renice command

layout: terminal
kicker: Priority

> The renice command changes the priority of a process that is already running.

```bash
renice -n priority [-g group] [-p PID] [-u UID]
```

> Here, the priority of the process 1664 becomes 15.

```bash

$ renice -n 15 -p 1664
```

- -p | Its `PID`

> It can also act on several processes at once: those of a process group, or those of a user.

- -g | A process group

- -u | A user

## Several processes at once

layout: terminal
kicker: Priority

> The pidof command displays the PIDs of a program. With the xargs command, that we have seen in the advanced commands, it allows a new priority to be applied in a single command.

```bash
$ pidof sleep | xargs renice -n 19
```

- pidof | The `PID` of each process

- xargs | Passes them to `renice`

## The top command

layout: terminal
kicker: In real time
chapter: The top command

> The top command displays the processes, and their resource consumption. The display is refreshed in real time.

```bash
$ top
    PID USER   PR  NI  ...  %CPU  %MEM    TIME+  COMMAND
   2514 root   20   0         15   5.5  0:01.14  top
```

> It is interactive: it also allows you to control the processes. Press q to quit.

## The columns of top

layout: options
kicker: top

> The first columns are the PID, and the owner.

- PID, USER | Process identifier, and owner

> PR is the priority seen by the system, and NI, the nice value.

- PR, NI | Priority, and nice value

> Then, the load of the processor, and of the memory, in percent.

- %CPU, %MEM | Processor load, and memory load

> And finally, the processor time used, and the command.

- TIME+, COMMAND | Processor time, and command

## The pgrep and pkill commands

layout: terminal
kicker: By name
chapter: pgrep and pkill

> The pgrep command searches for the processes by their name, and displays their PID. Here, those of sshd, which belong to root.

```bash
$ pgrep -u root sshd
```

- pgrep | Search | Displays the `PID`

> The pkill command sends a signal to each process with this name. By default, it is SIGTERM. This example stops all the processes of tomcat.

```bash
$ pkill tomcat
```

- pkill | Send a signal | `SIGTERM` by default

## End of the chapter

layout: end
subtitle: Next chapter: backup and restore

> This chapter is now finished, and you can view and control the processes. In the next chapter, we will learn how to back up and restore data.

> Thank you for watching, and see you there!
