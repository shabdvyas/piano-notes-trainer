#!/usr/bin/env python3
"""Piano Notes Trainer - learn note names and frequencies with quick quizzes.

Maps every note (C0-B8) to its frequency, shows the piano keyboard layout,
and runs a quiz (demo mode with a fixed seed, or interactive with --play).
"""
import argparse
import random

NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def note_frequency(note, octave):
    """Equal-tempered frequency: A4 = 440 Hz."""
    midi = (octave + 1) * 12 + NOTE_NAMES.index(note)
    return 440.0 * (2 ** ((midi - 69) / 12))


def note_name(midi):
    return f"{NOTE_NAMES[midi % 12]}{(midi // 12) - 1}"


def keyboard(octave=4):
    """ASCII picture of one piano octave."""
    white = ["C", "D", "E", "F", "G", "A", "B"]
    black = {"C": "C#", "D": "D#", "F": "F#", "G": "G#", "A": "A#"}
    top = "  ".join(f"{black[w]:>3}" if w in black else "   " for w in white)
    bottom = " | ".join(f"{w}{octave}" for w in white)
    return "Black keys: " + top + chr(10) + "White keys: " + bottom


def quiz(questions, seed, interactive):
    rng = random.Random(seed)
    score = 0
    print(f"Piano quiz: {questions} question(s) (seed {seed})")
    for q in range(1, questions + 1):
        midi = rng.randint(60, 71)  # C4..B4
        freq = note_frequency(NOTE_NAMES[midi % 12], (midi // 12) - 1)
        correct = note_name(midi)
        if interactive:
            answer = input(f"Q{q}: Which note is {freq:.2f} Hz? ").strip().upper()
        else:
            # Demo mode: answer correctly on odd questions, miss on even ones.
            answer = correct if q % 2 == 1 else "C4"
            print(f"Q{q}: Which note is {freq:.2f} Hz?  (demo answer: {answer})")
        if answer == correct:
            score += 1
            print(f"  Correct! {correct} = {freq:.2f} Hz")
        else:
            print(f"  Not quite - that was {correct} ({freq:.2f} Hz)")
    print(f"Score: {score}/{questions}")
    return score


def main():
    p = argparse.ArgumentParser(description="Piano Notes Trainer - learn notes and frequencies.")
    p.add_argument("--note", help="Show the frequency of a note, e.g. A4")
    p.add_argument("--keyboard", action="store_true", help="Show a one-octave keyboard layout")
    p.add_argument("--quiz", type=int, default=0, metavar="N", help="Run a quiz with N questions")
    p.add_argument("--seed", type=int, default=42, help="Random seed for the quiz (default: 42)")
    p.add_argument("--play", action="store_true", help="Interactive quiz (asks for your answers)")
    args = p.parse_args()

    if args.note:
        name = args.note.strip().upper()
        note, octave = name[:-1], int(name[-1])
        if note not in NOTE_NAMES or not (0 <= octave <= 8):
            raise SystemExit("Use a note like A4, C#5, F3 (octaves 0-8).")
        print(f"{name}: {note_frequency(note, octave):.2f} Hz")
        return
    if args.keyboard:
        print("One octave of the piano (octave 4):")
        print(keyboard(4))
        return
    if args.quiz:
        quiz(args.quiz, args.seed, args.play)
        return
    print("Middle C (C4): 261.63 Hz | A4: 440.00 Hz")
    print("Try: --note A4 | --keyboard | --quiz 5")


if __name__ == "__main__":
    main()
