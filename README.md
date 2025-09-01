# Hangman_game
This project is a classic Hangman game implemented in Python. The player has to guess a hidden word one letter at a time. With each incorrect guess, a part of the hangman figure is drawn. The game ends when the player either:  ✅ Successfully guesses the word  ❌ Runs out of allowed attempts
Hangman Game (Python)

A simple implementation of the classic Hangman game in Python. The player has to guess a hidden word letter by letter. With each wrong guess, a part of the hangman figure is displayed until the game is either won or lost.

📌 Features

Random word selection from a custom word list (rdwrd.py)

Visual hangman stages using ASCII art (manvisuals.py)

Tracks player lives (6 attempts by default)

Reveals correctly guessed letters in real-time

Beginner-friendly and easy to run

⚙️ Requirements

Make sure you have Python 3.x installed.

Your project should include the following files:

main.py → The main game code (your file)

rdwrd.py → Contains the word list (words_list)

manvisuals.py → Contains the hangman visuals (oji)

▶️ How to Run

Clone this repository or download the files.

Open a terminal/command prompt in the project folder.

Run the game with:

python main.py

🎮 How to Play

The program randomly selects a word.

You’ll see underscores (_) representing each letter of the hidden word.

Guess one letter at a time.

Each wrong guess reduces your lives and draws part of the hangman.

The game ends when you either:

✅ Guess all letters correctly (You Win!!)

❌ Lose all lives (You Lose!!)

🖼 Example Gameplay
_ _ _ _ _
Guess a letter! a
_ a _ _ _
Guess a letter! z
Wrong guess! Lives left: 5

📂 Project Structure
📁 Hangman-Game
 ┣ 📜 main.py         # Main game logic
 ┣ 📜 manvisuals.py   # Contains ASCII visuals for hangman stages
 ┣ 📜 rdwrd.py        # Contains word list
 ┗ 📜 README.md       # Project documentation

🚀 Future Improvements

Add difficulty levels (easy, medium, hard)

Use a larger word list or external dictionary API

Improve visuals and user interface
