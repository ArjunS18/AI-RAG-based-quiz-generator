def evaluate_answers(questions, user_answers):
    score = 0
    results = []

    for q in questions:
        correct = q["correct"]
        selected = user_answers.get(q["id"])

        if selected == correct:
            score += 1
            results.append({"id": q["id"], "correct": True})
        else:
            results.append({
                "id": q["id"],
                "correct": False,
                "correct_answer": correct
            })

    return score, results
