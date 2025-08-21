# Import CSV File to Make Flashcards for Studying
#### Video Demo: (https://www.youtube.com/watch?v=MOIv9CgeeVE)
#### Description:

This is a small Python program you can run in the terminal. It lets you load flashcards from a CSV file, quiz yourself, and go over the questions you got wrong. It requires no extra software making it easy to use.

---

### How It Works

When you start the program, it will ask for the name of a CSV file that has your flashcards. The file needs two columns: the first for the question, the second for the answer. The program checks that the file is there and in the right format, then loads everything into memory.

The quiz happens in two steps:

1. **Quiz** – The program asks each question in order, checks your answer, and records if you got it right or wrong.
2. **Review** – If you missed any, you’ll get another chance to answer them. If you’re still wrong, the program shows you the correct answer.

At the end, regardless if you got everything correct or not, you’ll see a congratulatory message.

---

### Files in This Project

1. **project.py** – This is the main Python file. It contains:
   - **main()** – Starts the program, loads flashcards, runs the quiz, and the review round
   - **load_flashcards(file)** – Reads the CSV file, checks for errors, and makes a list of questions and answers
   - **quiz_user(flashcards)** – Runs the main quiz and returns two lists: correct answers and wrong answers
   - **review_incorrect(incorrect)** – Goes over the missed questions again and shows the right answer if still wrong

2. **Example CSV File** –
```
question,answer
"What is the capital of France?","Paris"
"What is the chemical symbol for gold?","Au"
"Who painted the Mona Lisa?","Leonardo da Vinci"
"What is the largest planet in our solar system?","Jupiter"
```

---

### Design Choices

The program is split into three main parts so that each part does one job. This makes the code easier to understand and fix if needed. I used a list of lists to store flashcards so they stay in the same order and can have duplicate questions if needed.

The review step is separate so you can try missed questions again before seeing the answer. I also added file checks so the program won’t crash if the file is missing or not in the right format.

---

### Ideas for the Future

Potential improvements:
- Shuffle the order of questions each time
- Make answers not case-sensitive (so “Paris” and “paris” both count)
- Show a score at the end
- Let you load more than one CSV file at the same time

---

This project is a simple example of how Python can read files, take user input, and handle data to make a helpful study tool. It’s made to be easy to run while still giving you a quick and interactive way to learn.
