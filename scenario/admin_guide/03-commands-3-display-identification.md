---
title: Display and identification
course: Rocky Linux Academy · Admin Guide · Chapter 3
voice: af_heart
speed: 1.0
pronounce: whoami = who-am-I, id = I-D
---

# Display and identification

Video version of `decks/admin_guide/03-commands.md`, part 3: clear, echo, date, id, who and whoami.

## Display and identification

layout: cover
subtitle: Linux commands, part 3: clear, echo, date, id and who
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this third part about Linux commands, we look at the display on the terminal, and at the identification of the users.

## The clear command

layout: cards
kicker: Display
chapter: The clear command

> The clear command clears the contents of the terminal screen. More accurately, it shifts the display, so that the command prompt is at the top of the screen, on the first line.

- fa-arrow-up | The prompt | Goes to the top of the screen

> On a physical terminal, the display will be permanently hidden.

- fa-display | Physical terminal | The display is permanently hidden

> In a graphical interface, a scrollbar will allow you to go back in the history of the virtual terminal.

- fa-window-maximize | Virtual terminal | A scrollbar allows you to go back

> And here is a tip: Control L has the same effect as the clear command.

- fa-lightbulb | Ctrl + L | Same effect as `clear`

## The echo command

layout: terminal
kicker: Display a string
chapter: The echo command

> The echo command is used to display a string of characters. It is most commonly used in administration scripts, to inform the user during execution.

```bash
$ echo "123";echo "456"
123
456
```

> By default, echo adds a new line at the end of the string. So these two commands display two lines.

- fa-bars | By default | A new line after the string

> With the -n option, there is no new line, and the second string follows the first one.

```bash
$ echo -n "123";echo "456"
123456
```

- `-n` | No new line | The next output follows

## The special sequences of echo

layout: options
kicker: echo -e

> For various reasons, the script developer may need to use special sequences, which start with a backslash. In this case, add the -e option, which allows the interpretation of the sequences.

> Among the frequently used ones, there is the beep,

- `\a` | Sends a beep

> the back character,

- `\b` | Back

> the line break, which is very common,

- `\n` | Adds a line break

> and the tabs, horizontal or vertical.

- `\t` | Adds a horizontal tab

- `\v` | Adds a vertical tab

## The -e option in practice

layout: terminal
kicker: echo -e

> Here is the difference. Without the option, the sequence is displayed as it is.

```bash
$ echo "123\n456"
123\n456
```

> With the -e option, it is interpreted, and becomes a line break.

```bash
$ echo -e "123\n456"
123
456
```

## The date command

layout: terminal
kicker: Date and time
chapter: The date command

> The date command displays the date and time.

```bash
$ date
Mon May 24 16:46:53 CEST 2021
```

> It can also display a given date, with the -d option, and format it. In this example, the percent j format shows only the day of the year: May 17, 2021 was day number 137.

```bash
$ date -d 20210517 +%j
137
```

- `-d` | A given date | Year, month and day

- `+%j` | A format | The day of the year

> Be careful: the format of a date can change, depending on the language defined in the LANG environment variable.

- fa-language | `$LANG` | The language changes the format

## The formats of the date

layout: options
kicker: date

> The display of the date can follow many formats. Each one is a plus sign, a percent sign, and a letter. Some give full names, for the day of the week or the month.

- `+%A` | Full weekday name | e.g., Sunday

- `+%B` | Full month name | e.g., January

> Some give a complete date, in the format of your language, or as year, month and day.

- `+%c` | Date and time | e.g., Thu Mar 3 23:05:25 2005

- `+%d` | Day of the month | e.g., 01

- `+%F` | Date in `YYYY-MM-DD` format

- `+%Y` | Year

## Months are not minutes

layout: options
kicker: date

> Case is important. The lowercase m gives the month, while the uppercase M gives the minutes.

- `+%H` | Hour | 00..23

- `+%j` | Day of the year | 001..366

- `+%m` | Month number | 01..12

- `+%M` | Minute | 00..59

> The uppercase R gives the time, in hours and minutes. As for the lowercase s, it counts the seconds since January 1, 1970: the epoch.

- `+%R` | Time in `hh:mm` format

- `+%s` | Seconds since January 1, 1970

## Seconds, weeks and days

layout: options
kicker: date

> Let's finish with the seconds, the full time,

- `+%S` | Second | 00..60

- `+%T` | Time in `hh:mm:ss` format

> the day of the week, where 1 is for Monday, the number of the week,

- `+%u` | Day of the week | `1` for Monday

- `+%V` | Week number

> and the date, in the usual form of your language.

- `+%x` | Date in the format of your language

## Changing the date of the system

layout: terminal
kicker: date

> The date command also allows you to change the date and time of the system. In this case, use the -s option. Only the administrator can do it.

```bash
[root]# date -s "2021-05-24 10:19"
```

> After the option, give the year, the month and the day, then the hours and the minutes. The seconds are optional.

```bash

date -s "yyyy-MM-dd hh:mm[:ss]"
```

## The id command

layout: terminal
kicker: Identification
chapter: id, whoami and who

> Let's move on to identification. The id command is used to display information about users and groups.

```bash
$ id rockstar
uid=1000(rockstar) gid=1000(rockstar) groups=1000(rockstar),10(wheel)
```

> We see the identifier of the user, their main group, and all their groups. By default, without a user name, the information of the currently logged in user is displayed.

## The options of id

layout: options
kicker: id

> The options display only one piece of information: the identifier of the user,

- `-u` | The UID of the user

> of their main group,

- `-g` | The GID of the main group

> or of all their groups.

- `-G` | The GIDs of all the groups

> Add the -n option to one of them, to get names instead of numeric identifiers.

- `-n` | Names instead of numbers | with `-u`, `-g` or `-G`

## The whoami command

layout: terminal
kicker: Identification

> The whoami command displays the login of the current user. The name says it all: who am I?

```bash
$ whoami
rockstar
```

## The who command

layout: terminal
kicker: Identification

> The who command, alone, displays the names of the logged in users.

```bash
$ who
rockstar tty1   2021-05-24 10:30
root     pts/0  2021-05-24 10:31
```

> The second column shows where they are. TTY represents a terminal.

- `tty` | Terminal | A physical one

> PTS represents a virtual console, in a graphical environment. The number after it is the instance of the virtual console.

- `pts/` | Virtual console | 0, 1, 2...: its instance

> The -r option displays the runlevel. We will come back to it in the chapter about the startup.

- `-r` | Runlevel | See the chapter "startup"

## Why look at the logged in users?

layout: cards
kicker: who

> Since Linux is multi-user, it is possible that multiple sessions are open on the same station, either physically, or over the network.

- fa-users | Several sessions | Physically, or over the network

> It is interesting to know which users are logged in, if only to communicate with them, by sending messages.

- fa-comments | Communication | Send messages to the logged in users

## Up next

layout: end
subtitle: Part 4: the file tree

> You can now display text and dates, and identify the users. In the next part, we will move within the file tree.

> Thank you for watching!
