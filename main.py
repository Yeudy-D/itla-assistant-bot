import re
import random
from preguntas_itla import PREGUNTAS_ITLA


def get_response(user_input):
    split_message = re.split(r'\s|[,:;.?!-_]\s*', user_input.lower())
    response = check_all_messages(split_message)
    return response


def message_probability(user_message, recognized_words, single_response=False, required_word=None):
    if required_word is None:
        required_word = []

    message_certainty = 0
    has_required_words = True

    for word in user_message:
        if word in recognized_words:
            message_certainty += 1

    percentage = float(message_certainty) / float(len(recognized_words))

    for word in required_word:
        if word not in user_message:
            has_required_words = False
            break

    if has_required_words or single_response:
        return int(percentage * 100)
    return 0


def check_all_messages(message):
    highest_prob = {}

    def response(bot_response, list_of_words, single_response=False, required_words=None):
        nonlocal highest_prob
        highest_prob[bot_response] = message_probability(
            message, list_of_words, single_response, required_words
        )

    for item in PREGUNTAS_ITLA:
        response(
            item["response"],
            item["words"],
            single_response=item["single_response"],
            required_words=item["required_words"],
        )

    best_match = max(highest_prob, key=highest_prob.get)
    return unknown() if highest_prob[best_match] < 1 else best_match


def unknown():
    responses = [
        "¿Puedes decirlo de nuevo?",
        "No estoy seguro de lo que preguntas sobre el ITLA, ¿puedes reformularlo?",
        "No tengo esa información exacta, puedes consultar en itla.edu.do.",
    ]
    return responses[random.randrange(len(responses))]


if __name__ == "__main__":
    print("Chatbot del ITLA iniciado. Escribe 'salir' para terminar.")
    while True:
        user_text = input("You: ")
        if user_text.strip().lower() in ("salir", "exit", "adios"):
            print("Bot: ¡Hasta luego!")
            break
        print("Bot: " + get_response(user_text))
