# 4. ელემენტის უსაფრთხო წაკითხვა

scores = {
    "Math": 90,
    "Physics": 85,
    "English": 88
}

history_score = scores.get("History")

if history_score is None:
    print("History-ს ქულა არ არის მითითებული")
else:
    print(history_score)