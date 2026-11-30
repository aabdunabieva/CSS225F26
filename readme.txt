AIZAT'S ADVENTURE GAME

Author: Ainazik Abdunabieva
Course: CSS 225 – Programming I
Final Project

PROJECT OVERVIEW

Aizat's Adventure is a text-based adventure game written in Python. The game follows a young woman named Aizat as she discovers her family's secret and searches for a missing family heirloom. The story takes place in Kyrgyzstan and consists of five chapters. Players make decisions, collect items, follow clues, and choose the final outcome of the story.

WHERE THE CODE IS HOSTED

The source code and technical documentation will be hosted on GitHub.

Repository URL: https://github.com/aabdunabieva/CSS225F26

EXTERNAL SERVICES

The game does not require any external services, APIs, or databases. It runs locally and does not require an internet connection.

LANGUAGES AND TECHNOLOGIES

The game was developed using:

Python 3

PyCharm IDE

Object-oriented programming

Modular programming

Functions

Conditional statements

While loops

Boolean variables

User input and output

No additional Python libraries are required.

SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS

Operating system: macOS, Windows, or Linux

Python 3

PyCharm or another Python-compatible IDE

Terminal or command-line interface

Keyboard for entering player choices

The game was developed and tested on macOS using PyCharm and Python 3.14.8.

CODING AND NAMING CONVENTIONS

Python files use lowercase names, such as main.py, player.py, and chapter1.py.

The Player class uses PascalCase naming. Some functions use camelCase naming, such as searchMap(), examineReceipt(), and searchKey(). Other functions and variables use snake_case naming, such as show_inventory(), has_map, and current_chapter.

The program uses four spaces for indentation. Comments identify the author, project, and purpose of each module.

HOW TO RUN, BUILD, AND DEPLOY THE PROGRAM

To run the game in PyCharm:

Download the project files from GitHub.

Extract the files if necessary.

Open the project folder in PyCharm.

Make sure a Python interpreter is configured.

Open main.py.

Click the Run button.

The game can also be started from the terminal using the following command:

python3 main.py

No additional installation, compilation, or build process is required.

If an import error occurs, make sure all seven Python files are located in the same folder and have the correct filenames.

OVERVIEW OF THE ARCHITECTURE

The game consists of seven Python files.

main.py

The main file imports all five chapters and the Player class. It creates a Player object and controls transitions between chapters using a while loop and conditional statements.

player.py

This file contains the Player class, which stores the character's information, inventory, and current chapter.

The class contains the following attributes:

name

has_map

has_receipt

has_key

has_ornament

current_chapter

The show_inventory() method displays the items collected during the adventure.
chapter1.py – The Missing Letter

Aizat arrives in her village, reads her grandfather's letter, talks to her grandmother, and searches for a map.

Functions:

readLetter()

talkToGrandmother()

searchMap(player)

chapter1(player)

chapter2.py – The Antique Shop

Aizat visits an antique shop in Bishkek, receives a receipt, and discovers an address in Issyk-Kul.

Functions:

talkToShopOwner(player)

examineReceipt()

chooseDestination()

chapter2(player)

chapter3.py – The Issyk-Kul Clue

Aizat meets a historian, examines a photograph, and discovers the location of an old mountain house.
Functions:

talkToHistorian()

examinePhoto()

chooseDestination()

chapter3(player)

chapter4.py – The Mountain House

Aizat searches for a key, reads a notebook, and opens a locked box containing a silver ornament.

Functions:

searchKey(player)

readNotebook()

openBox(player)

chapter4(player)

chapter5.py – The Final Decision

Aizat returns home, reveals the collector's plan, and decides whether to keep the silver ornament or donate it to a museum.

Functions:

showOrnament()

revealPlan()

finalDecision()

chapter5(player)

Each chapter receives the same Player object and returns the number of the next chapter. Returning zero ends the game.

The program does not use global variables to store player progress. Instead, the Player object is passed as an argument between functions and modules.

HOW TO START THE PROGRAM

Run main.py to start the game. Read the story and enter the requested answers in the console.

An example of a successful path through the game is:

Chapter 1: cupboard
Chapter 2: back, follow
Chapter 3: yes, investigate
Chapter 4: drawer, yes
Chapter 5: keep or donate

Players can return to previous chapters when the option is available. Incorrect answers allow players to try again.

The game has two possible endings based on the player's final decision.

DEVELOPMENT AND TESTING

The final version of the game developed from Milestone 3. The original storyline, characters, and five-chapter structure were preserved.

A Player class and an inventory system were added to track collected items and player progress. Input handling was also improved to remove unnecessary spaces and accept uppercase or lowercase answers.

The game was tested in PyCharm. Testing confirmed successful chapter transitions, returning to previous chapters, and both possible endings. Both endings completed successfully without runtime errors.

The project demonstrates object-oriented programming, modular programming, functions, loops, conditional statements, and user interaction.