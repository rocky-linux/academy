---
title: Search
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: whereis = where-is, ls = L-S, rm = R-M, /etc/passwd = et-see pass W-D, /tmp = the temp directory, passwd = pass W-D
---

# Search

Video version of `decks/admin_guide/03-commands.md`, part 7: find, whereis, grep and the meta-characters.

## Search

layout: cover
subtitle: Linux commands, part 7: find, whereis, grep and wildcards
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this seventh part about Linux commands, we learn how to search for files, and how to search for text in files.

## The find command

layout: terminal
kicker: Search for files
chapter: The find command

> The find command searches for the location of files or directories.

```bash
find directory [-name name] [-type type] [-user login] [-mtime days]
```

> First comes the directory to search. If it is not specified, find will search from the current directory.

> Then come the criteria: the name, the type, the owner, or the date of modification, in days.

## Two other criteria of find

layout: options
kicker: find

> It is also possible to search for files by their permissions, or by their size.

- `-perm permissions` | Search by permissions

- `-size size` | Search by size

> Since there are so many options to the find command, it is best to refer to its manual.

- `man find` | All the other options

## Execute a command on each result

layout: terminal
kicker: find -exec

> With the -exec option, find can execute a command on each result line. This one searches /tmp for all the files whose name ends with dot txt, and deletes them.

```bash
$ find /tmp -name "*.txt" -exec rm -f {} \;
```

- `{}` | The braces | Replaced by each result

- `\;` | The end | Closes the command to run

## Understand the -exec option

layout: terminal
kicker: find -exec

> Let's see how it works. The find command constructs a string, which represents the command to be executed. The braces are replaced with one of the results of the search, as many times as there are results.

```bash
$ find /tmp -name "*.txt"
/tmp/log1.txt
/tmp/log2.txt
/tmp/log3.txt
```

> So, if find finds three files, called log1, log2 and log3, this will give us three deletions.

```bash

rm -f /tmp/log1.txt ; rm -f /tmp/log2.txt ; rm -f /tmp/log3.txt ;
```

## Why the backslash?

layout: cards
kicker: find -exec

> At the end of the command, the semicolon is a special character of the shell. It must be protected by a backslash, to prevent it from being interpreted too early, by the shell instead of the find command.

- `\;` | Protected semicolon | Not interpreted by the shell, but passed to `find`

> And here is a tip. To delete files, the delete option of find does the same thing.

- fa-lightbulb | A shorter way | `find /tmp -name "*.txt" -delete`

## The whereis command

layout: terminal
kicker: The files of a command
chapter: The whereis command

> The whereis command searches for the files related to a command. For example, where is the ls command?

```bash
$ whereis -b ls
ls: /usr/bin/ls
```

> The -b option searches only for the binary file,

- `-b` | Binary file only

> -m only for the manual pages,

- `-m` | Manual pages only

> and -s only for the source files.

- `-s` | Source files only

## The grep command

layout: terminal
kicker: Search in a file
chapter: The grep command

> The grep command searches for a string in a file. It returns the complete line containing the string you are looking for.

```bash
$ grep -w "root:" /etc/passwd
root:x:0:0:Super User:/root:/bin/bash
operator:x:11:0:operator:/root:/usr/sbin/nologin
```

> Here, two lines of /etc/passwd contain the word root, followed by a colon: the one of root, and the one of operator, whose home directory is also that of root.

## The options of grep

layout: options
kicker: grep

> The -i option ignores the case of the searched string.

- `-i` | Ignore the case of the string

> The -v option excludes the lines containing the string.

- `-v` | Exclude the lines containing the string

> And the -w option searches for the exact word.

- `-w` | Search for the exact word

> It is also possible to search in a whole file tree, with the capital R option.

- `-R` | Search in a file tree

## Beginning and end of a line

layout: terminal
kicker: grep

> Two special characters are very useful. The caret searches for a string at the beginning of a line.

- `^` | Beginning | At the start of a line

> And the dollar sign searches at the end of a line.

- `$` | End | At the end of a line

> With the caret, only the line that begins with root is displayed.

```bash
$ grep -w "^root" /etc/passwd
root:x:0:0:Super User:/root:/bin/bash
```

## A very powerful command

layout: terminal
kicker: grep

> The grep command is very powerful, and it is highly recommended to consult its manual. It has many derivatives. In this last example, we search for a string in all the files of the Apache configuration.

```bash
$ grep -R "Virtual" /etc/httpd
```

## The meta-characters

layout: cards
kicker: Wildcards
chapter: The meta-characters

> Let's finish with the meta-characters, also known as wildcards. They replace one or more characters, or even an absence of characters, during a search. They can be combined.

> The star replaces a string composed of any characters. It can also represent an absence of character.

- `*` | Star | Any characters, or none

> The question mark replaces a single character, whatever it is.

- `?` | Question mark | A single character, whatever it is

> The square brackets specify the values that a single character can take.

- `[ ]` | Square brackets | A single character, from a list of values

## Any characters

layout: terminal
kicker: Meta-characters

> Here are five files, whose names begin with test. The star finds them all, including the one that is simply called test.

```bash
$ find /home -name "test*"
/home/rockstar/test
/home/rockstar/test1
/home/rockstar/test11
/home/rockstar/tests
/home/rockstar/test362
```

> Meta-characters allow more complex searches, by replacing all or part of a word. Simply replace the unknowns with these special characters.

## One character

layout: terminal
kicker: Meta-characters

> With the question mark, only the names with exactly one more character are found.

```bash
$ find /home -name "test?"
/home/rockstar/test1
/home/rockstar/tests
```

> And here, we combine the square brackets and the star. After test comes 1, 2 or 3, and then anything.

```bash
$ find /home -name "test[123]*"
/home/rockstar/test1
/home/rockstar/test11
/home/rockstar/test362
```

## Two things to remember

layout: cards
kicker: Meta-characters

> Always surround words containing meta-characters with double quotes. This prevents them from being replaced by the names of the files that meet the criteria.

- fa-quote-left | Double quotes | Always around words with meta-characters

> And do not confuse the meta-characters of the shell with those of the regular expressions. The grep command uses the second ones.

- fa-triangle-exclamation | Regular expressions | Other meta-characters, used by `grep`

## Up next

layout: end
subtitle: Part 8: redirects and pipes

> You can now search for files, and for text in files. In the next part, we will combine commands, with redirects and pipes.

> Thank you for watching!
