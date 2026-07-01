import tkinter as tk
import random

score = 0

def check_answer():

    global word
    global current_index
    global score
    global selected_words

    answer = answer_entry.get()

    if answer == word[1]:
        result_label.config(
            text="정답!"
        )

        score += 1
    else:
        result_label.config(
            text=f"오답! 정답은 {word[1]}입니다."
        )

        wrong_words.append(word)

    score_label.config(
            text=f"점수: {score}"
        )
    
    current_index += 1

    if current_index < len(selected_words):
        problem_label.config(
            text=f"{current_index+1}/{len(selected_words)}"
        )

    if current_index >= len(selected_words):
        word_label.config(text="시험 종료!")

        check_button.config(state="disabled")

        answer_entry.delete(0, tk.END)

        if answer == word[1]:
            result_label.config(text="정답! 시험 종료!")
        else:
            result_label.config( text=f"오답! 정답은 {word[1]}입니다.\n시험 종료!")

        restart_button.config(state="normal")

        wrong_words_text.delete(
            1.0,
            tk.END
        )

        for word in wrong_words:
            wrong_words_text.insert(
                tk.END,
                f"{word[0]} - {word[1]}\n"
            )
    else:
        word = selected_words[current_index]

        word_label.config(text=word[0]) 

        answer_entry.delete(0, tk.END)

def restart_game():
    
    global score
    global current_index
    global selected_words
    global word

    score = 0

    current_index = 0
    
    selected_words = random.sample(words,number)
    
    word = selected_words[current_index]

    word_label.config(
        text=word[0]
    )

    problem_label.config(
        text=f"{current_index+1}/{len(selected_words)}"
    )

    result_label.config(
        text=""
    )

    score_label.config(
        text=f"점수: {score}"
    )
    answer_entry.delete(0,tk.END)

    check_button.config(state="normal")

    restart_button.config(state="disabled")

    wrong_words.clear()

    wrong_words_text.delete(
        1.0,
        tk.END
    )

file = open("words.txt","r",encoding="utf-8")

lines = file.readlines()

file.close()

words = []

for line in lines:
    word = line.strip().split(",")
    words.append(word)

wrong_words = []

current_index = 0

def start_game():

    global problem_label
    global word_label
    global answer_entry
    global check_button
    global result_label
    global score_label
    global restart_button
    global wrong_words_text
    global window
    global number
    global selected_words
    global word
    global current_index

    try:
        number = number_entry.get()
        number = int(number)
    except:
        nnumber_label.config(
            text = "문제 수를 올바르게 입력하세요."
        )
        return

    selected_words = random.sample(words,number)

    word = selected_words[current_index]
    
    current_index = 0

    wrong_words.clear()
    
    window =tk.Toplevel(start_window)

    start_window.withdraw()

    window.title("영단어 시험")

    window.geometry("400x300")
    
    problem_label = tk.Label(
        window,
        text=f"{current_index+1}/{len(selected_words)}"
    )

    problem_label.pack()

    word_label = tk.Label(
        window,
        text=word[0]
    )

    word_label.pack()

    answer_entry = tk.Entry(window)
    answer_entry.pack()

    check_button = tk.Button(
        window,
        text="정답 확인",
        command=check_answer
    )

    check_button.pack()

    result_label = tk.Label(
        window,
        text=""
    )

    result_label.pack()

    score_label = tk.Label(
        window,
        text="점수: 0"
    )

    score_label.pack()

    restart_button = tk.Button(
        window,
        text="다시 시작",
        command=restart_game,
        state="disabled"
    )

    restart_button.pack()

    wrong_words_text = tk.Text(
        window,
        width=30,
        height=10
    )

    wrong_words_text.pack()

start_window = tk.Tk()

start_window.title("시험 시작 화면")

start_window.geometry("400x300")

nnumber_label = tk.Label(
    start_window,
    text="문제 수를 입력하세요"
)

nnumber_label.pack()

number_entry = tk.Entry(
    start_window
)

number_entry.pack()

start_button = tk.Button(
    start_window,
    text="시험 시작",
    command = start_game
)

start_button.pack()

start_window.mainloop()