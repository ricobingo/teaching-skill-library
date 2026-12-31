# Teaching Skill Library

**Free tools that help your AI do one teaching job well. You stay in charge.**

[Open a sample lesson](https://ricobingo.github.io/teaching-skill-library/) · [Add it to your AI](#add-it-to-your-ai)

![The sample lesson: choose a plan, take a step out, open a step, and use another idea](docs/pictures/how-it-works.gif)

## The first skill: Book to Activities

You have the book. You have a class tomorrow. The page says, “Read and answer.” What will the children really *do*?

Send your AI a photo of the page, and say who it’s for:

> I’m teaching this page tomorrow. Six children, aged 9.

You get one simple page, with **two lesson plans side by side**.

- **Plan A follows the book.** The same order, with more for children to do.
- **Plan B goes further.** The same page and the same aim, with one bigger task.
- **You decide.** Take a step out, put it back, or use another idea.
- **You always know what to say.** Every step has your words, a quick check, help when it’s hard, and more to do when it’s easy.

**Look before you add anything.** [Open the sample lesson](https://ricobingo.github.io/teaching-skill-library/) and click around. You don’t need an account.

[See everything it does →](skills/book-to-activities)

---

## In the library

A skill is a small folder that teaches your AI helper how to do a job well. You add it once. Then you just ask.

| Skill | What it does for you | |
|---|---|---|
| **Book to Activities** | Turns a coursebook page into a clear lesson, with two plans to choose from | [Read more](skills/book-to-activities) |

More skills will come. Each one gets its own folder here.

---

## Add it to your AI

You need two things on your computer: **[Claude Code](https://claude.com/claude-code)**, an AI helper that can work with your files (it usually needs a paid Claude plan), and **Python 3**, which is free. Not sure about Python? Ask Claude Code, “Do I have Python 3?”

**The easy way.** Copy this to Claude Code:

```
Please add the skill “book-to-activities” from https://github.com/ricobingo/teaching-skill-library
Read its files first, and tell me what it does. Then show me the sample lesson.
```

**Or type these two lines,** one at a time:

```
/plugin marketplace add ricobingo/teaching-skill-library
/plugin install book-to-activities@teaching-skill-library
```

**Or do it by hand.** Press the green **Code** button, then **Download ZIP**. Copy the folder `skills/book-to-activities` into `.claude/skills` in your home folder.

Now start a new chat. Type `/book-to-activities`, choose it from the list, and send your first page:

```
/book-to-activities I’m teaching this page tomorrow. Six children, aged 9.
```

**Do you only use AI in a web browser?** We haven’t tested that yet. You can still open the sample lesson and use its ideas. Other AI helpers may work too, but we’ve only tested Claude Code.

---

## What we promise

- **The teacher decides.** A skill can suggest, but it never chooses for you.
- **We tell you what we don’t know.** No class has tried these lessons yet, and every lesson says so.
- **We never see your books.** They stay in a folder on your computer. Your AI does read the pages you send, so please follow your school’s rules.

## Tell us how it went

Did you use a lesson with a real class? What worked, and what didn’t? Please [write to us here](https://github.com/ricobingo/teaching-skill-library/issues). Please leave out children’s names and photos of book pages.

## Use and share

**Yes, please:** use it for free, change it, and share it with other teachers. You can use the lessons in your own classes.

**Please don’t sell it,** or sell something that is mostly made from it.

The full rules are in the [licence](LICENSE) (MIT with the Commons Clause). The Nunito font has its [own open licence](skills/book-to-activities/kit/font/OFL.txt).
