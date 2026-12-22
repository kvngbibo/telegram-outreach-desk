# telegram-outreach-desk

A one-tap outreach desk for small-business owners, built as three [n8n](https://n8n.io) workflows.

Every morning it finds local businesses that have a website, reads each site, and writes one short, personal message that uses a real detail from that page. You get **one card at a time in Telegram**. You look at it, tap a button, and the next card arrives.

**Nothing is ever sent without your tap.**

## What you get

| Channel | What the card does | Who sends it |
|---|---|---|
| Email | **Send this email** sends it from your Gmail. Or open the Gmail draft and send it yourself. | You tap (or press Send in Gmail) |
| WhatsApp | The message is shown as tap-to-copy text. **Open WhatsApp** opens the chat. | You paste and send by hand, then tap **Mark as sent** |
| Instagram | The message is shown as tap-to-copy text. **Open Instagram** opens the profile. | You paste and send by hand, then tap **Mark as sent** |

Email is the only channel the desk can send on your tap. WhatsApp and Instagram are always sent by hand.

**Email follow-ups** (email leads only): on day 3, day 7 and day 14 after you sent the first email, you get a follow-up card with the follow-up already written. **Send follow-up now** sends it from your Gmail. WhatsApp and Instagram leads get no follow-up cards.

## What a card looks like

![A first email card with its buttons](images/card-first-email.png)

The follow-up card (day 3, 7 or 14) is shorter and has its own buttons:

![A follow-up card with its buttons](images/card-followup.png)

Both images are illustrations with fictional data.

## How it works

```
 every morning 8:30 (and every time you finish a card)
        |
        v
 +--------------------+     +----------------------+     +-------------------+
 | 1. Daily cards     | --> | Telegram card        | --> | 2. Card sync      |
 | find, read, write  |     | one card at a time   |     | handles your tap  |
 +--------------------+     +----------------------+     +-------------------+
        ^                                                          |
        |             asks for the next card  <--------------------+
        |
 +--------------------+
 | 3. Email follow-ups|  every morning 9:47: checks your outreach inbox,
 | day 3 / 7 / 14     |  then sends you follow-up cards
 +--------------------+
```

1. **Daily cards** looks for businesses in OpenStreetMap (and in your own hand-picked list), keeps the ones with a website, reads the site, and finds an email, phone or Instagram handle on it.
2. A Google Gemini model writes only one short piece: an opener that quotes a real detail from their site. Everything else is fixed text you control, one version per business type (salon, bakery, school, clinic and so on), including the closing question. Code checks the finished message (length, greeting, one link, the opener really matches their site). **If the site has no real detail, no card is made.** The business is logged and skipped.
3. You get the card in Telegram. At most **10 cards a day**, planned as 3 WhatsApp, 3 Instagram and 4 email.
4. **Card sync** handles every button: *Mark as sent*, *Skip*, *Do not contact*, *They replied*, *Send this email*, and asks for the next card.
5. **Email follow-ups** reads your outreach inbox (the last 30 days, up to 200 emails). Anyone who replied or bounced before that morning check, or who is on the Do-not-contact list, is left out of the follow-ups. This relies on your Gmail login working: if it expires, the run stops with an error in n8n instead of skipping the check. At most 5 follow-up cards a day.

Safety built in:

- Only taps from **your own Telegram account** are accepted.
- *Send this email* only works when the lead is still open, is an email lead, has text, and is not on the Do-not-contact list (checked again at the moment of sending). The card is claimed before Gmail is called, so a fast double tap sends one email, and a tap on an old card sends nothing.
- *Do not contact* blocks that person on **every channel**, and no contact gets two cards.
- Email cards include an opt-out line.
- Automatic replies ("out of office", "we received your message") do not count as a real reply.

## What it does not do

- It does not send WhatsApp or Instagram messages.
- It does not send any cold message by itself, ever.
- It does not scrape social media. It reads a business's public website.
- It does not retry a card by itself. If Telegram refuses to deliver a card, that day's run stops there and starts again the next morning.
- It does not promise replies. Message quality depends on how much real detail the site has.

## You need

- n8n with **Data tables**, the **Telegram Trigger** node and a public **https** address (self-hosted or cloud). Telegram can only call an https address.
- A Telegram bot (free, from @BotFather) and your own Telegram user id.
- A Gmail account for outreach (OAuth credential in n8n).
- A Google Gemini API key (Google AI Studio).
- Python 3.9+ (only for the one-time `configure.py` step).

## Quick start

Full steps with exact clicks: **[docs/SETUP.md](docs/SETUP.md)**.

1. Create the four data tables ([docs/TABLES.md](docs/TABLES.md), or import the CSVs in `sample-data/`).
2. Copy `config.example.json` to `config.json` and fill it in.
3. Run `python3 scripts/configure.py config.json`. It writes ready-to-import copies to `configured/`.
4. Import the three files from `configured/` into n8n and pick your credentials on the Telegram, Gmail and Gemini nodes.
5. Activate the three workflows.

## Built for Nigeria, easy to change

The default setup finds businesses in Lagos, Abuja and 13 other Nigerian cities, reads Nigerian phone numbers (234...) and writes in plain, polite English. To use it somewhere else, see [docs/CUSTOMISE.md](docs/CUSTOMISE.md). All message wording in the workflows is **example text**: rewrite it so it matches what you really offer.

## Use it responsibly

Cold outreach is regulated differently in each country (for example NDPR in Nigeria, GDPR in the EU, CAN-SPAM in the US). You are responsible for following the rules where you and your recipients are. Contact businesses about something relevant to them, use public business contact details only, honour every opt-out straight away, and keep your volume low. This tool is built to keep a human in the loop on purpose.

## Limits, honestly

- OpenStreetMap data (read through the public Overpass servers) is uneven. Some areas have few businesses with a website listed. The workflow tries three servers and then stops calmly.
- Gmail has its own sending limits. Use a dedicated outreach address and keep the daily cap.
- Opens, clicks and deliverability are not tracked.
- It was built and run on a self-hosted n8n. n8n changes often, so if a node asks you to update a setting after import, update it.

## Licence

[MIT](LICENSE). n8n itself has its own [licence](https://docs.n8n.io/sustainable-use-license/), which applies to running n8n.

Built by [Automate with Bibo](https://links.automatewithbibo.com).
