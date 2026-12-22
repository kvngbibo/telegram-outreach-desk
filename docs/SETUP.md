# Setup, step by step

About 40 minutes the first time. You do these once.

## 1. Make a Telegram bot

1. In Telegram, open **@BotFather** and send `/newbot`. Follow the two questions.
2. BotFather gives you a **bot token**. Keep it private. Anyone with it controls the bot.
3. Use a **dedicated bot for this desk**. Telegram allows only one webhook per bot, so a bot that another n8n workflow already listens to cannot be reused.
4. Open your new bot in Telegram and press **Start**, then send it any message.

## 2. Find your own Telegram user id

The desk only obeys button taps from your own account, so it needs your id.

1. In a browser, open `https://api.telegram.org/botYOUR_TOKEN/getUpdates` (put your real token in place of `YOUR_TOKEN`, no spaces).
2. Find `"from":{"id":123456789` in the text. That number is your id.
3. Close the tab. Do not share that address, it contains your token.

## 3. Create the four data tables

Follow [TABLES.md](TABLES.md). You can import the CSVs from `sample-data/`. Then open each table in n8n and copy its id from the browser address bar.

## 4. Make the credentials in n8n

Open **Credentials > Create credential**:

| Credential | What to put in it | Used by |
|---|---|---|
| **Telegram API** | your bot token | every Telegram node |
| **Gmail OAuth2 API** | sign in with your outreach Gmail | *Send the email* (card sync), *Check the outreach inbox* (follow-ups) |
| **Google Gemini (PaLM) API** | an API key from Google AI Studio | *Write the detail* (daily cards) |
| **Header Auth** | name `x-outreach-key`, value a long random secret | *Next card webhook* (daily cards), *Ask for the next card* (card sync). Use the **same** credential on both. |

Use a **separate Gmail account just for outreach**, not your main one.

## 5. Fill in your settings

1. Copy `config.example.json` to `config.json`.
2. Fill in every line:
   - `telegram_chat_id`: your user id from step 2.
   - `sender_name`, `company_name`, `website_url`: how you sign your messages. `website_url` is the only link in every message.
   - `one_line_pitch`: one sentence about what you do, ending with a full stop. It is read by strangers, so write it carefully.
   - `outreach_gmail`: your outreach address (the one from step 4).
   - `n8n_base_url`: your n8n address, `https://...`, no slash at the end.
   - `next_card_path`: a long random text of your own. A good one: run `python3 -c "import secrets; print(secrets.token_hex(16))"`.
   - `timezone`: for example `Africa/Lagos`.
   - `table_ids`: the four ids from step 3.
3. Run:

```
python3 scripts/configure.py config.json
```

If a setting is missing it stops and says which one. Otherwise it writes three files into `configured/`.

`config.json` and `configured/` hold your own addresses and ids. They are in `.gitignore`. Never commit them.

## 6. Import and connect

1. In n8n: **Workflows > Import from file**. Import the three files from `configured/`.
2. In each workflow, open every node that shows a red credential warning and pick the credential from step 4:
   - **Outreach desk - daily cards**: *Ask the owner*, *Ask the owner (email)*, *Tell the owner it was short*, *Tell the owner: no leads today* (Telegram); *Write the detail* (Gemini); *Next card webhook* (Header Auth).
   - **Outreach desk - card sync**: *Telegram button tap* and the other Telegram nodes (Telegram); *Send the email* (Gmail); *Ask for the next card* (Header Auth).
   - **Outreach desk - email follow-ups**: *Ask the owner: follow-up* (Telegram); *Check the outreach inbox* (Gmail).
3. In the Gmail node *Send the email*, check that the sender is your outreach account.

## 7. Test it

1. Add one real business of your own choice to **My Picks** (needs a website).
2. Open **Outreach desk - daily cards** and press **Execute workflow**. Within a minute, one card arrives in Telegram.
3. Activate **Outreach desk - card sync** first (the buttons only work while it is active), then the other two.
4. Tap **Skip**. A short confirmation appears and the next card is asked for.
5. Before your first real email, send one card to an address of your own using **Send this email**, and check that it arrives and the opt-out line is there.

When it works, leave the three workflows active. Cards start every morning at 8:30 and follow-ups at 9:47 (change the times in the first node of each workflow).

## Problems

- **No card arrives:** open the last execution of *daily cards*. If it says "no new leads", add a pick, or try again later (public map servers sometimes time out).
- **Buttons do nothing:** *card sync* must be active, and n8n must be reachable on a public https address. Check that no other workflow listens to the same bot.
- **"Nothing was sent" after Send this email:** the card was already used, or the lead is not an email lead. Read the message, it says which.
