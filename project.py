import csv
import sys

def main():
    flashcards = load_flashcards(input("File: "))
    correct, incorrect = quiz_user(flashcards)
    if incorrect:
        review_incorrect(incorrect)
    else:
        print("Great Job! You got them all correct!  ┻━┻ ︵ ლ ( ⌒ - ⌒ ლ )")
        print()


def load_flashcards(file):
    if ".csv" not in file:
        print("Not a CSV file")
        sys.exit(1)

    QuestionsAndAnswers = []

    try:
        with open(f"{file}", 'r') as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                question = row[0].strip().replace('"', '')
                answer = row[1].strip().replace('"', '')
                QuestionAndAnswer = [question, answer]
                QuestionsAndAnswers.append(QuestionAndAnswer)
    except FileNotFoundError:
        print("File not found")
        sys.exit(1)

    return QuestionsAndAnswers


def quiz_user(flashcards):
    print()
    print("Flashcard Time! ᕙ( ͡° ͜ʖ ͡°)ᕗ")
    print()
    correctAnswers = []
    incorrectAnswers = []
    for QuestionAndAnswer in flashcards:
        print(f"Question: {QuestionAndAnswer[0]}")
        userAnswer = input("Answer: ")
        print()
        if userAnswer != QuestionAndAnswer[1]:
            incorrectAnswers.append(QuestionAndAnswer)
        else:
            correctAnswers.append(QuestionAndAnswer)
    return correctAnswers, incorrectAnswers


def review_incorrect(incorrect):
    print()
    print("Review Incorrect Answers:")
    print()
    for QuestionAndAnswer in incorrect:
        print(f"Question: {QuestionAndAnswer[0]}")
        userAnswer = input("Answer: ")
        print()
        if userAnswer != QuestionAndAnswer[1]:
            print(f"Correct Answer: {QuestionAndAnswer[1]}")
            print()
        else:
            continue
    print("Good Job!")
    print()


if __name__ == "__main__":
    main()
