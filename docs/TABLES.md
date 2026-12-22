# The four data tables

Create these four tables in n8n (**Data tables** in the left menu). Column names must match exactly (all lower case). Every table also gets n8n's automatic `id` column. All columns are **text** columns.

You can create each table and import the matching CSV from `sample-data/` (column headers, plus one clearly fictional row in Outreach Leads and one in Do Not Contact; those rows are safe and never trigger anything). Delete the example rows before you go live.

## 1. Outreach Leads

One row per business the desk has looked at. This is the main log.

| column | what it holds |
|---|---|
| `osm_id` | where the lead came from (map id, or `pick/<id>` for your own picks) |
| `business` | business name |
| `city` | area and city |
| `country` | country |
| `category` | business type (bakery, clinic...) |
| `channel` | `email`, `whatsapp` or `instagram` |
| `contact` | the email address, phone number (digits), or `ig:handle` |
| `message` | the message that was written |
| `subject` | email subject (email leads only) |
| `short_task` | a short label used inside the message |
| `status` | `approved - tap to send` (card waiting), `sent ...`, `skipped`, `do not contact`, or why no card was made (`needs a detail`, `no contact found`...) |
| `sent_on` | when it was logged, `yyyy-MM-dd HH:mm` |
| `followup` | follow-up stage marker (`card sent`, `follow-up sent`, `card 7 sent`...) |
| `followup_on` | when that marker was set |
| `reply` | `yes`, `said stop`, `bounced` (or an auto-reply note) |
| `reply_on` | when the reply was noted |

## 2. Outreach Cards

The card that is on screen in Telegram, so a button tap can find its lead.

| column | what it holds |
|---|---|
| `token` | random code inside the button |
| `phone` | the lead's contact (name kept from the first version) |
| `message` | message text |
| `business` | business name |
| `subject` | email subject |
| `card` | the card text shown in Telegram |
| `tg_msg` | the Telegram message id of the card |
| `claimed` | `open` while the card can be sent. The email button sets it to `sending` just before Gmail is called, so a fast double tap cannot send twice. Add this as a text column. |

## 3. Do Not Contact

Anyone on this list is blocked on every channel, forever.

| column | what it holds |
|---|---|
| `added` | when |
| `business` | business name |
| `contact` | email, phone digits or `ig:handle` |
| `reason` | `Owner tapped Do not contact` or `said stop` |

## 4. My Picks (hand-sourced leads)

Businesses you choose by hand. They go **before** anything found on the map. A pick needs a website, because the real detail in the message is checked against that page.

| column | what it holds |
|---|---|
| `business` | name |
| `website` | their website (needed) |
| `category` | business type |
| `area` | area or city |
| `email` | optional |
| `phone` | optional |
| `instagram` | optional handle |

Example pick row: `Sunrise Bakery | https://sunrise-bakery.example | bakery | Ikeja | | | `. Use real businesses.

After creating each table, open it. The id is the last part of the address in your browser. You will paste the four ids into `config.json`.
