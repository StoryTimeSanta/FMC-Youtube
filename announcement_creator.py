from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import pyperclip
import os


TIMEZONE = "America/Chicago"

PLAYLIST = "Video Announcements - First Methodist Church of Livingston Texas"


SCRIPTING_OPTIONS = [
    "Cameron Supak",
    "Ethan Ainsworth",
    "Richard Hudson"
]

TALENT_OPTIONS = [
    "Ethan Ainsworth",
    "Rev. Dr. Cameron Supak",
    "Richard Hudson",
    "Rev. Joel McMahon"
]


def next_sunday():
    now = datetime.now(ZoneInfo(TIMEZONE))

    days_until = (6 - now.weekday()) % 7

    if days_until == 0:
        days_until = 7

    return now + timedelta(days=days_until)


def choose_multiple(label, options):

    print("\n" + label)

    for i, item in enumerate(options, 1):
        print(f"{i}. {item}")

    print(f"{len(options)+1}. Custom")

    answer = input(
        "\nChoose numbers separated by commas: "
    )

    results = []

    for choice in answer.split(","):

        choice = choice.strip()

        if choice == str(len(options)+1):
            results.append(
                input("Enter custom name: ")
            )

        elif choice:
            results.append(
                options[int(choice)-1]
            )

    return ", ".join(results)



date = next_sunday()

date_code = date.strftime("%y%m%d")

title = f"{date_code} - Video Announcements"


print("\n================================")
print("Livingston FMC Announcement Tool")
print("================================")

print("\nScheduled:")
print(
    date.strftime("%A, %B %d, %Y")
)
print("9:00 AM America/Chicago")


video = input(
    "\nDrag video file here: "
).strip()


thumbnail = input(
    "\nDrag thumbnail image here: "
).strip()


scripting = choose_multiple(
    "Scripting",
    SCRIPTING_OPTIONS
)


talent = choose_multiple(
    "Talent",
    TALENT_OPTIONS
)


description = f"""
Welcome to Livingston (Texas) First Methodist Church.

Our worship services are every Sunday morning at 9am and 11am.

For More Information visit:
LivingstonFMC.org

Scripting: {scripting}

Recorded & Edited by:
Richard Hudson

Talent:
{talent}
"""


output = f"""
TITLE:
{title}

PLAYLIST:
{PLAYLIST}

SCHEDULE:
{date.strftime("%A, %B %d, %Y")}
9:00 AM America/Chicago

VIDEO:
{video}

THUMBNAIL:
{thumbnail}


DESCRIPTION:

{description}
"""


filename = f"{date_code}-video-announcement.txt"

with open(filename, "w") as f:
    f.write(output)


pyperclip.copy(description)

print("\n================================")
print("Created test package:")
print(filename)
print("================================")

print("\nDescription copied to clfrom datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import pyperclip
import os


TIMEZONE = "America/Chicago"

PLAYLIST = "Video Announcements - First Methodist Church of Livingston Texas"


SCRIPTING_OPTIONS = [
    "Cameron Supak",
    "Ethan Ainsworth",
    "Richard Hudson"
]

TALENT_OPTIONS = [
    "Ethan Ainsworth",
    "Rev. Dr. Cameron Supak",
    "Richard Hudson",
    "Rev. Joel McMahon"
]


def next_sunday():
    now = datetime.now(ZoneInfo(TIMEZONE))

    days_until = (6 - now.weekday()) % 7

    if days_until == 0:
        days_until = 7

    return now + timedelta(days=days_until)


def choose_multiple(label, options):

    print("\n" + label)

    for i, item in enumerate(options, 1):
        print(f"{i}. {item}")

    print(f"{len(options)+1}. Custom")

    answer = input(
        "\nChoose numbers separated by commas: "
    )

    results = []

    for choice in answer.split(","):

        choice = choice.strip()

        if choice == str(len(options)+1):
            results.append(
                input("Enter custom name: ")
            )

        elif choice:
            results.append(
                options[int(choice)-1]
            )

    return ", ".join(results)



date = next_sunday()

date_code = date.strftime("%y%m%d")

title = f"{date_code} - Video Announcements"


print("\n================================")
print("Livingston FMC Announcement Tool")
print("================================")

print("\nScheduled:")
print(
    date.strftime("%A, %B %d, %Y")
)
print("9:00 AM America/Chicago")


video = input(
    "\nDrag video file here: "
).strip()


thumbnail = input(
    "\nDrag thumbnail image here: "
).strip()


scripting = choose_multiple(
    "Scripting",
    SCRIPTING_OPTIONS
)


talent = choose_multiple(
    "Talent",
    TALENT_OPTIONS
)


description = f"""
Welcome to Livingston (Texas) First Methodist Church.

Our worship services are every Sunday morning at 9am and 11am.

For More Information visit:
LivingstonFMC.org

Scripting: {scripting}

Recorded & Edited by:
Richard Hudson

Talent:
{talent}
"""


output = f"""
TITLE:
{title}

PLAYLIST:
{PLAYLIST}

SCHEDULE:
{date.strftime("%A, %B %d, %Y")}
9:00 AM America/Chicago

VIDEO:
{video}

THUMBNAIL:
{thumbnail}


DESCRIPTION:

{description}
"""


filename = f"{date_code}-video-announcement.txt"

with open(filename, "w") as f:
    f.write(output)


pyperclip.copy(description)

print("\n================================")
print("Created test package:")
print(filename)
print("================================")

print("\nDescription copied to clipboard.")from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import pyperclip

TIMEZONE = "America/Chicago"

DESCRIPTION = """Welcome to Livingston (Texas) First Methodist Church.

Our worship services are every Sunday morning at 9am and 11am.

For More Information visit:
LivingstonFMC.org

Scripting: {scripting}

Recorded & Edited by:
Richard Hudson

Talent:
{talent}
"""

SCRIPTING_OPTIONS = [
    "Cameron Supak",
    "Ethan Ainsworth",
    "Richard Hudson"
]

TALENT_OPTIONS = [
    "Ethan Ainsworth",
    "Rev. Dr. Cameron Supak",
    "Richard Hudson",
    "Rev. Joel McMahon"
]


def next_sunday():
    now = datetime.now(ZoneInfo(TIMEZONE))
    days = (6 - now.weekday()) % 7
    if days == 0:
        days = 7
    return now + timedelta(days=days)


def choose(title, options):
    print(f"\n{title}")

    for i, item in enumerate(options, start=1):
        print(f"{i}. {item}")

    print(f"{len(options)+1}. Custom")

    answer = input("\nSelection (comma separated): ")

    chosen = []

    for part in answer.split(","):
        part = part.strip()

        if not part:
            continue

        if part == str(len(options)+1):
            custom = input("Custom name: ")
            chosen.append(custom)
        else:
            chosen.append(options[int(part)-1])

    return "\n".join(chosen)


date = next_sunday()

title = date.strftime("%y%m%d") + " - Video Announcements"

print("=" * 50)
print(title)
print("=" * 50)

thumbnail = input("\nDrag thumbnail image here:\n").strip()

scripting = choose("SCRIPTING", SCRIPTING_OPTIONS)

talent = choose("TALENT", TALENT_OPTIONS)

description = DESCRIPTION.format(
    scripting=scripting,
    talent=talent
)

print("\n")
print("=" * 50)

print("TITLE\n")
print(title)

print("\nSCHEDULE")
print(date.strftime("%B %d, %Y"))
print("9:00 AM America/Chicago")

print("\nDESCRIPTION\n")
print(description)

pyperclip.copy(title)

print("\nTitle copied to clipboard.")

