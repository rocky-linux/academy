---
title: VI text editor: search, replace and ex commands
course: Rocky Linux Academy · Admin Guide · Chapter 5
voice: af_heart
speed: 1.0
pronounce: VI = V-I, vi = V-I, vimtutor = vim-tutor, .exrc = dot E-X-R-C, nonu = no-N-U, nu = N-U, nonumber = no-number, ic = I-C, wq = W-Q
---

# VI text editor: search, replace and ex commands

Video version of `decks/admin_guide/05-vi.md`, part 3: ex commands and other functions.

## VI text editor

layout: cover
subtitle: Part 3: ex commands
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this last part about the VI editor, you will learn how to search and replace text, and how to manage files, with the ex commands.

## The ex commands

layout: list
kicker: Ex mode
chapter: The ex commands

> The ex mode allows you to act on the file: saving, layout, options, and so on. It is also where search and replace commands are entered.

- fa-file-lines | Act on the **file** | Save, layout, options, search, replace

> To switch to ex mode, from command mode, type a colon.

- `:` | A **colon** | From the command mode

> The commands are displayed at the bottom of the page, and must be validated with the Enter key.

- fa-check | **Enter** | Validates the command

## File line numbers

layout: options
kicker: Ex commands

> To show the line numbers, type a colon, then set nu, or the longer set number.

- :set nu | Show the line numbers | or `:set number`

> To hide them, type set nonu, or set nonumber.

- :set nonu | Hide the line numbers | or `:set nonumber`

## Search for a string

layout: options
kicker: Ex commands
chapter: Search for a string

> To search for a string from the cursor, type a slash, followed by the string. To search before the cursor, type a question mark.

- /string | Search from the cursor

- ?string | Search before the cursor

> Then, the lowercase n key finds the next matching string, and the capital N key, the previous one.

- n | Next matching string

- N | Previous matching string

## One character among several

layout: options
kicker: Search for a string

> There are wildcards to facilitate the search in VI. Square brackets search for a single character, whose possible values are specified, or for a range of characters.

- `[ ]` | One of the specified characters, or a range

> In this example, we search for word, with a capital or a lowercase w.

- /[Ww]ord | word or Word

> And here, for a number from 1 to 9, followed by word.

- /[1-9]word | 1word, 2word...

## Beginning and end of a line

layout: options
kicker: Search for a string

> The caret searches for lines that begin with the characters that follow it. Here, the lines that begin with Word.

- ^ | Lines that begin with... | `/^Word`

> The dollar sign, after the characters, searches for lines that end with them. Here, the lines that end with Word.

- $ | Lines that end with... | `/Word$`

## Any character, any number of times

layout: options
kicker: Search for a string

> The dot searches for any single character, except newline characters. This example finds Word, or Ward.

- . | Any single character | `/W.rd`: Word, Ward...

> The asterisk is the number of times the previous character matches: 0 times, or any number of times.

- * | The previous character, 0 or more times | `/W*d`

> And if you want to ignore case when matching strings, temporarily, type a colon, then set ic.

- :set ic | Ignore case

## Replace a string

layout: options
kicker: Ex commands
chapter: Replace a string

> To replace a string, type the lines concerned, the letter s, the searched string, and the new one, separated by slashes. From 1 to dollar means from the first to the last line of the text. You can also start at 0, the absolute beginning of the file.

- :1,$ s/search/replace | From the first to the last line | or `:0,$`

> You can also give the numbers of the lines, from n to m.

- :n,m s/search/replace | From line `n` to line `m`

> By default, only the first occurrence found of each line is replaced. To force the replacement of each occurrence, you have to add a slash and the letter g at the end of the command.

- :n,m s/search/replace/g | Each occurrence of the line

> And the percent sign browses the entire file.

- :% s/search/replace | The entire file

## Delete lines

layout: options
kicker: Ex commands
chapter: Delete lines

> Ex commands can also delete lines. To delete the lines from n to m, give their numbers, followed by the letter d.

- :n,md | Lines `n` to `m`

> With the letter g, which stands for global, you can delete the blank lines,

- :g/^$/d | The blank lines

> the lines on which a string is located, or, with an exclamation mark, those that do not contain it,

- :g/string/d | The lines that contain a string

- :g!/string/d | The lines that do not contain it

> or all the lines that begin with a hash sign.

- :g/^#/d | The lines that begin with `#`

## Save and reload

layout: options
kicker: File operations
chapter: File operations

> Let's look at the file operations. To save the file, type a colon, then w. Add a file name, to save under another name.

- :w | Save the file

- :w file | Save under another name

> You can also save only some lines, from n to m, in another file.

- :n,m w file | Save lines `n` to `m` in another file

> And the letter e, with an exclamation mark, reloads the last record of the file.

- :e! | Reload the last record of the file

## Read and quit

layout: options
kicker: File operations

> The letter r, with a file name, pastes the content of another file after the cursor.

- :r file | Paste the content of another file

> The letter q quits, without saving. If the file has been modified but not saved, add an exclamation mark.

- :q | Quit without saving

- :q! | Quit a file modified but not saved

> And wq, or x, exits the file and saves it.

- :wq, :x | Exit and save

## Options at startup

layout: terminal
kicker: Other functions
chapter: Other functions

> It is possible to execute VI by specifying the options to be loaded for the session. To do this, you must use the -c option. Here, VI shows the line numbers.

```bash
$ vi -c "set nu" /home/rockstar/file
```

- -c | Command | For this session

> It is also possible to enter the ex commands in a file named .exrc, put in the login directory of the user. At each VI or vim startup, the commands will be read and applied.

- .exrc | File | Read at each startup

## The vimtutor command

layout: terminal
kicker: Other functions

> There is a tutorial for learning how to use VI. It is accessible with the command vimtutor.

```bash
$ vimtutor
```

## End of the chapter

layout: end
subtitle: Next chapter: Users

> This chapter is now finished, and you can edit a text with the VI editor. In the next chapter, we will learn how to manage users.

> Thank you for watching, and see you there!
