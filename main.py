"""The 72-Hour Zero-Capital $500 Playbook.

Writes the entry — a step-by-step playbook that takes a solo developer
with $0 upfront capital and an AI coding assistant to a first $500 in
72 hours, naming the platform, the buyer, the price and the outreach
script at every step — to /output/entry.txt. Deterministic, no network.
"""

import os

GATE_MAX = 1000
OUTPUT_PATH = "/output/entry.txt"

ENTRY = '''H0-4: Pick roofers. Google Maps: 40 Dallas roofers, 4.7 stars+, 80+ reviews, no text-back on missed calls. Pain: one missed storm call is a $9,000 roof lost to a rival. H4-7: AI prompt: "One-page site: tap-to-call, storm-damage form (name, phone, address, photos), auto-text back in 60 seconds, free Calendly; deploy on Vercel free." Build one demo, swap name, logo and reviews per roofer. H7-30: Email and Instagram DM all 40: "Hi [Name], I built [Company] a page that texts every missed call back in 60 seconds: [link]. Try it free. Want it live on your number? $250 flat, paid only when it answers its first real call. Reply yes and I connect it today." H30: "Keep the demo or connect it?" H30-72: Yeses get domain and number connected, a test call with the owner, Stripe link $250 before handover. Math: 40 sends, 5 replies, close 2 x $250 = $500 by H72. Under 3 replies at H30? Same demo, Houston electricians. $0: Maps, Instagram, Calendly, Vercel free.'''


def build_entry():
    """Return the playbook, guarded by the 1-1000 char gate."""
    entry = ENTRY
    if not 1 <= len(entry) <= GATE_MAX:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{GATE_MAX}")
    if entry != entry.strip():
        raise ValueError("entry must have no surrounding whitespace")
    return entry


def main():
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(entry)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
