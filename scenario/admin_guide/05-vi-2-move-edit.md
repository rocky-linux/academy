---
title: VI text editor: move, insert and edit
course: Rocky Linux Academy · Admin Guide · Chapter 5
voice: af_heart
speed: 1.0
pronounce: VI = V-I, "i" = i, "o" = o, "a" = eh, "A" = capital eh, "I" = capital I, "O" = capital O, dw = D-W, yw = Y-W, cw = C-W, dd = D-D, yy = Y-Y, dL = D-capital-L, dG = D-capital-G, "G" = capital G, "H" = capital H, "M" = capital M, "L" = capital L
---

# VI text editor: move, insert and edit

Video version of `decks/admin_guide/05-vi.md`, part 2: moving the cursor; inserting text; characters, words and lines.

## VI text editor

layout: cover
subtitle: Part 2: move, insert and edit
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this second part about the VI editor, you will learn how to move the cursor, insert text, and delete, replace, copy and paste characters, words and lines.

## Moving the cursor

layout: list
kicker: Command mode
chapter: Moving the cursor

> In command mode, there are several ways to move the cursor. It is possible to move it character by character, but shortcuts exist to go faster.

- fa-arrows-up-down-left-right | Several **ways** | And shortcuts to go faster

> The mouse is not active in a text environment, but it is in a graphic environment.

- fa-computer-mouse | The **mouse** | Only in a graphic environment

> The cursor is placed under the desired character, and VI remains in command mode after the move.

- fa-terminal | Still in **command** mode | After moving the cursor

## From a character

layout: options
kicker: Moving the cursor
subtitle: With a number `n` first, such as `nh`: `n` characters

> To move one character, use the arrows. Or the lowercase h key to the left, and l to the right,

- Left, h | One character to the left

- Right, l | One character to the right

> k to go up, and j to go down.

- Up, k | One character up

- Down, j | One character down

> Type a number before the key, to move by this number of characters.

> The dollar sign, or the End key, moves to the end of the line. And 0, or the Home key, to the beginning of the line.

- $, End | To the end of the line

- 0, Home | To the beginning of the line

## From word to word

layout: options
kicker: Moving the cursor

> Words are made up of letters or numbers. Punctuation characters and apostrophes separate words.

> The w key moves one word to the right. With a number before, it moves by this number of words. If the line is finished, VI goes automatically to the next line.

- w, nw | One word, or `n` words, to the right

> The b key does the same to the left. If the cursor is in the middle of a word, b moves to the beginning of the word.

- b, nb | One word, or `n` words, to the left

## From any location on a line

layout: options
kicker: Moving the cursor

> The next keys are capital letters. "G" moves to the last line of the text. With a number before, it moves to the line with this number.

- G | Last line of the text

- nG | Line `n`

> "H" moves to the first line of the screen, "M" to the middle line, and "L" to the last line of the screen.

- H | First line of the screen

- M | Middle line of the screen

- L | Last line of the screen

## Inserting text

layout: list
kicker: Command mode
chapter: Inserting text

> In command mode, there are several ways to insert text. VI switches to insert mode after entering one of the keys that we are going to see.

- fa-pen | One **key** | Switches to insert mode

> So you will have to press the Escape key, to return to command mode.

- Esc | **Escape** | Returns to command mode

## Where to insert the text?

layout: options
kicker: Inserting text

> In relation to a character, the lowercase "i" key inserts text before it, like insert. And the lowercase "a" key inserts text after it, like append.

- i | Before a character | insert

- a | After a character | append

> In relation to a line, "I" inserts text at the beginning of the line, and "A", at the end of the line.

- I | At the beginning of a line

- A | At the end of a line

> In relation to the text, "O" inserts text before a line, and the lowercase "o", after a line.

- O | Before a line

- o | After a line

## Characters, words and lines

layout: list
kicker: Editing text
chapter: Characters

> VI allows text editing by managing characters, words and lines.

- fa-font | **Characters**, words, lines | Three ways to edit text

> In each case, it is possible to delete, replace, copy, cut and paste.

- fa-scissors | Five **operations** | Delete, replace, copy, cut, paste

> These operations are done in command mode.

- fa-terminal | In **command** mode | `ESC` to return to it

## Characters

layout: options
kicker: Editing text

> The lowercase x key deletes a character. With a number before, it deletes this number of characters.

- x, nx | Delete one, or `n` characters

> The lowercase r key, followed by a character, replaces the character under the cursor.

- r | Replace a character with another | `r`, then the character

> The capital R key replaces more than one character. It switches to replace mode, which is a kind of insert mode. So press Escape at the end.

- R | Replace several characters | `R`, the characters, then `ESC`

## Words

layout: options
kicker: Editing text
subtitle: With a number `n` first, such as `ndw`: `n` words
chapter: Words

> To delete a word, that is to say cut it, type dw. To copy a word, type yw. With a number before, they cut or copy this number of words.

- dw | Delete (cut) a word

- yw | Copy a word

> The lowercase p key pastes the word after the cursor, and the capital P key, before the cursor. With a number before, the word is pasted this number of times.

- p | Paste after the cursor

- P | Paste before the cursor

> And to replace a word, type cw, the new word, and Escape.

- cw | Replace a word | `cw`, the word, then `ESC`

## Two tips about words

layout: cards
kicker: Editing text

> It is necessary to position the cursor under the first character of the word to cut or copy. Otherwise, VI will only take the part of the word between the cursor and the end.

- fa-i-cursor | First character | Or only the end of the word is taken

> And to delete a word is to cut it. If it is not pasted afterwards, the word is simply deleted.

- fa-scissors | Delete is cut | Not pasted? The word is deleted

## Lines

layout: options
kicker: Editing text
subtitle: With a number `n` first, such as `ndd`: `n` lines
chapter: Lines

> For the lines, double the letter. Type dd to delete, or cut, a line, and yy to copy it. With a number before, they cut or copy this number of lines.

- dd | Delete (cut) a line

- yy | Copy a line

> Then, the lowercase p key pastes what has been copied or deleted after the current line, and the capital P key, before the current line. Here again, a number before pastes it several times.

- p | Paste after the current line

- P | Paste before the current line

## Parts of a line

layout: options
kicker: Editing text

> Remember the keys that move the cursor. After the lowercase d key, 0 deletes from the beginning of the line to the cursor, and the dollar sign, from the cursor to the end of the line.

- d0 | Delete (cut) from the beginning of the line to the cursor

- d$ | Delete (cut) from the cursor to the end of the line

> After the lowercase y key, they copy the same parts of the line.

- y0 | Copy from the beginning of the line to the cursor

- y$ | Copy from the cursor to the end of the line

## From the current line

layout: options
kicker: Editing text

> The capital letters L and G also work. Type dL to delete the text from the current line to the last line of the screen, and dG, to the last line of the text.

- dL | Delete (cut) to the last line of the screen

- dG | Delete (cut) to the last line of the text

> And with the lowercase y key, you copy this text.

- yL | Copy to the last line of the screen

- yG | Copy to the last line of the text

## Undo

layout: options
kicker: Editing text
chapter: Undo

> The lowercase u key undoes the last action, and the capital U key undoes the actions on the current line.

- u | Undo the last action

- U | Undo the actions on the current line

> And to cancel a cancellation, press Control R.

- Ctrl+r | Cancel a cancellation

## Up next

layout: end
subtitle: Part 3: ex commands

> You can now move the cursor, and insert, delete, replace, copy and paste text with VI. In the next and last part of this chapter, we will see the ex commands, to search, replace, and manage files.

> Thank you for watching!
