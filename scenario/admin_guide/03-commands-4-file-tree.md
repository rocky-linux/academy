---
title: File tree
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: ls = L-S, cd = C-D, pwd = P-W-D, inode = I-node, /etc = et-see, /tmp = the temp directory, /var = var, -a = eh, -A = capital eh, ll = L-L, du = D-U
---

# File tree

Video version of `decks/admin_guide/03-commands.md`, part 4: the file tree, pwd, cd and ls.

## File tree

layout: cover
subtitle: Linux commands, part 4: pwd, cd and ls
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this fourth part about Linux commands, we discover the file tree, and how to move in it.

## An inverted tree

layout: cards
kicker: File tree
chapter: The file tree

> In Linux, the file tree is an inverted tree, called a single hierarchical tree. Its root is the directory called slash.

- fa-folder-tree | Root | The directory `/`, at the top of the tree

> The current directory is the directory where the user is located.

- fa-location-dot | Current directory | Where the user is located

> The connection directory is the working directory associated with the user. By default, the login directories are stored in the home directory.

- fa-house | Connection directory | By default, stored in `/home`

> When the user logs in, the current directory is the login directory.

- fa-user | At login | The current directory is the login directory

## Absolute or relative path?

layout: cards
kicker: File tree

> There are two ways to reference a file. An absolute path starts from the root, and traverses the entire tree, down to the file.

- `/` | Absolute path | `/home/GroupA/alice/myfile`

> A relative path references that same file from the current directory. In this example, the two dots refer to the parent directory of the current directory.

- `..` | Relative path | `../alice/myfile`

## An example of paths

layout: split
kicker: File tree

![A tree of folders: home, GroupA, then bob and alice, with myfile in alice](../../decks/admin_guide/images/commands-pathabsolute.png)

> Let's take an example. We are in the directory of bob, and we are looking for the location of myfile.

> By an absolute path, the current directory does not matter. We start at the root, and work our way down to home, group A, alice, and finally myfile.

- fa-arrow-down | Absolute path | `/home/GroupA/alice/myfile`

> By a relative path, our starting point is bob. We go up one level, into group A, then down into the directory of alice, and finally to myfile.

- fa-arrow-turn-up | Relative path | `../alice/myfile`

## Two references in every directory

layout: options
kicker: File tree

> A directory, even if it is empty, will necessarily contain at least two references. One dot is a reference to itself.

- `.` | The directory itself

> Two dots are a reference to its parent directory.

- `..` | The parent directory

## Writing a relative path

layout: list
kicker: File tree

> A relative path can thus start with one dot or two dots. When it refers to a subdirectory or a file in the current directory, the first dot is often omitted.

- fa-folder-open | `./` is **often omitted** | For a file of the current directory

> It is only really required to run an executable file.

- fa-play | Required to **run** a file | An executable one, in the current directory

> Errors in paths can cause many problems: folders or files created in the wrong places, unintentional deletions, and so on.

- fa-triangle-exclamation | Beware of **errors** | Wrong places, unintentional deletions

> It is therefore strongly recommended to use auto-completion when entering paths.

- fa-wand-magic-sparkles | Use **auto-completion**

## The pwd command

layout: terminal
kicker: Print Working Directory
chapter: pwd and cd

> The pwd command, for Print Working Directory, displays the absolute path of the current directory.

```bash
$ pwd
/home/rockstar
```

> To use a relative path, or to move to another directory, you must know your location in the file tree.

- fa-location-dot | Where am I? | Needed for a relative path

> Depending on the shell and its configuration, the command prompt will also display the absolute or relative path of the current directory.

- fa-terminal | The prompt | May display the path too

## The cd command

layout: terminal
kicker: Change Directory

> The cd command, for Change Directory, allows you to change the current directory. In other words, to move through the tree. Let's go to /tmp, and check with pwd.

```bash
$ cd /tmp
$ pwd
/tmp
```

> And with no arguments, the cd command brings you back to your home directory.

```bash
$ cd
$ pwd
/home/rockstar
```

## The ls command

layout: terminal
kicker: List a directory
chapter: The ls command

> The ls command displays the contents of a directory. Here, there is only the directory of our user.

```bash
$ ls /home
rockstar
```

> With the -a option, it displays all the files, even the hidden ones. In Linux, hidden files are those beginning with a dot. So we find here our two references, the directory itself and its parent.

```bash
$ ls -a /home
.  ..  rockstar
```

- `-a` | All the files | Even hidden, like `.file`

> Two other options are very common: -i displays the inode numbers, and -l uses a long listing format, with one line for each file or directory.

- `-i` | Inode numbers

- `-l` | Long listing format | One line for each file

## Many other options

layout: options
kicker: ls

> The ls command, however, has a lot of options, as you can see in its manual. The -d option displays information about a directory, instead of listing its contents.

- `-d` | The directory itself, not its contents

- `-g` | Like `-l`, but without the owner

> With -h, for human readable, the sizes are displayed in the most appropriate format, such as kilobytes or megabytes. It needs the -l option.

- `-h` | Human readable sizes, with `-l`

- `-s` | Allocated size of each file, in blocks

> The -A option hides our two references, and the capital R option also displays the contents of the subdirectories.

- `-A` | All the files, except `.` and `..`

- `-R` | Subdirectories too, recursively

> With -F, a sign shows the type of the file: a slash for a directory, a star for an executable, and an at sign for a symbolic link. And -X sorts the files by extension.

- `-F` | Type: `/` directory, `*` executable, `@` link

- `-X` | Sorted by extension

## The long listing format

layout: terminal
kicker: ls -lia

> Let's have a look at the columns generated by the long listing format, with the inode numbers.

```bash
$ ls -lia /home
...
78489 drwx------. 4 rockstar rockstar 4096 Oct 25 08:10 rockstar
```

## The columns, one by one

layout: options
kicker: ls -lia

> The first column is the inode number. Then come the type of the file, d for a directory, and the rights.

- 78489 | Inode number

- `drwx------` | File type (`d`) and rights (`rwx------`)

> The next number is the number of hard links of a file. For a directory, it is the number of subdirectories, including our two references.

- 4 | Hard links, or number of subdirectories

> Next, the user and the group that own the file.

- rockstar | User ownership

- rockstar | Group ownership

> Then the size. For a directory, it is not the size of its content. To get that total, use the du command, with the options -s and -h.

- 4096 | Size | total of a directory: `du -sh rockstar/`

> And finally, the date of the last modification, and the name of the file or directory.

- Oct 25 08:10 | Last modified date

- rockstar | Name of the file or directory

## The ll alias

layout: terminal
kicker: ls

> Aliases are frequently set in common distributions. This is the case of ll, a shortcut to the long listing format.

```bash
alias ll='ls -l --color=auto'
```

## The latest files

layout: terminal
kicker: Advanced examples of ls
chapter: Advanced examples of ls

> Here are some advanced examples. First, list the files of /etc in order of last modification. The -t option sorts by date, and -r reverses the order, so the latest files are at the end.

```bash
$ ls -ltr /etc
total 1332
-rw-------.  1 root root    122 May 12  2021 securetty
-rw-r--r--.  1 root root    272 May 17  2021 mailcap
-rw-r--r--.  1 root root    662 May 29  2021 logrotate.conf
...
-rw-r--r--.  2 root root     85 Nov 18 17:04 resolv.conf
-rw-r--r--.  1 root root     44 Nov 18 17:04 adjtime
```

## Files larger than one megabyte

layout: terminal
kicker: Advanced examples of ls

> Now, list the files of /var that are larger than 1 megabyte, but less than 1 gigabyte. This example uses the grep command with regular expressions. If you are a novice, don't struggle too much with them.

```bash
$ ls -lhR /var/ | grep ^\- | grep -E " [0-9.]+M "
...
-rw-r--r--. 1 apache apache 1.2M May 10 13:02 XB RiyazBdIt.ttf
-rw-r--r--. 1 apache apache 1.2M May 10 13:02 XB RiyazBd.ttf
-rw-r--r--. 1 apache apache 1.1M May 10 13:02 XB RiyazIt.ttf
...
```

> Of course, we highly recommend that you use the find command, made for this kind of search.

```bash
$ find /var -size +1M -a -size -1024M -a -type f -exec ls -lh {} \;
```

## The rights of a folder

layout: terminal
kicker: Advanced examples of ls

> To find out the rights of a folder, for example /etc, this command would not be appropriate. By default, it displays what is inside the folder.

```bash
$ ls -l /etc
total 1332
-rw-r--r--.  1 root root     44 Nov 18 17:04 adjtime
-rw-r--r--.  1 root root   1512 Jan 12  2010 aliases
...
```

> For the folder itself, add the -d option.

```bash
$ ls -ld /etc
drwxr-xr-x. 69 root root 4096 Nov 18 17:05 /etc
```

## Sizes and dates

layout: terminal
kicker: Advanced examples of ls

> The capital S option sorts the files by size, the largest first.

```bash
$ ls -lhS
```

> And the format of the date can be chosen, with the time style option. It uses the same codes as the date command.

```bash
$ ls -l --time-style="+%Y-%m-%d %m-%d %H:%M" /
total 24
lrwxrwxrwx.   1 root root    7 2025-04-02 04-02 00:00 bin -> usr/bin
dr-xr-xr-x.   5 root root 4096 2025-04-02 04-02 00:00 boot
...
```

## Trailing slash and hidden extensions

layout: terminal
kicker: Advanced examples of ls

> By default, ls does not display the last slash of a folder. In some cases, for scripts for example, it is useful to add it, with the -F option.

```bash
$ ls -dF /etc
/etc/
```

> And finally, it is possible to hide some extensions. Here, the files that end with dot conf do not appear.

```bash
$ ls /etc --hide=*.conf
```

## Up next

layout: end
subtitle: Part 5: files and directories

> You can now move within the file tree, and list its contents. In the next part, we will create, delete, move and copy files and directories.

> Thank you for watching!
