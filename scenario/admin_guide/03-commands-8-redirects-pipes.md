---
title: Redirects and pipes
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: stdin = standard-in, stdout = standard-out, stderr = standard-error, ftp = F-T-P, wc = W-C, ls = L-S, /dev/null = dev null, .bash_profile = bash profile
---

# Redirects and pipes

Video version of `decks/admin_guide/03-commands.md`, part 8: standard input and output, redirections and pipes.

## Redirects and pipes

layout: cover
subtitle: Linux commands, part 8: combine commands and files
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this eighth part about Linux commands, we learn how to divert the input and the output of commands, and how to link commands together.

## Standard input and output

layout: cards
kicker: Three standard streams
chapter: Standard input and output

> On UNIX and Linux systems, there are three standard streams. They allow programs to input or output information. They are identified by a number, called the channel, or the file descriptor.

> By default, the keyboard is the input device for channel 0, called stdin.

- 0 | stdin | Standard input: the keyboard

> The screen is the output device for channel 1, called stdout,

- 1 | stdout | Standard output: the screen

> and for channel 2, called stderr.

- 2 | stderr | Standard error: the screen

## The strength of the shell

layout: list
kicker: Standard input and output

> The error streams returned by a command are received by stderr. The other streams are directed to stdout.

- fa-triangle-exclamation | Errors go to **stderr** | The other streams go to **stdout**

> These streams point to peripheral files.

- fa-display | Streams point to **files** | Those of the peripherals

> But since everything is a file in UNIX and Linux, they can easily be diverted to other files. This principle is the strength of the shell.

- fa-shuffle | Easily **diverted** | To other files

## Input redirection

layout: terminal
kicker: Input
chapter: Input redirection

> It is possible to redirect the input stream from another file. The command will read the file, instead of the keyboard. In this example, the ftp command reads its instructions from a text file.

```bash
$ ftp -in serverftp < ftp-commands.txt
```

- `<` | From a file | Read instead of the keyboard

> Only commands that require keyboard input will be able to handle input redirection.

- fa-keyboard | Condition | A command that reads its input

## Until a keyword

layout: terminal
kicker: Input redirection

> Input redirection can also be used to simulate user interactivity. This feature is used to script interactive commands. The command reads the input stream, until it encounters the keyword defined after the redirection. Here, the word END.

```bash
$ ftp -in serverftp << END
user alice password
put file
bye
END
```

- `<<` | Up to a keyword | Simulates a user

> This keyword can be replaced by any word, such as STOP.

- fa-pen | Any word | `END`, `STOP`...

> The shell exits the ftp command when it receives a line containing only the keyword. So be careful: it must be the only word on the line, and be at the beginning of the line.

- fa-triangle-exclamation | Alone on its line | And at the beginning

## With or without a redirection

layout: terminal
kicker: Input redirection

> The standard input redirection is rarely used, because most commands accept a file name as an argument. The wc command, for example, counts the lines, and displays the name of the file.

```bash
$ wc -l .bash_profile
8 .bash_profile
```

- fa-file | Argument | The number and the file name

> But with a redirection, it does not know this name. It returns only the number of lines.

```bash
$ wc -l < .bash_profile
8
```

- `<` | Redirection | Only the number

## Output redirection

layout: terminal
kicker: Output
chapter: Output redirection

> The standard output can also be redirected to other files. The simple redirection overwrites the contents of the output file.

```bash
$ date +%F > date_file
```

- `>` | Overwrite | The old contents are lost

> The double one appends the result of the command to the contents of the file.

```bash
$ date +%F >> date_file
```

- `>>` | Append | Added at the end of the file

> In both cases, the file is automatically created when it does not exist.

- fa-file | No such file? | It is created

## Redirecting the errors

layout: terminal
kicker: Output redirection

> The standard error output can also be redirected to another file. This time, it is necessary to specify the number of the channel, which is 2. It can be omitted for channels 0 and 1.

```bash
$ ls -R / 2> errors_file
$ ls -R / 2>> errors_file
```

- `2>` | Errors | Overwrite the file

- `2>>` | Errors | Append to the file

## Redirecting both outputs

layout: terminal
kicker: Examples of redirection

> Let's look at some examples. Here, the two outputs are redirected to two files: the results in the first one, and the errors in the second one.

```bash
$ ls -R / >> ok_file 2>> nok_file
```

> Here, both outputs are redirected to a single file. The errors follow the same way as channel 1.

```bash
$ ls -R / >> log_file 2>&1
```

> And here, the errors are sent to a bottomless pit: /dev/null. They simply disappear.

```bash
$ ls -R / 2>> /dev/null
```

## And the screen?

layout: quote
kicker: Output redirection

> When both output streams are redirected, no information is displayed on the screen. To use both the output redirection and to keep the display, you will have to use the tee command. We will see it in the next part.

- fa-display | Nothing on the **screen**

- fa-code-branch | Unless you use **tee**

## The pipes

layout: cards
kicker: Link two commands
chapter: Pipes

> A pipe is a mechanism that links two commands. All the data sent by the command on the left, through its standard output,

- fa-terminal | Command 1 | Writes to its standard output, channel 1

> goes through the pipe,

- `\|` | Pipe | The symbol between the two commands

> and is sent to the standard input of the command on the right. This communication goes in one direction only.

- fa-terminal | Command 2 | Reads from its standard input, channel 0

> And the result of the second command is displayed on the screen.

- fa-display | Screen | Displays the result of command 2

## Display a part of the result

layout: terminal
kicker: Pipes

> The commands particularly used after a pipe are filters. For example, head displays only the beginning of the result,

```bash
$ ls -lia / | head
```

- fa-arrow-up | Beginning | The first 10 lines

> and tail displays only the end.

```bash
$ ls -lia / | tail
```

- fa-arrow-down | End | The last 10 lines

## Sort, count and search

layout: terminal
kicker: Pipes

> With the sort command, the result is sorted.

```bash
$ ls -lia / | sort
```

- fa-arrow-down-a-z | Sort | The lines of the result

> With wc, we count its lines, its words and its characters.

```bash
$ ls -lia / | wc
     24     240    1440
```

- fa-calculator | Count | Lines, words and characters

> And with grep, we search for a string in the result. Here, only the line of the home directory is displayed.

```bash
$ ls -lia / | grep home
9559733 drwxr-xr-x.   3 root root   22 May 24 10:12 home
```

- fa-magnifying-glass | Search | A string in the result

## Up next

layout: end
subtitle: Part 9: special points

> You can now divert the streams of a command, and link commands together. In the next and last part of this chapter, we will see some special points, and check your knowledge.

> Thank you for watching!
