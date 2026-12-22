# Making it yours

Everything below is edited inside the n8n workflow, in the node named.

## Another country or region

- **Where it looks:** node *Pick cities for today* (daily cards). The `LAGOS`, `ABUJA` and `OTHERS` lists hold areas with latitude and longitude, and `boxes` holds the search rectangles. Replace them with your own areas.
- **Phone numbers:** node *Pull their contacts*. The lines that start a number with `234` and the pattern `(?:\+?234|0)[\s-]?[789][01]\d...` are Nigerian. Change them to your country code and number shape. A number must have at least 12 digits to count as WhatsApp-ready.
- **Business types:** the `TYPE_OF` function maps a business category to one of the message types. The `T` table holds the fixed problem line per type.
- **Language:** the system message in node *Write the detail* says "professional English".

## Your message

- **Problem lines:** node *Pull their contacts*, table `T`, field `pain` (one per business type). These are example sentences. Write your own, in your own words, about what you really do.
- **Closing question:** node *Build the card*, table `Q`.
- **Introduction line:** `ONE_LINE_PITCH` in `config.json` (re-run `configure.py` and re-import to change it).
- **Follow-ups:** node *Who needs a follow-up*, table `T` (three texts per type: day 3, 7, 14).
- **Opt-out line:** `OPT` in *Build the card* and `STOP` in *Who needs a follow-up*.

## Volume

- **Cards per day:** node *Count the cards*. `total: 10` and the `3 / 3 / 4` split (WhatsApp, Instagram, email) are set there, and `sendable < 10` decides when it stops.
- **Follow-ups per day:** node *Max 5 follow-up cards a day*.
- **Times:** the cron in *Every morning 8:30* and *Every morning 9:47*.

## Rules that stop a card

The checks are in the `problems` list of *Build the card*: greeting, opener shape and length, question, link count, message length (60 to 190 words), no long numbers on chat channels. If a check blocks too many cards for your wording, adjust the check, not the safety rules.

After any change to `config.json`, run `configure.py` again and re-import the workflow. Changes made inside n8n stay in n8n.
