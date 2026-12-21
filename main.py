"""AI Stocks or Bitcoin: One Line, One Year Out - make.fun entry.

Candidates drafted in this session:
1. AI stocks win: Bitcoin waits for belief; AI sends invoices to every office, hospital and army begging for a cheaper brain.
2. Bitcoin wins: AI stocks must earn their moon every quarter; Bitcoin just survives while governments print the ladder up.
3. AI stocks beat Bitcoin: scarcity is a vault, intelligence is a landlord collecting rent on every task on Earth.
4. Bitcoin outperforms: AI gets cheaper, faster and copied; nobody can copy a 21-millionth coin into existence.
5. AI stocks win the year: Bitcoin is digital gold in a vault; AI is digital labor clocking in on every payroll.
6. Bitcoin wins: AI stocks sell shovels at bubble prices; Bitcoin is the ground nobody can dig more of.
7. Bitcoin beats AI stocks: intelligence will be abundant and cheap; trust without a CEO will stay brutally scarce.
8. AI stocks win: Bitcoin is a vault waiting for believers; AI is a landlord collecting rent on every thought the economy outsources.

Chosen: the landlord line, sharpened with an explicit 12-month call,
because a cold reader remembers the rent image after one pass.
"""

import os

LINE = (
    "AI stocks win the next 12 months: Bitcoin is a vault waiting "
    "for believers; AI is a landlord collecting rent on every outsourced thought."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 180, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
