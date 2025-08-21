from project import load_flashcards, quiz_user, review_incorrect
import pytest

def test_load_flashcards_1():
    QuestionsAndAnswers = [
        ["What is the capital of France?", "Paris"],
        ["What is the chemical symbol for gold?", "Au"],
        ["Who painted the Mona Lisa?", "Leonardo da Vinci"],
        ["What is the largest planet in our solar system?", "Jupiter"],
        ]
    assert load_flashcards("Flashcards.csv") == QuestionsAndAnswers

def test_load_flashcards_2():
    with pytest.raises(SystemExit):
        load_flashcards("Flashcards.py")

def test_load_flashcards_3():
    with pytest.raises(SystemExit):
        load_flashcards("Study.csv")

def test_quiz_user_1():
    flashcards = [
        ["What is the capital of France?", "Paris"],
        ["What is the chemical symbol for gold?", "Au"],
        ["Who painted the Mona Lisa?", "Leonardo da Vinci"],
        ["What is the largest planet in our solar system?", "Jupiter"],
        ]
    correctAnswers = [
        ["What is the capital of France?", "Paris"],
        ["What is the chemical symbol for gold?", "Au"],
        ["Who painted the Mona Lisa?", "Leonardo da Vinci"],
        ["What is the largest planet in our solar system?", "Jupiter"],
        ]
    incorrectAnswers = []
    assert quiz_user(flashcards) == (correctAnswers, incorrectAnswers)

def test_quiz_user_2():
    flashcards = [
        ["What is the capital of France?", "Paris"],
        ["What is the chemical symbol for gold?", "Au"],
        ["Who painted the Mona Lisa?", "Leonardo da Vinci"],
        ["What is the largest planet in our solar system?", "Jupiter"],
        ]
    correctAnswers = [
        ["What is the capital of France?", "Paris"],
        ["What is the chemical symbol for gold?", "Au"],
        ["Who painted the Mona Lisa?", "Leonardo da Vinci"],
        ]
    incorrectAnswers = [["What is the largest planet in our solar system?", "Jupiter"]]
    assert quiz_user(flashcards) == (correctAnswers, incorrectAnswers)

def test_review_incorrect_1():
    incorrect = [["What is the largest planet in our solar system?", "Jupiter"]]
    review_incorrect(incorrect)

def test_review_incorrect_2():
    incorrect = [["What is the largest planet in our solar system?", "Jupiter"]]
    review_incorrect(incorrect)
