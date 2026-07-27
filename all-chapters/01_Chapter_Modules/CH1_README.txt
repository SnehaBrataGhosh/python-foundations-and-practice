Chapter 1 – Modules and First Programs

Overview
This folder contains my first Python programs while learning how to run scripts and use external modules. It includes simple output programs, a small “joke generator” using a third-party library, a text-to-speech test, and a directory listing script using the standard library.


Concepts Covered
- Running Python scripts from the terminal/IDE
- print() and multi-line strings (triple quotes)
- Importing modules (standard library vs third-party)
- Basic input() usage
- Using os.path and os.listdir for filesystem listing
- Very basic loop over a list of items

Code Highlights
- Hello-world style script to confirm the environment is working
- Printing a long multi-line text (song lyrics) using triple quotes
- Using the pyjokes module to fetch and print a random joke
- Using pyttsx3 to speak a short sentence (text-to-speech)
- Asking for a directory path and printing its contents using the os module

Learning Outcome
I learned how imports work, how to install and use third-party packages, and how Python can interact with the local machine (text-to-speech and reading folders). I also got comfortable with simple input/output and looping through results.

Notes
- Some scripts require external packages (pyjokes, pyttsx3). They will fail unless those packages are installed.
- The joke script has a line that looks like a comment but is written after a print() statement, which will cause a syntax error. It should be moved into a real comment line (starting with #) or removed.
