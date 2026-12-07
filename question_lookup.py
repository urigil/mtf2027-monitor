import json

with open("output/orders.json", "r", encoding="utf-8") as f:
    orders = json.load(f)

questions = {}

for order in orders:
    for field in order.get("additionalFields", []):
        qid = field["questionId"]
        value = field.get("value", "")

        if qid not in questions:
            questions[qid] = set()

        questions[qid].add(str(value))

for qid, values in questions.items():
    print("\n" + qid)
    print("-" * 40)

    for value in list(values)[:10]:
        print(value)