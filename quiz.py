"""Interactive coffee personality quiz (Russian-language CLI)."""

import csv
from pathlib import Path


DRINKS = ["Эспрессо", "Капучино", "Латте", "Раф", "Айс-латте"]

# Вложенная структура данных: словарь словарей
# Для каждого напитка храним описание и черты характера
DRINK_INFO = {
    "Эспрессо": {
        "описание": "Крепкий, концентрированный кофе для тех, кто сразу идёт к цели.",
        "черты": ["решительность", "энергичность", "собранность"]
    },
    "Капучино": {
        "описание": "Классический баланс кофе и молока. Дружелюбный и комфортный вариант.",
        "черты": ["общительность", "дружелюбие", "баланс"]
    },
    "Латте": {
        "описание": "Мягкий молочный напиток для тех, кто любит уют и спокойствие.",
        "черты": ["спокойствие", "мягкость", "мечтательность"]
    },
    "Раф": {
        "описание": "Сладкий десертный кофе для любителей заботы и праздника.",
        "черты": ["заботливость", "креативность", "праздничность"]
    },
    "Айс-латте": {
        "описание": "Холодный освежающий кофе для активных и лёгких на подъём людей.",
        "черты": ["активность", "лёгкость", "спонтанность"]
    }
}

# Вопросы теста: список словарей (вложенные структуры данных)
# Каждый вопрос содержит текст и варианты ответов со своей системой баллов
QUESTIONS = [
    {
        "text": "1. Как ты обычно проводишь утро?",
        "answers": [
            {
                "text": "Сразу вскакиваю, мне нужен мощный заряд энергии.",
                "scores": {"Эспрессо": 2, "Айс-латте": 1}
            },
            {
                "text": "Просыпаюсь не спеша, но бодрость всё равно важна.",
                "scores": {"Капучино": 2, "Эспрессо": 1}
            },
            {
                "text": "Хочу спокойно попить что-то мягкое и молочное.",
                "scores": {"Латте": 2, "Капучино": 1}
            },
            {
                "text": "Главное — что-то необычное, иногда даже холодное и особенное.",
                "scores": {"Раф": 2, "Айс-латте": 2}
            }
        ]
    },
    {
        "text": "2. Какой вкус тебе ближе всего?",
        "answers": [
            {
                "text": "Горький, насыщенный, без лишнего.",
                "scores": {"Эспрессо": 3}
            },
            {
                "text": "Баланс кофе и молока, чтобы было комфортно.",
                "scores": {"Капучино": 2, "Латте": 1}
            },
            {
                "text": "Очень мягкий вкус, больше молока, чем кофе.",
                "scores": {"Латте": 2, "Раф": 1}
            },
            {
                "text": "Сладкий десертный напиток или что-то прохладное.",
                "scores": {"Раф": 2, "Айс-латте": 2}
            }
        ]
    },
    {
        "text": "3. Как ты ведёшь себя в компании друзей?",
        "answers": [
            {
                "text": "Коротко высказываюсь по делу и наблюдаю.",
                "scores": {"Эспрессо": 2}
            },
            {
                "text": "Дружелюбно общаюсь и поддерживаю разговор.",
                "scores": {"Капучино": 2, "Латте": 1}
            },
            {
                "text": "Придумываю что-то особенное и создаю атмосферу.",
                "scores": {"Раф": 2}
            },
            {
                "text": "Люблю активность, движения, прогулки и спонтанные планы.",
                "scores": {"Айс-латте": 2}
            }
        ]
    },
    {
        "text": "4. Что ты выберешь в жаркий день?",
        "answers": [
            {
                "text": "Всё равно горячий крепкий кофе.",
                "scores": {"Эспрессо": 2, "Капучино": 1}
            },
            {
                "text": "Горячий, но мягкий кофейный напиток.",
                "scores": {"Латте": 2}
            },
            {
                "text": "Холодный кофе с молоком, чтобы освежиться.",
                "scores": {"Айс-латте": 3}
            },
            {
                "text": "Лучше сладкий напиток, как маленький десерт.",
                "scores": {"Раф": 3}
            }
        ]
    },
    {
        "text": "5. Как проходит твой идеальный выходной?",
        "answers": [
            {
                "text": "Сделать все дела, даже в выходной я в тонусе.",
                "scores": {"Эспрессо": 2}
            },
            {
                "text": "Спокойное кафе и общение с несколькими друзьями.",
                "scores": {"Капучино": 2, "Латте": 1}
            },
            {
                "text": "Долго читать или смотреть сериал с чем-то вкусным.",
                "scores": {"Латте": 2, "Раф": 2}
            },
            {
                "text": "Гулять по городу с холодным напитком в руке.",
                "scores": {"Айс-латте": 2}
            }
        ]
    }
]


def print_greeting():
    """Показываем правила теста."""
    print("Привет! Это тест 'Какой ты напиток из кофейни Слой?'.")
    print("Мы зададим тебе несколько вопросов и подберём напиток из меню.")
    print("В тесте участвуют напитки:", ", ".join(DRINKS))
    print()


def get_user_name():
    """Запрашиваем имя или используем имя «Гость»."""
    return input("Как тебя зовут? ").strip().title() or "Гость"


def ask_yes_no(question_text):
    """Проверяем ответы на русском и английском языках."""
    valid_yes = {"да", "д", "yes", "y"}
    valid_no = {"нет", "н", "no", "n"}

    while True:
        answer = input(question_text + " (да/нет): ").strip().lower()
        if answer in valid_yes:
            return True
        if answer in valid_no:
            return False
        print("Пожалуйста, введи 'да' или 'нет'.")


def init_scores():
    """Создаём независимый словарь баллов для нового прохождения."""
    return {drink: 0 for drink in DRINKS}


def read_choice(option_count):
    """Читаем номер ответа от 1 до option_count."""
    while True:
        try:
            choice = int(input("Твой вариант (введи номер): ").strip())
        except ValueError:
            choice = 0

        if 1 <= choice <= option_count:
            return choice
        print("Такого варианта нет. Попробуй ещё раз.")


def score_answers(choices):
    """Начисляем баллы для списка выбранных номеров ответов (начиная с 1)."""
    if len(choices) != len(QUESTIONS):
        raise ValueError("Нужно ответить на каждый вопрос.")

    scores = init_scores()
    for question, choice in zip(QUESTIONS, choices):
        answers = question["answers"]
        if not isinstance(choice, int) or not 1 <= choice <= len(answers):
            raise ValueError("Неверный номер ответа.")
        for drink, points in answers[choice - 1]["scores"].items():
            scores[drink] += points
    return scores


def ask_questions():
    """Показываем вопросы и передаём выбранные ответы в систему баллов."""
    choices = []
    for number, question in enumerate(QUESTIONS, start=1):
        print(f"\nВопрос {number} из {len(QUESTIONS)}")
        print(question["text"])
        for option, answer in enumerate(question["answers"], start=1):
            print(f"{option} - {answer['text']}")
        choices.append(read_choice(len(question["answers"])))

    return score_answers(choices)


def choose_drink(scores):
    """Выбираем лидера; при ничьей — первый напиток по алфавиту."""
    max_score = max(scores[drink] for drink in DRINKS)
    best_drinks = sorted(drink for drink in DRINKS if scores[drink] == max_score)
    return best_drinks[0], max_score, best_drinks


def show_result(user_name, final_drink, scores):
    """Показываем описание напитка, черты характера и набранные баллы."""
    print("\n" + "-" * 40)
    print(f"Результат для {user_name}:")
    print("Ты — напиток:", final_drink)

    info = DRINK_INFO[final_drink]
    print("Описание:", info["описание"])
    traits = ", ".join(sorted(set(info["черты"])))
    print("Твои черты характера как у этого напитка:", traits)

    print("\nТаблица набранных баллов:")
    for drink in DRINKS:
        print(f"  {drink:<12} {scores[drink]}")
    print("-" * 40)


def save_result_to_file(filename, user_name, final_drink, scores):
    """Добавляем результат в UTF-8-файл с разделителем ';'."""
    path = Path(filename)
    write_header = not path.exists() or path.stat().st_size == 0

    with path.open("a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        if write_header:
            writer.writerow(["Имя", "Напиток", *DRINKS])
        writer.writerow([user_name, final_drink, *(scores[drink] for drink in DRINKS)])


def main():
    """Запускаем тест с возможностью сохранить результат и сыграть снова."""
    print_greeting()
    user_name = get_user_name()

    while True:
        scores = ask_questions()
        final_drink, _, _ = choose_drink(scores)
        show_result(user_name, final_drink, scores)

        if ask_yes_no("Сохранить результат в файл results.txt?"):
            save_result_to_file("results.txt", user_name, final_drink, scores)
            print("Результат сохранён в файле results.txt")

        if not ask_yes_no("Хочешь пройти тест ещё раз?"):
            break

    print("\nСпасибо за игру! Может, ты как раз зайдёшь в 'Слой' за своим напитком :)")


if __name__ == "__main__":
    main()
