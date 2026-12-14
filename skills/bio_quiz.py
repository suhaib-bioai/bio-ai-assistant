class DeckManager:
    def __init__(self):
        self.cards = [
            {"question": "Powerhouse of the cell?", "answer": "motochondria", "score": 0},
            {"question": "Site of photosynthesis in plants?", "answer": "chloroplast", "score": 0},
            {"question": "Enzyme that unwinds DNA during replication?", "answer": "helicase", "score": 0},
        ]

    def get_next_cards(self):
        sorted_cards = sorted(self.cards, key=lambda cards: cards["score"])
        return sorted_cards[0]


if __name__ == "__main__":
    deck = DeckManager()
    cards = deck.get_next_cards()
    print("Next question:", cards["question"])