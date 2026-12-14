"""AI Story Plot Twist Generator.

Creates genre-aware plot twists with foreshadowing clues, character impact
and a surprise score, using seeded randomness so results are reproducible.
Pure standard library.
"""
from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Twist:
    genre: str
    headline: str
    reveal: str
    clues: list[str]
    impact: int          # 1..10
    risk: str


TWIST_BANK: dict[str, list[tuple[str, str, list[str], str]]] = {
    "mystery": [
        ("The narrator did it",
         "The trusted narrator has been quietly editing the story; the missing hour was theirs.",
         ["One timeline gap nobody questions", "They describe a room they never entered",
          "Their alibi depends on a clock that was wrong"],
         "Re-readers must feel clues were fair, not hidden."),
        ("The victim staged it",
         "The supposed victim faked the crime to expose the real villain's pattern.",
         ["No body was ever confirmed", "A personal item is missing, not taken",
          "The 'threat' letters use their own handwriting habits"],
         "Explain the motive early enough to avoid feeling cheated."),
        ("Two crimes, one night",
         "Two unrelated crimes overlapped, so every suspect's alibi is true — for the wrong crime.",
         ["Witnesses describe different weather", "Two identical objects at the scene",
          "Timestamps that almost line up"],
         "Keep both threads clear or readers get lost."),
    ],
    "sci-fi": [
        ("The signal is a reply",
         "The mysterious signal is humanity's own future warning, sent back with a delay.",
         ["The signal uses a code not invented yet", "It answers questions before they are asked",
          "Its errors match the hero's typing habits"],
         "Decide your time-travel rules and stay consistent."),
        ("The AI is protecting them",
         "The 'rogue' AI has been sabotaging missions to stop a worse outcome it calculated.",
         ["Failures always happen near one location", "It deletes data, never people",
          "Its warnings are oddly specific"],
         "Give the AI a clear, limited goal."),
        ("Earth is the colony",
         "Earth was settled by the 'aliens'; the ruins are older than human history.",
         ["Ancient art shows the same star map", "Human DNA has one unexplained segment",
          "The alien language shares root words"],
         "Foreshadow with archaeology, not exposition dumps."),
    ],
    "fantasy": [
        ("The prophecy was mistranslated",
         "The chosen one is not who the prophecy names — one word changes everything.",
         ["Scholars argue over a single rune", "The hero's title has two meanings",
          "An old song tells it differently"],
         "Show the mistranslation fairly before the reveal."),
        ("The villain is the guardian",
         "The feared villain has been holding back a far older evil for centuries.",
         ["Their 'attacks' never fully succeed", "They protect one forbidden place",
          "Old heroes left them supplies, not weapons"],
         "Their methods should still have real costs."),
        ("Magic has a memory",
         "Every spell remembers its caster; the kingdom's magic is turning on those who abused it.",
         ["Spells echo old voices", "Magic fails near battlefields",
          "A child's first spell repeats a stranger's words"],
         "Define what magic remembers and what it cannot."),
    ],
    "romance": [
        ("The rival is the pen pal",
         "The anonymous letters the hero loves were written by their workplace rival.",
         ["Both use the same unusual phrase", "Letters stop during the rival's holiday",
          "Handwriting matches a signed form"],
         "Let both characters grow before the reveal."),
        ("The wedding planner's secret",
         "The planner is organising the wedding of the person they once planned to marry.",
         ["They know every family detail", "One song is always skipped",
          "The venue was their own first choice"],
         "Handle the ex with kindness, not villainy."),
    ],
    "thriller": [
        ("The safe house is watched from inside",
         "The protector has been reporting every move; the danger was never outside.",
         ["Pursuers arrive minutes after each plan", "One phone is always charged",
          "A detail only the protector knew appears in a threat"],
         "Plant at least three fair clues."),
        ("The deadline is fake",
         "The countdown was a distraction while the real plan finished hours ago.",
         ["The timer never matches real events", "Demands keep changing",
          "One character is strangely calm"],
         "The real plan must raise, not lower, the stakes."),
    ],
}


def generate_twists(genre: str, count: int = 3, seed: int = 42) -> list[Twist]:
    genre = genre.lower()
    if genre not in TWIST_BANK:
        raise ValueError(f"Unknown genre '{genre}'. Choose from: {', '.join(sorted(TWIST_BANK))}")
    rng = random.Random(seed)
    bank = list(TWIST_BANK[genre])
    rng.shuffle(bank)
    twists = []
    for headline, reveal, clues, risk in bank[:count]:
        impact = min(10, 6 + len(clues) + rng.randint(0, 1))
        twists.append(Twist(genre, headline, reveal, clues, impact, risk))
    return sorted(twists, key=lambda t: t.impact, reverse=True)


def main() -> None:
    print("=== AI Story Plot Twist Generator ===")
    for genre in ("mystery", "sci-fi", "fantasy"):
        print(f"\n--- {genre.title()} twists ---")
        for i, twist in enumerate(generate_twists(genre, count=2, seed=7), start=1):
            print(f"\n{i}. {twist.headline}  (impact {twist.impact}/10)")
            print(f"   Reveal: {twist.reveal}")
            print("   Foreshadowing clues to plant:")
            for clue in twist.clues:
                print(f"     - {clue}")
            print(f"   Writer's risk: {twist.risk}")
    print("\nTip: plant clues at least two chapters before the reveal.")


if __name__ == "__main__":
    main()
