---
title: Special points
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: ls = L-S, ll = L-L, cd = C-D, rm = R-M, .bashrc = bash R-C, /etc/bashrc = et-see bash R-C, unalias = un-alias, mcd = M-C-D, cls = C-L-S, cmount = C-mount, whatis = what-is, UID = U-I-D, GID = G-I-D, -a = eh
---

# Special points

Video version of `decks/admin_guide/03-commands.md`, part 9: tee, alias, useful functions, and check your knowledge.

## Special points

layout: cover
subtitle: Linux commands, part 9: tee, aliases and functions
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this last part about Linux commands, we look at some special points. Then, you will be able to check your knowledge.

## The tee command

layout: terminal
kicker: File and screen
chapter: The tee command

> The tee command is used to redirect the standard output of a command to a file, while maintaining the screen display. It is combined with a pipe, to receive the output of the command to be redirected.

```bash
$ ls -lia / | tee file
$ cat file
```

- fa-code-branch | Two outputs | The screen and the file

> The -a option adds to the file, instead of overwriting it.

- `-a` | Append | Instead of overwriting

## The alias command

layout: terminal
kicker: alias and unalias
chapter: The aliases

> Using an alias is a way to ask the shell to remember a particular command, with its options, and give it a name. For example, ll will replace the ls command with its -l option.

```bash
$ alias ll
alias ll='ls -l --color=auto'
```

> Alone, the alias command lists the aliases for the current session. Some are set by default on Linux distributions. Here are those of a Rocky server.

```bash
$ alias
...
alias grep='grep --color=auto'
alias l.='ls -d .* --color=auto'
alias ll='ls -l --color=auto'
alias ls='ls --color=auto'
...
```

## Temporary or permanent?

layout: cards
kicker: alias

> The aliases are only defined temporarily, for the time of the user session.

- fa-clock | Temporary | For the time of the user session

> For permanent use, they must be created in the .bashrc file, in the login directory of the user,

- fa-user | One user | `.bashrc`, in the login directory

> or in the /etc/bashrc file, for all users.

- fa-users | All users | `/etc/bashrc`

## Be careful with aliases!

layout: terminal
kicker: alias

> Special care must be taken when using aliases, which can be potentially dangerous! Imagine this one, set up without the administrator's knowledge. You think that you are moving to a directory, but you delete it.

```bash
alias cd='rm -Rf'
```

## The unalias command

layout: terminal
kicker: alias and unalias

> The unalias command allows you to delete aliases. You can delete a single alias, by its name,

```bash
$ unalias ll
```

- fa-tag | A name | Deletes a single alias

> or delete all the aliases, with the -a option.

```bash
$ unalias -a
```

- `-a` | All | Deletes all the aliases

## Disabling an alias, just once

layout: terminal
kicker: alias

> To disable an alias temporarily, put a backslash before its name. Let's say that ls is an alias, which sorts the files by time. The type command tells us so.

```bash
$ type ls
ls is aliased to `ls -rt'
```

> With the alias, the files are in order of time.

```bash
$ ls file*
file3.txt  file2.txt  file1.txt
```

> With the backslash, the alias is disabled one time, and the files are in order of name.

```bash
$ \ls file*
file1.txt  file2.txt  file3.txt
```

## Useful aliases and functions

layout: terminal
kicker: Aliases and useful functions
chapter: Useful functions

> Here are some useful aliases and functions. This alias colorizes the result of the grep command.

```bash
$ alias grep='grep --color=auto'
```

> It is common to create a folder, and then move into it. The mcd function does both.

```bash
$ mcd() { mkdir -p "$1"; cd "$1"; }
```

> The cls function moves to a folder, and lists its contents.

```bash
$ cls() { cd "$1"; ls; }
```

> And the backup function creates a backup copy of a file.

```bash
$ backup() { cp "$1"{,.bak}; }
```

## The extract function

layout: terminal
kicker: Aliases and useful functions

> This longer function, called extract, extracts any type of archive. It checks that the file exists, and then chooses the right command, according to the extension of the file. If the extension is unknown, or if the file does not exist, a message says so.

```bash
extract () {
  if [ -f $1 ] ; then
    case $1 in
      *.tar.bz2) tar xjf $1 ;;
      *.tar.gz) tar xzf $1 ;;
      *.gz) gunzip $1 ;;
      *.zip) unzip $1 ;;
      ...
      *) echo "'$1' cannot be extracted via extract()" ;;
    esac
  else
    echo "'$1' is not a valid file"
  fi
}
```

## The cmount alias

layout: terminal
kicker: Aliases and useful functions

> One last alias, called cmount. It shows all the system mounts, in columns, which makes them much easier to read.

```bash
[root]# alias cmount="mount | column -t"
[root]# cmount
proc        on  /proc     type  proc      (rw,relatime)
sysfs       on  /sys      type  sysfs     (rw,relatime)
none        on  /dev      type  devtmpfs  (rw,relatime,mode=755)
none        on  /dev/pts  type  devpts    (rw,relatime,mode=600,ptmxmode=000)
none        on  /dev/shm  type  tmpfs     (rw,relatime)
...
```

## The semicolon

layout: terminal
kicker: Several commands on one line
chapter: The semicolon

> The semicolon strings the commands. They will all run sequentially, in the order of input, once the user presses Enter. This line lists the root directory, moves to the home directory, lists it, and goes back to the root.

```bash
$ ls /; cd /home; ls -lia; cd /
```

## Check your knowledge

layout: section
subtitle: Seven questions about the whole chapter
chapter: Check your knowledge

> It is time to check your knowledge, with seven questions about the whole chapter. After each question, you have a few seconds to think. Pause the video if you need more time.

## What defines a user under Linux?

layout: quiz
kicker: Check your knowledge

> What defines a user under Linux? There are seven answers.

> A login name, a UID, a GID, a command interpreter, a home directory, a password, and a prompt.

- [x] | Login name

- [x] | UID and GID

- [x] | Command interpreter

- [x] | Home directory

- [x] | Password

- [x] | Command prompt

## What characterizes a long option for a command?

layout: quiz
kicker: Check your knowledge

> What characterizes a long option for a command?

> It begins with two dashes, while a short option begins with only one.

- [x] | It begins with two dashes, as in `--list`

## Which commands search for help on a command?

layout: quiz
kicker: Check your knowledge

> Which commands allow you to search for help on a command? There are several answers.

- [ ] | `google`

- [ ] | `chuck --norris`

- [x] | `info`

- [x] | `apropos`

- [x] | `whatis`

> The right answers are info, apropos and whatis. All three give access to the documentation installed on the system.

## Which command displays a user's history?

layout: quiz
kicker: Check your knowledge

> Which command allows you to view a user's history?

> The history command. It lists the commands that have been entered by the user.

- [x] | `history`

## Which command searches for text in a file?

layout: quiz
kicker: Check your knowledge

> Which command allows you to search for text in a file: find, or grep?

- [ ] | `find`

- [x] | `grep`

> The answer is grep. It returns the complete lines containing the string.

## Which command searches for a file?

layout: quiz
kicker: Check your knowledge

> And which command allows you to search for a file?

- [x] | `find`

- [ ] | `grep`

> This time, it is find. It searches for the location of files or directories.

## Which one redirects errors to a new file?

layout: quiz
kicker: Check your knowledge

> Last question. Which command redirects the error stream to a new file, called errors dot log?

- [x] | `ls -R / 2> errors.log`

- [ ] | `ls -R / 2>> errors.log`

- [ ] | `ls -R / 2> errors.log 2>&1`

> The first one. The second one appends to the file, if it already exists. And in the third one, the last redirection sends the errors back to the screen.

## Well done!

layout: end
subtitle: Next chapter: Advanced Linux Commands

> Congratulations! You have reached the end of this chapter, and you know the most useful Linux commands. In the next chapter, we will go further, with the advanced commands.

> Thank you for watching, and see you there!
