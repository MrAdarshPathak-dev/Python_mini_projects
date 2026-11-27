# UTTAM - Simple Python Assistant

UTTAM is a small Python project I made while learning about classes and object-oriented programming. It can reply to greetings, tell the current time, and open a few websites in the default browser.

## What it can do

- Reply when you say `hi` or `hello`
- Show the current time
- Open YouTube, Spotify, or Google in your default browser
- Check a command using separate skills

## How it works

Each skill has three parts:

- `name` gives the skill a name.
- `can_handle(command)` checks whether the skill can handle a command.
- `execute(command)` runs the skill and returns a reply.

The `Assistant` stores the skills and sends each command to the first skill that can handle it.

## Requirements

- Python 3
- A web browser for opening websites

This project uses Python's built-in modules, so no extra packages are needed.

## Run the project

Open a terminal in the project folder and run:

```bash
python uttam.py
```

The script runs a few example commands when it starts. One of them opens Spotify in your default browser.

## Example commands

- `hello UTTAM`
- `what is the time?`
- `open YouTube`
- `open Spotify`
- `open browser`

The website commands are checked by looking for words in the command. For example, a command containing `spotify` opens Spotify.

## Project file

- `uttam.py` - contains the assistant, its skills, and the example commands.

## What I learned

While making this project, I practised:

- Creating classes and objects
- Using inheritance and abstract methods
- Registering skills with a class
- Checking text with conditions
- Using Python's `datetime` and `webbrowser` modules

## Possible improvements

- Let the user type commands instead of using the examples in the script
- Add more websites
- Improve how commands are matched
