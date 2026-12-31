# The bookshelf

The shelf is why one sentence is enough. It’s a folder called `Lesson bookshelf`, **outside this skill**: in the home folder, in the working folder, or next to the skill. The home folder is best, because an update never touches it. It holds the teacher’s own books and a list, `shelf.json`. The books never go into the skill, a zip or a website.

See what is there: `python3 <skill>/kit/book.py --shelf`

## Add a book: once
1. Copy the PDF into the shelf. Don’t download books from the internet. Use only what the teacher gives you.
2. Look at the contents page and at a few other pages. Write the book in `shelf.json`:

```
"PU2": {
 "title": "Power Up 2",
 "names": ["PU2", "Power Up 2"],
 "file": "pu2-pb.pdf",
 "add": 0,
 "age": "aged 7 to 8",
 "units": [[1, "A day on the farm", 6], [2, "My week", 18]],
 "teachers": {"file": "pu2-tb.pdf"},
 "reviews": [42, 43]
}
```

- `names`: every way a teacher may say it.
- `add`: the page in the PDF minus the number printed on the page. Printed page 20 is page 21 of the PDF? Write 1.
- `units`: number, name, first page. Copy them from the contents page.
- `teachers`: only for a Power Up Teacher’s Book, where each pupil’s page has its own teacher’s page beside it. Another kind? Leave it out, and look in that book yourself.
- `reviews`: pages between units. Leave it out if there are none.

3. Check it: `python3 <skill>/kit/book.py --sheet PU2`. Every picture must show the first page of a unit, with the right number. If one is wrong, mend the list before you use the book.
4. Tell the teacher in one line: “Power Up 2 is on the shelf. From now on, just tell me the unit and the pages.”

## Add the teacher’s own activities
The teacher has favourite games? Put them on the shelf in `ideas.json`, in the same shape as `kit/ideas.json`. `ideas.py` finds them, and they stay private.
