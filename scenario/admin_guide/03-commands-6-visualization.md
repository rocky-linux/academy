---
title: Visualization
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: /etc/passwd = et-see pass W-D, /etc = et-see, wc = W-C, ls = L-S, passwd = pass W-D
---

# Visualization

Video version of `decks/admin_guide/03-commands.md`, part 6: file, more, less, cat, tac, head, tail, sort and wc.

## Visualization

layout: cover
subtitle: Linux commands, part 6: display the contents of files
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this sixth part about Linux commands, we look at the commands that display, sort and count the contents of files.

## The file command

layout: terminal
kicker: The type of a file
chapter: file, more and less

> The file command displays the type of a file.

```bash
$ file /etc/passwd /etc
/etc/passwd: ASCII text
/etc:        directory
```

> Here, we learn that /etc/passwd is a text file, and that /etc is a directory.

## The more command

layout: terminal
kicker: Screen by screen

> The more command displays the contents of one or more files, screen by screen.

```bash
$ more /etc/passwd
root:x:0:0:Super User:/root:/bin/bash
...
```

> Using the Enter key, the move is line by line.

- Enter | Next line

> Using the Space key, it is page by page.

- Space | Next page

> And a slash, followed by a text, allows you to search for it in the file.

- `/text` | Search | Find the text in the file

## The less command

layout: options
kicker: Interactive display

> The less command also displays the contents of one or more files. It is interactive, and has its own commands. The h key opens the help.

- h | Help

> The arrows move up or down a line, or to the right or left. Enter and Space work as with more.

- Arrows | Move up, down, right or left

- Enter | Move down one line

- Space | Move down one page

- PgUp, PgDn | Move up or down one page

> Two small g's bring you to the beginning of the file, and a capital G to the end.

- gg, G | Move to the first or last page

> A slash searches for a text, and q quits the less command.

- `/text` | Search for text

- q | Quit the `less` command

## The cat command

layout: terminal
kicker: Concatenate files
chapter: cat and tac

> The cat command concatenates the contents of multiple files, and displays the result on the standard output. With one file, it simply displays its contents.

```bash
$ cat /etc/passwd
```

> With several files, it displays them one after the other.

```bash
$ cat /etc/passwd /etc/group
```

> And with an output redirection, it combines them into one file.

```bash
$ cat /etc/passwd /etc/group > usersAndGroups.txt
```

## Numbering the lines

layout: terminal
kicker: cat

> The cat command can also number the lines. With the -n option, all the lines have a number.

```bash
$ cat -n /etc/profile
     1  # /etc/profile
     2
     3  # System wide environment and startup programs, for login setup
     4  # Functions and aliases go in /etc/bashrc
...
```

> With the -b option, only the non-empty lines are numbered.

```bash
$ cat -b /etc/profile
     1  # /etc/profile

     2  # System wide environment and startup programs, for login setup
     3  # Functions and aliases go in /etc/bashrc
...
```

## The tac command

layout: terminal
kicker: cat, backwards

> The tac command does almost the opposite of the cat command. It displays the contents of a file starting from the end. This is particularly interesting for reading logs! In this example, the last line of the log file is displayed first.

```bash
[root]# tac /var/log/messages | less
```

## The head command

layout: terminal
kicker: The beginning of a file
chapter: head and tail

> The head command displays the beginning of a file.

```bash
head [-n x] file
```

> The -n option gives the number of lines to display.

- `-n x` | Number of lines | The first `x` lines

> By default, without this option, head will display the first 10 lines of the file.

- 10 | By default | The first 10 lines

## The tail command

layout: terminal
kicker: The end of a file

> The tail command displays the end of a file. Here, its last three lines.

```bash
$ tail -n 3 /etc/passwd
sshd:x:74:74:Privilege-separated SSH:/usr/share/empty.sshd:/usr/sbin/nologin
tcpdump:x:72:72:tcpdump:/:/usr/sbin/nologin
rockstar:x:1000:1000::/home/rockstar:/bin/bash
```

> Without the -n option, the tail command displays the last 10 lines of the file.

## Following a file in real time

layout: terminal
kicker: tail

> With the -f option, tail displays the changes to the file in real time. This option is very frequently used to track log files.

```bash
[root]# tail -f /var/log/messages
```

- `-f` | Follow | Changes in real time

> The new lines will always be displayed, until the user exits with Control C.

- Ctrl + C | Exit | Stops the monitoring

## The sort command

layout: terminal
kicker: Sort lines
chapter: The sort command

> The sort command sorts the lines of a file. It allows you to order the result of a command, or the content of a file: numerically, alphabetically, by size, or in reverse order.

```bash
$ sort -k 3,4 -t ":" -n /etc/passwd
root:x:0:0:Super User:/root:/bin/bash
bin:x:1:1:bin:/bin:/usr/sbin/nologin
daemon:x:2:2:daemon:/sbin:/usr/sbin/nologin
adm:x:3:4:adm:/var/adm:/usr/sbin/nologin
...
```

> Here, the lines of /etc/passwd are sorted by the numbers of the third column, the user identifiers.

## The options of sort

layout: options
kicker: sort

> Let's look at the options of this example. The -k option specifies the columns to sort on, and -t the delimiter between the columns.

- `-k` | The columns to sort on

- `-t` | The delimiter between the columns

> The -n option requests a numeric sort, and -r reverses the order of the result.

- `-n` | Numeric sort

- `-r` | Reverse the order of the result

> The -o option saves the sort to a file, and -u removes the duplicates after sorting.

- `-o file` | Save the sort to the specified file

- `-u` | Remove duplicates | like `sort file \| uniq`

## Two things to know about sort

layout: cards
kicker: sort

> The sort command sorts the file only on the screen. The file itself is not modified. To save the sort, use the -o option, or an output redirection.

- fa-floppy-disk | The file is unchanged | To save the sort: `-o`, or `>` to another file

> By default, the numbers are sorted according to their characters. Thus, 110 will be before 20, which will itself be before 3. To sort them by their value, specify the -n option.

- fa-arrow-down-1-9 | Numbers are text | 110, 20, 3. Use `-n` to sort by value

## From largest to smallest

layout: terminal
kicker: sort -r

> With the -r option, the sort command reverses the order of the results. This time, /etc/passwd is sorted from the largest user identifier to the smallest.

```bash
$ sort -k 3 -t ":" -n -r /etc/passwd
nobody:x:65534:65534:Kernel Overflow User:/:/usr/sbin/nologin
rockstar:x:1000:1000::/home/rockstar:/bin/bash
systemd-oom:x:999:999:systemd Userspace OOM Killer:/:/sbin/nologin
...
```

> The sort command also allows you to shuffle values, with the capital R option.

```bash
$ sort -R /etc/passwd
```

## Sorting IP addresses

layout: terminal
kicker: Advanced examples of sort
chapter: Advanced examples of sort

> A system administrator is quickly confronted with the processing of IP addresses, from the logs of services such as SMTP, VSFTP or Apache. Here is a file with five addresses.

```bash
$ cat dns-client.txt
192.168.1.10
192.168.1.200
5.1.150.146
208.128.150.98
208.128.150.99
```

> And here they are, sorted from the largest to the smallest. The capital V option compares each number of the address by its value.

```bash
$ sort -Vr dns-client.txt
208.128.150.99
208.128.150.98
192.168.1.200
192.168.1.10
5.1.150.146
```

## Removing the duplicates

layout: terminal
kicker: Advanced examples of sort

> The sort command knows how to remove the duplicates. In this file of colours, Red appears twice.

```bash
$ cat colours.txt
Red
Green
Blue
Red
Pink
```

> With the -u option, each colour appears only once, in alphabetical order.

```bash
$ sort -u colours.txt
Blue
Green
Pink
Red
```

## Sorting by size

layout: terminal
kicker: Advanced examples of sort

> Finally, with the -h option, sort knows how to recognize file sizes, from commands like ls. Our file contains ten sizes, in kilobytes, megabytes or gigabytes. In reverse order, the largest comes first.

```bash
$ sort -hr size.txt
4.2G
4G
1.7G
124M
18M
12.4M
6M
2.4M
1.2M
69K
```

## The wc command

layout: terminal
kicker: Count
chapter: The wc command

> The wc command counts the number of lines, words or bytes in a file.

```bash
wc [-c] [-l] [-m] [-w] file [files]
```

> The -c option counts the bytes, and -m the characters.

- `-c` | Bytes

- `-m` | Characters

> The -l option counts the lines, and -w the words.

- `-l` | Lines

- `-w` | Words

## Up next

layout: end
subtitle: Part 7: search

> You can now display, sort and count the contents of files. In the next part, we will search for files, and in files.

> Thank you for watching!
