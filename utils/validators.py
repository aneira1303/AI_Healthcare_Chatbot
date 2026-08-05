def is_valid_question(question):
    if question is None:
        return False
    return len(question.strip()) > 0