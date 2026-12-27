import random

class ContentDeck:
    def __init__(self, content):
        self.content = content
        self.drawn = {}
        self.last = {}

    def draw(self, card_id):
        key = str(card_id)
        if key not in self.content:
            return None

        items = self.content[key]["items"]
        used = self.drawn.setdefault(card_id, set())

        if len(items) == len(used):
            used.clear()

        available = [i for i in range(len(items)) if i not in used]

        if len(available) > 1 and self.last.get(card_id) in available:
            available.remove(self.last[card_id])

        choice = random.choice(available)
        used.add(choice)
        self.last[card_id] = choice

        return items[choice]