---
name: book-to-activities
description: Turns a coursebook page into a clear English lesson, with two plans to choose from. Send a photo of the page. Or add your book once, and then just say “I’m teaching Power Up 2, Unit 3, pages 32 to 33”. You get one simple page. Plan A follows the book. Plan B uses the same page for one bigger task. Pick one, take steps out or put them back, and open any step to see what children do, what to say, what to check, and what to do when it’s too hard or too easy. The skill suggests, and the teacher decides. For teachers of children and teenagers. Use it when the user calls it by name.
disable-model-invocation: true
---

# Book to Activities

One sentence or one photo from the teacher. One page back, with two plans to choose from.

**We suggest. The teacher decides,** because the teacher knows each child: how they learn, their personality, their basic goal. Never say that a step must go or must stay.

## What the teacher sees
1. **The book, plan A and plan B,** side by side. What happens, what children can do at the end, and which children it is good for.
2. **The plan.** The book page with numbers on it, and a list of steps. Every step has “Take out” or “Put in”. The minutes change.
3. **One step.** What children do, what you say, what to check, and another way to do it.

There is a way back on every screen. Nothing moves by itself. The page is always in English. Talk to the teacher in the teacher’s language.

## What you do

Run the commands from this skill’s folder. Make the lesson folder in the teacher’s own working folder.

**Python: the teacher never has to install it.** Find one yourself, quietly, and use it wherever you see `python3` here:
- **In WorkBuddy**, use the one that comes with it: `~/.workbuddy/binaries/python/versions/*/bin/python3` on a Mac, `%USERPROFILE%\.workbuddy\binaries\python\versions\*\python.exe` on Windows.
- **Anywhere else**, try `python3`, `python` and `py`.
- **None at all?** Go on without it: see “No Python” below.

**1. Find the pages.**
`python3 kit/book.py "<the teacher’s sentence>" <new lesson folder>`
- **READY**: open every picture it saved. Is the page number right? Can you read every word? Not told how many children, or how old? Plan for 6, and for the age `book.py` gives you. Only a photo? Guess the age from the page, and say so. Go on, and don’t wait.
- **ASK**: ask the teacher that one thing, and wait.
- **A photo from the teacher?** Skip `book.py`. Save it in the lesson folder as `page-1.jpg` or `page-1.png`, the right way up. Can’t read a word? Ask for a new photo. Can’t see pictures with this model? Ask the teacher to choose one that can.
- **A whole book as a PDF?** Put it on the shelf once: `bookshelf.md`.
- **They only want to look first?** Give them https://ricobingo.github.io/teaching-skill-library/sample.html, or build `example/kancil`. We wrote that page ourselves.

Never write from memory what is on a page. The Teacher’s Book is there? Read it, and use its questions and answers. If the two books don’t agree, the pupil’s page is right.

**2. Plan.** Read `guide.md`. Then write four lines in `1-plan.md`, in the lesson folder:
- **AIM**: what every child can do at the end. The same in A and B.
- **Plan A, Follow the book**: the book’s order. Keep what is good. Change the steps where children only sit and listen.
- **Plan B**: the same text and the same aim, with one bigger task that uses everything. Ask: what does the page leave open? Kancil has his fruit, but how does he get home?
- **Which children** each plan is good for. The teacher told you about a child? Use it now.

**3. Find the activities.** `python3 kit/ideas.py` shows the ten jobs, such as `python3 kit/ideas.py "use it freely"`. Look at ten ideas or more, and open the best three. Take one rule, and give it this page’s story and words. Then try to make it simpler.

**4. Write `lesson.json`** in the lesson folder. `guide.md` shows how. Copy the shape of `example/kancil/lesson.json`, never its activities.

**5. Build.** `python3 kit/build.py <lesson folder> --shots`
Fix `lesson.json` until it says PROBLEMS: 0. Then open every picture. Is each box on the right part of the page? Is anything cut off?

**6. Check, with fresh eyes.** Another helper is best. Alone? Take the list one line at a time.
- Every fact, question and answer is the same as in the book.
- Read only the title and the first sentence of each step. Is it clear who does what?
- Say every new activity in one sentence, with one rule. You can’t? Take a rule out.
- Play it with two people, line by line. Does it work? Does it end? Can a child win without speaking? Then change it.
- Take out any one step. Does the next step still work?
- Every “Check” question is about a rule you have just said.
- “If it’s hard” helps with the same task. It never makes the task smaller.
- With 12 children, nobody waits for a turn. With 1, the teacher really plays.
- Would children ask to play it again?

Fix, build again, and look again.

**7. Give the teacher the page,** and two sentences: what A is, and what B is. Then one line: what you guessed, or couldn’t find. Nothing more.

## No Python
Do steps 1 to 4, 6 and 7 as usual, with these changes:
1. **Photo:** it needs no `book.py`.
2. **Ideas:** search `kit/ideas.json` for one of the ten jobs: warm up, guess before reading, show meaning, say it well, practise with help, read for main idea, read for details, use it freely, remember it, check everyone. Then read three ideas.
3. **Page:** copy `kit/blank.html` into the lesson folder, and call it `Lesson.html`. Write `lesson.js` next to it, not `lesson.json`. It’s the same lesson, but it starts with `window.LESSON = ` and ends with `;`. One missing comma or quote mark breaks the page, so read the file once more.
4. **Check:** nothing counts for you now. Go through “What the build tool checks” in `guide.md`, line by line. Look at the photo again, and check the numbers of every box.
5. **Tell the teacher**, in one more line: keep `Lesson.html`, `lesson.js` and the photo together in one folder.

## When the teacher answers
| The teacher says | You do |
|---|---|
| something about a child: “Lin is shy”, “two can’t sit still” | change what you suggest and the “Good for” lines. Say what you changed |
| “I don’t like this activity” | bring two new ones of a different kind, on the page |
| “Eight children today” | change the groups |
| “Next pages” | a new lesson, the same class |
| “We did it” | ask what happened, fix that step, and change the note |

Change only what they asked for. Never make the page longer.

## Be honest
- “No class has tried this lesson yet” stays until one has.
- The CELTA and Delta lines are Cambridge’s own words. The lines “from teacher training” are in our own words. Cambridge hasn’t checked the lesson.
- The books are for the teacher’s own use. Never put a book, or a page with a book picture, on a public website.
- Never put a child’s, teacher’s or school’s name in a search.
