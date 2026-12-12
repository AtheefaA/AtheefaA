"""Writes jokes.svg with a fresh random set of jokes, typed one after another."""
import random
from pathlib import Path
from xml.sax.saxutils import escape

JOKES = [
    ("Why do programmers prefer dark mode?", "Because light attracts bugs."),
    ("Why did the database admin leave the party?", "Too many table joins."),
    ("Why did the data analyst break up with the chart?", "There was no real connection."),
    ("How many programmers does it take to change a bulb?", "None. That's a hardware problem."),
    ("Why do Java developers wear glasses?", "Because they don't C#."),
    ("What is a data scientist's favourite kind of tree?", "A random forest."),
    ("Why was the JavaScript developer sad?", "He didn't know how to null his feelings."),
    ("Why did the model go to therapy?", "It had too many unresolved features."),
    ("What did the SQL query say to the two tables?", "Mind if I join you?"),
    ("Why did the developer go broke?", "She used up all her cache."),
    ("What's a computer's favourite snack?", "Microchips."),
    ("Why don't programmers like nature?", "It has too many bugs."),
    ("Why was the function so calm?", "It had no arguments."),
    ("What did the router say to the doctor?", "It hurts when IP."),
    ("Why did the pie chart get invited everywhere?", "It always brought slices."),
    ("Why did the outlier sit alone?", "It was three deviations from the group."),
    ("How does a tree get online?", "It logs in."),
    ("Why did Git feel so secure?", "It was fully committed."),
    ("Why did the CSS box need space?", "It wanted more margin."),
    ("What do you call 8 hobbits?", "A hobbyte."),
]

QUOTES = [
    "Small commits, steady progress.",
    "Every bug is a lesson wearing a disguise.",
    "Ship it, learn from it, improve it.",
    "Good data asks better questions.",
    "Curiosity is the best debugger.",
    "Build it simple, then build it well.",
    "Today's confusion is tomorrow's skill.",
    "Innovation starts with a small experiment.",
]

PER_JOKE = 8  # seconds each joke stays on screen


def typed(uid, text, y, color, start, stop, end, total):
    """One line revealed left to right between start and stop, hidden at end."""
    width = len(text) * 9.6
    times = [0, start / total, stop / total, end / total, 1]
    keys = ";".join(f"{t:.4f}" for t in times)
    timing = f'keyTimes="{keys}" dur="{total}s" repeatCount="indefinite"'
    return (
        f'<clipPath id="{uid}"><rect x="32" y="{y - 20}" height="28" width="0">'
        f'<animate attributeName="width" values="0;0;{width};{width};0" {timing}/>'
        f'</rect></clipPath>'
        f'<text x="32" y="{y}" fill="{color}" textLength="{width}" lengthAdjust="spacingAndGlyphs" '
        f'clip-path="url(#{uid})" opacity="0">{escape(text)}'
        f'<animate attributeName="opacity" values="0;1;1;0;0" calcMode="discrete" {timing}/></text>'
    )


def build(count=5):
    total = count * PER_JOKE
    lines = []
    for i, (question, answer) in enumerate(random.sample(JOKES, count)):
        t = i * PER_JOKE
        end = t + PER_JOKE - 0.1
        lines.append(typed(f"q{i}", "> " + question, 86, "#E6EDF3", t + 0.1, t + 2.8, end, total))
        lines.append(typed(f"a{i}", "  " + answer, 122, "#C084FC", t + 3.8, t + 5.8, end, total))
    dots = "".join(
        f'<circle cx="{28 + i * 20}" cy="24" r="6" fill="{c}"/>'
        for i, c in enumerate(["#FF5F56", "#FFBD2E", "#27C93F"])
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 160" width="860" height="160" '
        'font-family="Consolas,Menlo,monospace" font-size="16">'
        '<rect width="860" height="160" rx="14" fill="#0D1117" stroke="#30363D"/>'
        f'{dots}<text x="430" y="29" text-anchor="middle" fill="#8B949E" font-size="13">daily-dose-of-jokes</text>'
        '<path d="M0 46H860" stroke="#30363D"/>'
        + "".join(lines)
        + '<rect x="32" y="136" width="10" height="3" fill="#C084FC">'
        '<animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect></svg>'
    )


def quote():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 90" width="860" height="90" '
        'font-family="Georgia,serif">'
        '<rect width="860" height="90" rx="14" fill="#0D1117" stroke="#30363D"/>'
        '<text x="430" y="52" text-anchor="middle" font-size="21" font-style="italic" fill="#E6EDF3">'
        f'{escape(random.choice(QUOTES))}<animate attributeName="opacity" values="0.4;1;0.4" dur="4s" repeatCount="indefinite"/></text></svg>'
    )


root = Path(__file__).resolve().parent.parent
root.joinpath("jokes.svg").write_text(build(), encoding="utf-8")
root.joinpath("quote.svg").write_text(quote(), encoding="utf-8")
