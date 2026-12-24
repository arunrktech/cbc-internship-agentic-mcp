"""Day 1: the agent loop. An agent works toward a goal in steps: THINK (what next?) -> ACT (use a tool) -> OBSERVE (read the result),
again and again, until it can FINISH with an answer. Run from your repo folder: python day-01/agent_loop.py"""
import json


MY_SET = 1  # your set number (your classroom fills it in): it picks your practice shop


def load_shop():
    """Your practice shop: MY_SET picks one of the 20 shops in data/catalog.json."""
    sets = json.load(open("data/catalog.json", encoding="utf-8"))["sets"]
    return sets[MY_SET - 1] if 1 <= MY_SET <= len(sets) else sets[0]


SHOP = load_shop()


def check_stock(item):
    """The only tool today: find an item by name and return its stock."""
    for it in SHOP["items"]:
        if item.lower() in it["name"].lower():
            return {"name": it["name"], "stock": it["stock"], "price": it["price"]}
    return {"error": f"'{item}' is not sold at {SHOP['biz']}"}


def think(goal, notes):
    """The 'brain'. Today it is a few clear rules; on Day 3 a model takes its place."""
    item = goal.replace("Is ", "").replace(" in stock?", "")
    if not notes:
        return ("act", "check_stock", item)
    seen = notes[-1]
    if "error" in seen:
        return ("finish", f"Sorry, {seen['error']}.")
    if seen["stock"] > 0:
        return ("finish", f"Yes, {seen['stock']} {seen['name']} in stock at Rs {seen['price']} each.")
    return ("finish", f"Sorry, {seen['name']} is out of stock right now.")


def run_agent(goal, max_steps=4):
    notes, steps = [], 0
    print(f"\nGoal: {goal}")
    while steps < max_steps:
        steps += 1
        plan = think(goal, notes)
        if plan[0] == "finish":
            print(f"  step {steps} THINK: I have what I need -> FINISH")
            print(f"  ANSWER: {plan[1]}")
            return plan[1], steps
        _, tool, arg = plan
        print(f"  step {steps} THINK: I need the stock of {arg} -> ACT {tool}('{arg}')")
        seen = check_stock(arg)
        notes.append(seen)
        print(f"  step {steps} OBSERVE: {seen}")
    return "Stopped: too many steps.", steps


print(f"Shop: {SHOP['biz']}, {SHOP['city']} (set {SHOP['set']})")
in_stock = next(it for it in SHOP["items"] if it["stock"] > 0)
out_stock = next(it for it in SHOP["items"] if it["stock"] == 0)
total = 0
answers = []
for g in [f"Is {in_stock['name']} in stock?", f"Is {out_stock['name']} in stock?", "Is Pizza in stock?"]:
    a, n = run_agent(g)
    total += n
    answers.append(a)
print(f"\nSummary: {SHOP['biz']} (set {SHOP['set']}): {in_stock['name']}: {answers[0]} {out_stock['name']}: {answers[1]} Pizza: {answers[2]} 3 goals in {total} steps.")
