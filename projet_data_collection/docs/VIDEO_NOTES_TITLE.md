# Video notes — explaining the title part (Brand, Model, Year)

Simple English, to read or to say during the video.
The code explained here is the block `# get the title` in the notebook and in `app.py`.

---

## A. The points to say, in this order

**1.** This block takes one line of text and turns it into three columns: **Brand**, **Model**
and **Year**.

**2.** On the website, the title of an announce looks like this: `Hyundai Tuckson 2013`.
It is one single piece of text, not three fields.

**3.** `.split()` cuts this text on the spaces. I get a list of words:
`['Hyundai', 'Tuckson', '2013']`.

**4.** The year is always the **last** word, so I take `title[-1]`.

**5.** The brand is normally the **first** word, `title[0]`, and the model is everything
**in the middle**, `title[1:-1]`.

**6.** But some brands are written with **two words**. For the title
`Land Rover RANGE-ROVER-SPORT-HSE 2019`, the first word alone gives the brand `Land`,
which is wrong.

**7.** So I made a list called `two_words` with the brands written in two words, and I test if
the first two words of the title are inside this list.

**8.** I compare `' '.join(title[:2])`, **not** `title[0]`. `title[0]` is only one word, and my
list contains two words, so one word can never be equal to two words. This was my first
mistake: the test was never true, and the list did nothing.

**9.** When the brand takes two words, the model must start at **index 2**. If it starts at
index 1, the word `Rover` is counted two times: brand `Land Rover` and model
`Rover RANGE-ROVER-SPORT-HSE`.

**10.** `if title` on the year protects an empty title. If the list of words is empty,
`title[-1]` gives an error. My loop has a `try / except`, so the error is not shown and the
**whole announce is lost** — I also lose the price, the mileage and the fuel type. With this
small test, I keep the announce and only the year stays empty.

**11.** The rule behind it: `title[-1]` is an **index**, it can give an error.
`title[1:-1]` is a **slice**, it never gives an error, it just returns an empty result.
This is why I protect the first one and not the second one.

**12.** If the year is not a real year — for example a title without a year — I do not handle
it here. In the cleaning part, `pd.to_numeric(errors='coerce')` and my limits on the years
turn it into a missing value.

---

## B. The short version to say (about 75 seconds)

> « The title of an announce is one single line, like `Hyundai Tuckson 2013`. I cut it on the
> spaces with `split()`, so I get a list of words. The year is the last word and the brand is
> the first word, and the model is everything in the middle.
>
> The problem is that some brands are written with two words, like `Land Rover`. If I take only
> the first word, the brand becomes `Land` and the model becomes `Rover` plus the real model.
> So I made a list of the brands with two words, and I check if the first two words of the
> title are in this list. If yes, the brand takes two words and the model starts after them.
>
> One detail: I compare the first two words joined together, not the first word alone. In my
> first version I compared `title[0]`, which is only one word, with a list of two-word names,
> so the test was never true and my list did nothing.
>
> And the small `if title` on the year : if the title is empty, taking the last word gives an
> error, and because my loop has a `try / except`, the announce would disappear without any
> message. With this test, I keep the announce and only the year is empty. I prefer a value I
> can see in `isna()` than a line that disappears. »

---

## C. Questions the teacher can ask, and short answers

**Why not a regular expression?**
> A regex works too, but I prefer code I can read and explain. The list is explicit: if a new
> brand with two words appears, I add one line.

**What happens if a two-word brand is not in your list?**
> The brand takes the first word only. The correction is one line in the list. I also
> harmonise the brands later, in the cleaning part, with a `replace` and a dictionary.

**Why is `Mercedes-Benz` not in your list?**
> With a dash it is one single word, so `title[0]` already gives the complete brand. My list
> only contains brands written with a space between the two words.

**Why keep the announce instead of dropping it?**
> An announce that disappears leaves no trace. An empty year appears in `isna().sum()`, so I
> can see it and count it. A silent loss is worse than a visible missing value.

**Why is the year at the end here, and at the beginning on Gaaraas?**
> Because the two websites write the title in a different order. On Gaaraas it is
> `2008 Renault Scenic`, so the year is `title[0]` and the brand is `title[1]`. The idea is
> exactly the same, only the index changes.

**How did you find the problem?**
> I looked at my own table. In the Mileage column I had `139987 150`, and 139987 was in fact
> the reference of the announce. That is how I understood that my fields were shifted.
