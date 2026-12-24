#
def youtube_id(url):
    url = url.strip()

    if "watch?v=" in url:
        video_id = url.split("watch?v=")[1]

    elif "youtu.be/" in url:
        video_id = url.split("youtu.be/")[1]

    elif "/shorts/" in url:
        video_id = url.split("/shorts/")[1]

    else:
        return None

    video_id = video_id[:11]

    if len(video_id) == 11:
        return video_id
    else:
        return None

#
def validate_quiz(questions):
    good_questions = []
    problems = []

    for i, question in enumerate(questions, start=1):
        if len(question["options"]) != 4:
            problems.append(f"Question {i} does not have exactly 4 options.")
            continue

        if question["correct_index"] not in [0, 1, 2, 3]:
            problems.append(f"Question {i} has an invalid correct answer index.")
            continue

        options = [option.lower().strip() for option in question["options"]]

        if len(set(options)) < 4:
            problems.append(f"Q{i}: has duplicate options")
            continue
        good_questions.append(question)
    return good_questions, problems

#
def grade_quiz(questions,answers):
    score = 0
    results=[]
    for question, answer in zip(questions, answers):
        correct = question["options"][question["correct_index"]]
        is_correct = answer == correct
        if is_correct:
            score +=1
        results.append({
            "chosen":answer,
            "correct":correct,
            "is_correct":is_correct
        })
        return score,results

#
def friendly_error(error):
    text = str(error).lower()
    if any(word in text for word in ["429", "quota", "resource_exhausted"]):
        return "Too many requests. Wait a minute and try again."
    if any(word in text for word in ["private", "unlisted", "permission", "not found", "400"]):
        return "Couldn't read this video. Make sure it's a public YouTube video."
    return f"Something went wrong: {error}"

#
def summarize_log(log):
    total_calls = len(log)
    total_tokens = 0
    total_seconds = 0
    
    for entry in log:
        total_tokens += entry["input_tokens"] + entry["output_tokens"]
        total_seconds += entry["seconds"]

    total_seconds = round(total_seconds, 1)

    return total_calls, total_tokens, total_seconds