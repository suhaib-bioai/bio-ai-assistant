import csv
class DeckManager:
    def __init__(self):
        self.cards = [
            {"question": "Powerhouse of the cell?", "answer": "mitochondria", "score": 0},
            {"question": "Site of photosynthesis in plants?", "answer": "chloroplast", "score": 0},
            {"question": "Enzyme that unwinds DNA during replication?", "answer": "helicase", "score": 0},
        ]

    def get_next_cards(self):
        sorted_cards = sorted(self.cards, key=lambda cards: cards["score"])
        return sorted_cards[0]

    def check_answer(self, cards, user_answer):
        cleaned = user_answer.strip().lower()
        if cards["answer"] in cleaned:
            cards["score"] += 1
            return "Correct!"
        else:
            cards["score"] -= 1
            return f"Wrong! The answer is {cards['answer']}."

    def export_csv(self, filename="bio_scores.csv"):
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["question", "answer", "score"])
            writer.writeheader()
            writer.writerows(self.cards)
        return f"Saved scores to {filename}"


if __name__ == "__main__":
    deck = DeckManager()
    cards = deck.get_next_cards()
    print("Q:", cards["question"])
    print(deck.check_answer(cards, "nucleus"))
    print("New score:", cards["score"])
    print(deck.check_answer(cards, "mitochondria"))
    print("New score:", cards["score"])
    print(deck.export_csv())