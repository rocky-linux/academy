---
title: VI text editor: open, save and modes
course: Rocky Linux Academy · Admin Guide · Chapter 5
voice: af_heart
speed: 1.0
pronounce: VI = V-I, vi = V-I, wq = W-Q, nowrap = no-wrap
---

# VI text editor: open, save and modes

Video version of `decks/admin_guide/05-vi.md`, part 1: the vi command and the operating modes.

## VI text editor

layout: cover
subtitle: Part 1: open, save and modes
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this chapter, you will learn how to work with VI, the visual editor. This first part is about opening and saving a file, and the modes of the editor.

## Objectives

layout: list
kicker: VI text editor

> In this chapter, future Linux administrators will learn how to use the main commands of the VI editor,

- fa-keyboard | Use the **main commands** | Of the VI editor

> and how to modify a text with it.

- fa-pen | **Modify** a text | With the VI editor

## Visual, or VI

layout: cards
kicker: VI text editor
chapter: The VI editor

> VI is a very popular text editor under Linux, despite its limited ergonomics. It is an editor entirely in text mode: each action is done with a key on the keyboard, or dedicated commands.

- fa-keyboard | Text mode | Each action is a key, or a command

> It is very powerful, but above all very practical, since it is minimal for basic applications. It is therefore accessible in case of system failure.

- fa-triangle-exclamation | Minimal | Accessible in case of system failure

> And it is universal: it is present on all Linux distributions, and under Unix. This makes it a crucial tool for the administrator.

- fa-globe | Universal | On all Linux distributions, and under Unix

## What does it do?

layout: list
kicker: VI text editor

> Its functionalities are: to insert, delete and modify text,

- fa-pen | **Insert**, delete, modify | Text

> to copy words, lines or blocks of text,

- fa-copy | **Copy** | Words, lines or blocks of text

> and to search and replace characters.

- fa-magnifying-glass | **Search** and replace | Characters

## The vi command

layout: terminal
kicker: Open the editor
chapter: The vi command

> The vi command opens the VI text editor. It is followed by the name of a file.

```bash
vi [-c command] [file]
$ vi /home/rockstar/file
```

> The -c option executes VI by specifying a command at the opening.

- -c | Command | Executed at the opening

## Which file?

layout: cards
kicker: The vi command

> If the file exists, it is read by VI, which is placed in command mode.

- fa-file-lines | The file exists | It is read by VI

> If the file does not exist, VI opens a blank file, and an empty page is displayed on the screen. When the file is saved, it will take the name specified with the command.

- fa-file | It does not exist | An empty page, saved under the specified name

> If you do not specify a file name, VI also opens a blank file. You will have to give a file name when you save it.

- fa-circle-question | No file name | An empty page, give a name to save it

## The vim editor

layout: terminal
kicker: VI, improved

> The vim editor takes the interface and functions of VI, with many improvements.

```bash
vim [-c command] [file]
```

> Among these improvements, the user has syntax highlighting, which is very useful for editing shell scripts or configuration files.

- fa-code | Highlighting | Of the syntax

## The buffer file

layout: list
kicker: During a session

> During a session, VI uses a buffer file, in which it records all the changes made by the user.

- fa-memory | A **buffer** file | Records all the changes

> As long as the user has not saved their work, the original file is not modified.

- fa-lock | The **original** file | Not modified until you save

## Long lines

layout: cards
kicker: During a session

> A line of text is ended by pressing Enter. But if the screen is not wide enough, VI makes automatic line breaks. This is the wrap configuration, by default.

- fa-align-left | `wrap` | Automatic line breaks, by default

> These line breaks may not be desired. This is the nowrap configuration.

- fa-arrow-right | `nowrap` | No automatic line breaks

## Save and exit

layout: options
kicker: The vi command
chapter: Save and exit

> To exit VI, from the command mode, press the colon. Then, type q to exit without saving, like quit,

- :q | Exit without saving | quit

> w to save your work, like write,

- :w | Save your work | write

> and wq, or x, to save and exit.

- :wq, :x | Save and exit | write quit, or exit

> In command mode, you can also press the capital Z key, twice in a row, to save and exit.

- ZZ | Save and exit | Without the colon

> To force the exit without confirmation, you must add an exclamation mark to the previous commands.

- ! | Force | such as `:q!`

## Save your work regularly!

layout: quote
kicker: Be careful

> Be careful: there is no periodic backup. So you must remember to save your work regularly.

- fa-floppy-disk | There is no **periodic** backup

## Three working modes

layout: cards
kicker: Operating mode
chapter: The operating modes

> In VI, there are three working modes. The philosophy of VI is to alternate between the command mode,

- fa-terminal | Command | The default mode

> and the insertion mode.

- fa-pen | Insertion | To type text

> The third mode, ex, is a footer command mode, from an old text editor.

- fa-window-minimize | Ex | Commands in the footer

## The command mode

layout: list
kicker: Operating mode

> The command mode is the default mode, when VI starts up. To access it from any of the other modes, simply press the Escape key.

- Esc | The **default** mode | `ESC` brings you back from any other mode

> Here, the keyboard is used to give commands, not to write text. These are essentially commands for editing text: copy, paste, undo, and so on.

- fa-keyboard | Each key is a **command** | Copy, paste, undo...

> The commands are not displayed on the screen.

- fa-eye-slash | **Not displayed** | On the screen

## The insert mode

layout: list
kicker: Operating mode

> The insert mode is the text modification mode. To access it from the command mode, you have to press special keys, that will perform an action in addition to changing the mode.

- fa-pen | **Text** modification | With special keys, from the command mode

> The text is not entered directly into the file, but into a buffer zone in the memory. The changes are only effective when the file is saved.

- fa-memory | In a **buffer** | Until the file is saved

## The ex mode

layout: list
kicker: Operating mode

> The ex mode is the file modification mode. To access it, you must first switch to command mode, then enter the ex command, frequently starting with a colon.

- `:` | **File** modification | From the command mode

> The command is validated by pressing the Enter key.

- fa-check | **Enter** | Validates the command

## Up next

layout: end
subtitle: Part 2: move, insert and edit

> You can now open and leave VI, and you know its three modes. In the next part, we will move the cursor, and insert, delete, copy and paste text.

> Thank you for watching!
