---
title: User management: secure the accounts
course: Rocky Linux Academy · Admin Guide · Chapter 6
voice: af_heart
speed: 1.0
pronounce: passwd = pass W-D, /etc/shadow = et-see shadow, chage = change-age, UID = U-I-D, --stdin = standard-in, -a = eh, -I = capital I, -E = capital E
---

# User management: secure the accounts

Video version of `decks/admin_guide/06-users.md`, part 5: passwd and chage.

## User management

layout: cover
subtitle: Part 5: secure the accounts
chapter: Welcome

> Hello, and welcome back to the Rocky Linux Academy.

> In this fifth part about user management, we will secure the accounts with two commands: passwd, and chage.

## The passwd command

layout: terminal
kicker: Securing
chapter: The passwd command

> The passwd command is used to manage a password.

```bash
passwd [-d] [-l] [-S] [-u] [login]
```

> Users can change their own password. The old one is requested, and the new one has to comply with the security restrictions.

```bash

[alain]$ passwd
```

- fa-user | A user | Their own password

> The administrator can change the passwords of all users. Here, root changes the password of alain.

```bash
$ sudo passwd alain
```

- fa-crown | The administrator | All the passwords

## The options for the administrator

layout: options
kicker: passwd

> Several options are reserved for the administrator. The -d option removes the password.

- -d | Remove the password

> The -l option locks the account, and -u unlocks it.

- -l | Lock the account

- -u | Unlock the account

> The -e option makes the password expire immediately. The user will have to choose a new one at the next login.

- -e | Expire the password

> And the capital -S option displays the status of the account.

- -S | Display the status of the account

## How long does a password live?

layout: options
kicker: passwd
subtitle: For the administrator, in days

> Four other options set the life of the password. They are given in days. The -n option sets the minimum lifetime, and -x, the maximum lifetime.

- -n days | Minimum lifetime

- -x days | Maximum lifetime

> The -w option sets the warning time before the expiration.

- -w days | Warning time before the expiration

> And the -i option, the delay between the expiration of the password and the deactivation of the account.

- -i days | Delay before the deactivation

## Two examples

layout: terminal
kicker: passwd

> Here are two examples. The first command locks the account of albert. It adds an exclamation mark at the beginning of the password, in the /etc/shadow file.

```bash
$ sudo passwd -l albert
```

- -l | Locked | `!` before the password

> With the second one, patrick has to keep a password for at least 60 days, and to change it after 90 days. The warning starts 80 days before the expiration, and the account is deactivated 10 days after it.

```bash
$ sudo passwd -n 60 -x 90 -w 80 -i 10 patrick
```

- 60 | Minimum

- 90 | Maximum

- 80, 10 | Warning, deactivation

## A password in a script

layout: terminal
kicker: passwd

> When a shell script creates the accounts, it can be useful to set a default password. The --stdin option reads it from the standard input.

```bash
$ echo "azerty,1" | sudo passwd --stdin philippe
```

- --stdin | Standard input | No question asked

> Be careful: the password is entered in clear text here. The passwd command takes care of encrypting it.

- fa-triangle-exclamation | Clear text | In your script!

## The chage command

layout: terminal
kicker: Securing
chapter: The chage command

> The chage command changes the expiry information of a user's password.

```bash
chage [-d date] [-E date] [-I days] [-l] [-m days] [-M days] [-W days] [login]
```

> This example sets the same values as before: a minimum of 60 days, a maximum of 90 days, a warning 80 days before, and a deactivation after 10 days.

```bash

$ sudo chage -m 60 -M 90 -W 80 -I 10 alain
```

## The life of the password

layout: options
kicker: chage

> The lowercase -m option sets the minimum lifetime of the password, and the capital -M, the maximum lifetime.

- -m days | Minimum lifetime

- -M days | Maximum lifetime

> The capital -W option sets the warning time, before the expiration.

- -W days | Warning time before the expiration

> And the capital i option, the delay before the deactivation, after the expiration.

- -I days | Delay before the deactivation

## The dates and the policy

layout: options
kicker: chage
subtitle: A date: `YYYY-MM-DD`, or a number of days since January 1, 1970

> The lowercase -d option sets the date of the last password change.

- -d date | Last password change

> The -E option sets the expiration date of the account. For both, you can use a date, or a number of days since January 1, 1970.

- -E date | Expiration date of the account

> And the lowercase -l option displays the details of the policy.

- -l | Display the details of the policy

## Display the policy

layout: terminal
kicker: chage

> Here is the policy of alain, after our example. We find the minimum, the maximum, and the warning.

```bash
$ sudo chage -l alain
Last password change                                    : Dec 29, 2026
Password expires                                        : Mar 29, 2027
Password inactive                                       : Apr 08, 2027
Account expires                                         : never
Minimum number of days between password change          : 60
Maximum number of days between password change          : 90
Number of days of warning before password expires       : 80
```

## Two useful examples

layout: terminal
kicker: chage

> With only a login, chage starts an interactive mode: it asks for each value.

```bash
$ sudo chage philippe
```

- fa-comments | Interactive | A question for each value

> And with -d 0, the user is forced to change the password at the next login.

```bash
$ sudo chage -d 0 philippe
```

- -d 0 | At next login | A new password is required

## The timeline of an account

layout: screenshot
subtitle: The options of `passwd` and `chage`
kicker: Securing
chapter: The timeline

> This diagram sums it all up. The account lives from its creation to its expiry date. The password can be changed after its minimum lifetime, and has to be changed before its maximum lifetime.

![Lifetime of an account and of its password, with the options of passwd and chage](../../decks/admin_guide/images/chage-timeline.png)

> The warning period comes just before the expiration of the password. And after it, the delay before the deactivation begins.

## Up next

layout: end
subtitle: Part 6: advanced management and identity

> You now know how to secure the user accounts. In the next and last part, we will see the default settings of the accounts, and how to change identity.

> Thank you for watching!
