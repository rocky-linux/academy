---
title: Advanced Linux commands: uniq and xargs
course: Rocky Linux Academy · Admin Guide · Chapter 4
voice: af_heart
speed: 1.0
pronounce: uniq = unique, xargs = X-args, ls = L-S, cp = C-P, -ld = L-D, stdin = standard-in
---

# Advanced Linux commands: uniq and xargs

Video version of `decks/admin_guide/04-advanced-commands.md`, part 1: uniq and xargs.

## Advanced commands

layout: cover
subtitle: Part 1: uniq and xargs
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> Once you become familiar with the basic commands, advanced commands provide greater customization and control, in more specialized situations.

## Objectives

layout: list
kicker: Advanced commands

> In this chapter, future Linux administrators will learn some useful commands, not covered in the previous chapter,

- fa-terminal | Some **useful** commands | Not covered in the previous chapter

> and some advanced commands. In this first part, we look at uniq and xargs.

- fa-gears | Some **advanced** commands | First, `uniq` and `xargs`

## The uniq command

layout: terminal
kicker: Remove the duplicates
chapter: The uniq command

> The uniq command is a very powerful command, used with the sort command, especially for log file analysis. It allows you to display entries by removing duplicates.

> To illustrate how it works, let us use a file containing a list of first names.

```bash
$ cat firstnames.txt
antoine
xavier
steven
patrick
xavier
antoine
antoine
steven
```

## Sort first!

layout: quote
kicker: uniq

> Be careful: uniq requires the input to be sorted before running, because it only compares consecutive lines.

- fa-arrow-down-a-z | `uniq` only compares **consecutive** lines

## Without the duplicates

layout: terminal
kicker: uniq

> With no argument, the uniq command will not display identical lines that follow each other. Each first name appears only once.

```bash
$ sort firstnames.txt | uniq
antoine
patrick
steven
xavier
```

## Unique or repeated lines

layout: terminal
kicker: uniq

> To display only the rows that appear only once, use the -u option. Here, only patrick.

```bash
$ sort firstnames.txt | uniq -u
patrick
```

- -u | Unique | Lines that appear only once

> Conversely, to display only the lines that appear at least twice in the file, use the lowercase -d option.

```bash
$ sort firstnames.txt | uniq -d
antoine
steven
xavier
```

- -d | Duplicates | Lines that appear at least twice

## All the repeated lines

layout: terminal
kicker: uniq

> To simply delete the lines that appear only once, use the capital -D option. All the other lines are displayed, with their duplicates.

```bash
$ sort firstnames.txt | uniq -D
antoine
antoine
antoine
steven
steven
xavier
xavier
```

- -D | All duplicates | Deletes the lines that appear only once

## Count the occurrences

layout: terminal
kicker: uniq

> Finally, to count the number of occurrences of each line, use the -c option.

```bash
$ sort firstnames.txt | uniq -c
      3 antoine
      1 patrick
      2 steven
      2 xavier
```

- -c | Count | Occurrences of each line

> The options can be combined. With -c and -d, only the lines that appear at least twice are counted.

```bash
$ sort firstnames.txt | uniq -cd
      3 antoine
      2 steven
      2 xavier
```

- -cd | Both | Count the duplicates only

## The xargs command

layout: cards
kicker: Build command lines
chapter: The xargs command

> The xargs command allows the construction and execution of command lines from standard input.

> It reads arguments from standard input, delimited by whitespace or linefeeds.

- fa-keyboard | Read | Arguments from standard input

> Then, it executes the command one or more times, using the initial arguments, followed by the arguments read from standard input. By default, this command is echo.

- fa-terminal | Execute | The command, its initial arguments, then those it has read

## A first example

layout: terminal
kicker: xargs

> Here is a first example, the simplest one. The xargs command waits for an input from the standard input, stdin.

```bash
$ xargs
```

> Three lines are entered.

```bash
use
of
xargs
```

> The end of the user input is specified by Control D. The xargs command then executes the default command, echo, followed by the three arguments.

```bash
<CTRL+D>
use of xargs
```

> It is the same as this command.

```bash
$ echo "use" "of" "xargs"
use of xargs
```

## Choose the command

layout: terminal
kicker: xargs

> It is possible to specify a command to be run by xargs. In this example, it will run ls -ld, on the set of folders specified in the standard input.

```bash
$ xargs ls -ld
/home
/tmp
/root
<CTRL+D>
drwxr-xr-x. 9 root root 4096 Apr  5 11:10 /home
dr-xr-x---. 2 root root 4096 Apr  5 15:52 /root
drwxrwxrwt. 3 root root 4096 Apr  6 10:25 /tmp
```

> In practice, the xargs command executed ls -ld, followed by the three folders.

```bash
$ ls -ld /home /tmp /root
```

## One argument too many

layout: terminal
kicker: xargs

> What happens if the command to be executed does not accept multiple arguments, such as with the find command?

```bash
$ xargs find /var/log -name
*.old
*.log
<CTRL+D>
find: paths must precede expression: `*.log'
```

> The xargs command attempted to execute find with multiple arguments behind the -name option, which caused find to generate an error.

```bash
$ find /var/log -name "*.old" "*.log"
find: paths must precede expression: `*.log'
```

> In this case, xargs must be forced to execute the find command several times, once per line entered.

## Line by line

layout: terminal
kicker: xargs

> The capital -L option, followed by an integer, allows you to specify the maximum number of lines to be processed with the command at one time. With 1, the find command is executed after each line.

```bash
$ xargs -L 1 find /var/log -name
*.old
/var/log/dmesg.old
*.log
/var/log/boot.log
/var/log/anaconda.log
/var/log/audit/audit.log
...
<CTRL+D>
```

- -L 1 | Line by line | One execution for each line

## Argument by argument

layout: terminal
kicker: xargs

> To specify both arguments on the same line, use the -n 1 option. The find command is executed once for each argument.

```bash
$ xargs -n 1 find /var/log -name
*.old *.log
/var/log/dmesg.old
/var/log/boot.log
/var/log/anaconda.log
/var/log/audit/audit.log
...
<CTRL+D>
```

- -n 1 | One by one | One execution for each argument

## Case study: a backup

layout: terminal
kicker: xargs
chapter: Examples of xargs

> Here is a case study: a backup with tar, based on a search. The find command searches for the log files modified in the last day, and xargs gives them to tar.

```bash
[root]# find /var/log/ -name "*.log" -mtime -1 | xargs tar cvfP /root/log.tar
/var/log/boot.log
/var/log/audit/audit.log
```

> Let's check the contents of the archive.

```bash
[root]# tar tvfP /root/log.tar
-rw-r--r-- root/root      1720 2017-04-05 15:43 /var/log/boot.log
-rw-r--r-- root/root    499270 2017-04-06 11:01 /var/log/audit/audit.log
```

> The special feature of the xargs command is that it places the input arguments at the end of the called command. This works very well here, since the files passed in will form the list of files to be added to the archive.

## Choose the place of the arguments

layout: terminal
kicker: xargs

> But to copy a list of files, what the cp command expects at the end is the destination. To do this, use the capital -I option, to put the input arguments somewhere else than at the end of the line.

```bash
[root]# find /var/log -type f -name "*.log" | xargs -I % cp % /root/backup
```

> This option allows you to specify a character, here the percent sign, where the input files will be placed.

## Up next

layout: end
subtitle: Part 2: yum-utils, psmisc, watch and install

> You can now remove or count duplicates with uniq, and build command lines with xargs. In the next part, we will look at the yum utilities, the management of processes, and the watch and install commands.

> Thank you for watching!
