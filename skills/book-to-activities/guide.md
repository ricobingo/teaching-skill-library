# How to write a lesson

## Simple first
A teacher has one minute to read a step. Children have ten seconds to understand it.

Too much:
> Write a 2050 menu with insects, no beef, and health notes. Partner B picks a secret eater, visits two stalls and refuses once. The seller answers with facts, and guesses who it is.

Better:
> It’s 2050. Sell your lunch! The customer says one problem. You answer it with a fact from page 31. A good answer? The customer buys it.

The second one has more English in it, because children talk and don’t ask, “What do we do?”

**Line too long? The activity has too many rules.** Take a rule out. Never squeeze two jobs into one line.

## A good activity
Think of “What’s the time, Mr Wolf?”. Three o’clock, three steps. Everybody knows what to do, and everybody wants another turn.

- **One rule.** You can say it in one sentence.
- **Children need the English to play.** No English, no step, no point, no answer.
- **Somebody answers.** A partner guesses, disagrees, or finds a problem. So children listen, and think again.
- **It ends.** They cross the river, find the word, choose the best idea.
- **It comes from this page.** Its people, its problem, its words.
- **It’s as hard as the book, or harder.** Simple rules, rich English. A game that only needs one word is too easy.
- **It works by itself.** The teacher can take any step out, so never write “keep this for later”.

No lying games, no strange poses.

## The four words for each step
| | Use it when | What you write |
|---|---|---|
| **KEEP** | the book’s step is good | the teacher’s questions: the main idea, the details, the new words. A `swap` is fine here, too: “If you have no audio” |
| **CHANGE** | the English is good, but few children speak, move or think | the same exercise, and more to do. One or two other ways |
| **ADD** | the page leaves something open | a new task, an example to show first, and one or two other ways |
| **SKIP** | it could go today | leave it in the list with `"in": false` and a home: “Homework: …” |

Leave out as little as you can, never more than three parts. “Not enough time” is not a reason. The plan’s `why` says which child still needs that part.

**Honest minutes.** Drawing takes five. Twelve children acting takes ten. Two pages are often two lessons in the Teacher’s Book, so 75 or 90 minutes is fine. Don’t squeeze.

## lesson.json
Look at `example/kancil/lesson.json` while you read this. The build tool checks everything: at most 15 words in a sentence, and no brackets, dashes or semicolons in the instructions.

| Field | What it is |
|---|---|
| `title`, `book` | “The Friendly Farm”; “Power Up 2, Unit 3, pages 32 to 33” |
| `who` | children, or students (from about age 11). Then write “every student” everywhere |
| `size` | 1, 6 or 12, the nearest to the teacher’s class. The page opens on it |
| `aim` | “In both plans, every child can …”, up to 26 words |
| `note` | “No class has tried this lesson yet. …” and where the answers come from |
| `pages` | `book.py` gives you this line. For a photo, write it yourself: `[{"file": "page-1.jpg", "name": "The page"}]`. The file name must be exactly right |
| `boxes` | every exercise on the page: `"act": [[1, 7.4, 82.5, 33, 88]]`. That is picture 1 (not the page number), left, top, right, bottom, in per cent. Look at the picture, and measure. One box for one exercise. Is it in two places? Add a second rectangle to the same box |
| `scene` | a background from `kit/pictures`: river, room, street, pier, circus, curtain. Or leave it out |
| `quotes` | only if a line from the Teacher’s Book is a reason: `{"Teacher’s Book": ["Power Up 2 Teacher’s Book, page 33", "“…”"]}` |
| `plans` | `A` and `B` |

**A plan** has `name`, `line` (what happens), `can` (after “At the end, children can”), `good` (after “Good for”), `pic` (one or two people: `["red2", "Hello!"]`, up to 8 words), `why` (two or three reasons), and `steps`: 4 to 6 in the lesson (7 for two pages), up to 3 more left out. 60 minutes or more. Most words: `title` 7, `line` 24, `can` 18, `good` 16.

**A step**
| Field | What it is | Most words |
|---|---|---|
| `name`, `min`, `tag` | tag is KEEP, CHANGE or ADD | 6 |
| `parts` | the boxes on the page it uses. ADD has none. A warm-up from the Teacher’s Book has none, too | |
| `one` | the whole step. Who does what, with whom, and how does it end? | 22 |
| `aim`, `good` | what English it’s for; “a shy child who needs an easy start.” | 20, 16 |
| `book` | what the book asks for here | 26 |
| `do` | 2 to 4 lines for the children | 20 a line |
| `groups` | how it works with `1`, `6` and `12` | 24 |
| `say` | your real words, 3 to 7 lines (KEEP: up to 12): `["Say", "…"]`, or with the answer: `["Ask", "…", "…"]`. Before they start, a `Check` question about the rule you have just said: “Can I say ‘boat’ three times?” “No.” | 32, answer 22 |
| `talk` | what it sounds like: `["red1", "…"]`, 1 to 4 lines. Good English, the kind you want to hear | 24 |
| `check` | “Every child …”. You can see it or hear it | 20 |
| `hard`, `easy` | help with the same task; one step more | 24, 22 |
| `why` | a reason about these children, and a code from `kit/reasons.json`. The code must really mean that | 34 |
| `example` | only for ADD, a finished one: `[["Problem", "…"], ["Plan", "…"]]` | |
| `need` | things to bring. Leave it out if there are none | 14 |
| `swap` | other ways: `when` (“If it’s too noisy”), `name`, and its own `one`, `do`, `say`, `talk`, `check`. It borrows `groups`, `hard` and `easy` from the step, so write new ones if they don’t fit | |
| `in`, `home` | `false` for a step you leave out, and where it goes | 20 |

The same step in both plans? Write `{"same": "A2"}`: the second step in the list of plan A. Count the ones you left out, too. To leave it out: `{"same": "A2", "in": false, "home": "Homework: …"}`. So the teacher can put it back, ready to teach. Only an ADD step needs no `home`.

**The people:** open `kit/pictures/all-people.jpg` and choose. Children are red and blue. Students are jumper, captain, lime and photo. The first speaker is on the left, everyone else on the right. New pictures go in a `pictures` folder in the lesson.

## What the build tool checks
You only need this list when there’s no Python.
- The most words: `book` 14, `note` 45, `when` 6. All the others are in the tables above.
- No sentence has more than 15 words. No brackets, dashes or semicolons in the instructions.
- Curly quotes, and no step numbers in a sentence.
- Every box is in both plans. A step can use it, or be left out with `"in": false`. Two steps in one lesson never share a box.
- Every CHANGE and ADD has a `Check` line with its answer, and one or two `swap`s. Every ADD has an `example`.
- `groups` says something different for 1, 6 and 12.
- Every picture name is in `kit/pictures`. Every `why` code is in `kit/reasons.json`.
- Every lesson is 60 minutes or more.
- None of these words: gist, elicit, monitor, scaffold, sentence frame, sentence starter, verb form, mingle, trio, learner, ICQ, CCQ.

## The words
- Write as a kind teacher speaks. Short sentences. Words the children know.
- One job in one line. Say the rule in the line just before you check it.
- Polite, always: “Please listen”, never “Be quiet”.
- No teacher-training words: “two groups of three”, never “trios”; “talk to three friends”, never “mingle”.
- Say what children do, never what they are: “finds it hard to sit still”, never “naughty”.
- Don’t write “step 3” in a sentence. The numbers change when the teacher takes a step out.
- Curly quotes. No emoji.

## Which children?
Three questions for every `good` line: how do they learn, what are they like, what is their basic goal?

| | A step is often good for |
|---|---|
| **How they learn** | reads slowly; needs to hear it twice; learns by moving; needs time to think |
| **Personality** | shy; lively; agrees too quickly; likes to lead |
| **Basic goal** | the basic words; reading aloud; more speaking; an exam |

The step must really ask for that. One child in one line, not the same child in every line. It’s an idea for the teacher, not a label for a child.
