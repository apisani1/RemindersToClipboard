# Copy Reminders List

An iPhone shortcut that copies a Reminders list to the clipboard as text, with subtasks indented:

```
Trip
- Book flights
- Pack
    - Passport
    - Charger
- Call the hotel
```

## What you need

- An iPhone with **Pythonista 3** installed, updated to the latest version. You don't have to add a script to it, because the Python code is inside the shortcut.
- A Mac, once, to sign the shortcut file. Apple doesn't allow unsigned shortcuts to be installed.

## Install

1. On the Mac, download `Copy Reminders List (unsigned).shortcut` into **Downloads**. To check it before you sign it, see [What's inside](#whats-inside).
2. Open **Terminal** and paste this line:

   ```
   cd ~/Downloads && shortcuts sign --mode anyone --input "Copy Reminders List (unsigned).shortcut" --output "Copy Reminders List.shortcut" && open "Copy Reminders List.shortcut"
   ```
3. Click **Add Shortcut**. It appears on your iPhone if both devices sync Shortcuts through iCloud. If it doesn't, AirDrop `Copy Reminders List.shortcut` to the iPhone and open it there.
4. On the iPhone, open the shortcut in the Shortcuts app, tap **ⓘ**, then **Add to Home Screen**.

## Use

1. Tap the icon. The first time, allow the permissions it asks for.
2. Pick a list.
3. Paste the text wherever you want it.

## Good to know

- Completed reminders are left out. A list with nothing left to do doesn't appear in the picker.
- Sections aren't included, because Apple doesn't make them available to shortcuts.
- Items are in the order they were created, which can differ from the order you see in Reminders.
- If a parent reminder is completed, its open subtasks appear as regular items.
- Lists with the same name are combined.
- Start it from its icon or the Shortcuts app. It doesn't work from the share sheet in Reminders.

## Change the format

Open the shortcut and find the **second** Run Pythonista Script action, just before **Copy to Clipboard**. The settings are near the top of its code:

| Setting | What it does | Default |
| --- | --- | --- |
| `BULLET` | Text before each item | `'- '` |
| `INDENT` | Space before each subtask | four spaces |
| `SHOW_LIST_NAME` | Puts the list name on the first line. Use `False` to leave it out. | `True` |

## If something goes wrong

- **"Error: no reminders received":** in both **Run Pythonista Script** actions, tap **Input Files**, choose **Select Variable**, and tap the *Text* directly above that action.
- **An action asks for a script or shows no code:** update Pythonista, then install the shortcut again.
- **A list is missing:** check that it has at least one reminder that isn't completed.

## What's inside

The unsigned shortcut is a text file, so you can open it on GitHub or in a text editor and read all of it before you sign it. It has 14 actions, in this order:

1. **Comment:** says what the shortcut does.
2. **Find Reminders:** gets the reminders that aren't completed, oldest first.
3. **Repeat with Each:** goes through them one at a time.
4. **Text:** writes one line with the reminder's list, parent and title.
5. **Add to Variable:** adds that line to `Lines`.
6. **End Repeat**
7. **Text:** puts all the lines together.
8. **Run Pythonista Script:** turns the lines into a list of your list names.
9. **Split Text:** separates the names.
10. **Choose from List:** asks you to pick one.
11. **Text:** puts the name you picked above all the lines.
12. **Run Pythonista Script:** formats the list you picked.
13. **Copy to Clipboard:** copies the result.
14. **Show Notification:** tells you which list was copied.

Both Run Pythonista Script actions contain the same Python code. [`copy_reminders_list.py`](copy_reminders_list.py) is a copy of it that's easier to read. You don't have to install that file, and changing it doesn't change the shortcut.

In the shortcut file, the code shows `<`, `>` and `&` as `&lt;`, `&gt;` and `&amp;`. That's normal for this type of file.

## Privacy

To build the picker, the shortcut reads the titles of your open reminders in every list. Its code doesn't connect to the internet or save anything. Only the list you pick goes to the clipboard.
