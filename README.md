# Applications of Data and AI for Development

This repository contains the source for a PreTeXt book, *Applications of Data and AI for Development*.
It goes with the Moodle course (MMI809) and is modelled on *An Introduction to Working with Data* (IWD) and *Principles of Responsible AI*.

## Status

Ten chapters drafted (2026-11-27): each has a Kenya case, podcast sections, a Practise placeholder for a STACK question (none written yet), a Try It and exercises. Chapter 9 has no podcast. See notes/moodle-coverage-table.md for what in the Moodle course is and is not covered.

## Chapters

1. How Does AI Impact Development?
2. Proxy Variables and Feedback Loops
3. Innovation, Hype, and Harm
4. Two Ways to Build AI
5. The Forces Shaping AI
6. Better Data, Not More Data (Moodle: Ethics, Ownership, and Licensing in Development Data and AI)
7. The People Behind the AI (Moodle: Data, AI, and Digital Equity in Development)
8. Community-Centred AI (Moodle: Human Centred AI)
9. Stress-Testing an Idea (Moodle: Evaluation and Peer Review; Applying Data in Development)
10. Adaptation and Realism

Chapters 3 to 8 follow the IDEMS Podcast series on Karen Hao's *Empire of AI* (episodes 263 to 274, plus 281) in order. Titles for chapters 3 to 5 are working titles. The plan is in `notes/`.

## Chapter structure

Each chapter follows the same structure:

1. **A case study** - ideally Kenya-based. It introduces the idea through a story that needs no technical background.
2. **A STACK question** - to make the reader think about the problem.
3. **Try It** - a data-first explanation. Start with the data, let the reader notice something, and only then name the idea.
4. **Exercises** - with the option to add further STACK questions.

## Adding a chapter

1. Copy `pretext/source/ch_template.ptx` to `pretext/source/chN_your_title.ptx`.
2. Replace every `CHANGE-ME` in the `xml:id`s with a short unique name, and fill in the title.
3. Add `<xi:include href="./chN_your_title.ptx" />` to `pretext/source/main.ptx`.

## Building

See [pretext/README.md](pretext/README.md).
