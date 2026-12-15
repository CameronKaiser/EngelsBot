# Standard Library
import asyncio
import datetime
import random
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

import discord
import requests
import zipfile
import io
import csv
import re

# Third Party
import cv2
import streamlink
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

import Airtable
import Configuration
# Local Module
import Mutables
import Configuration as C
from Models import GovernmentMeeting

# Easy Access
from Configuration import (ROLES, GUILD_ID, REGISTRIES, BRANCHES, Branch)

def is_admin(roles):
    if roles:
        for role in roles:
            if role in ROLES.ADMIN_LIST:
                return True

    return False

async def start_cooldown():
    Mutables.cooldown = True
    await asyncio.sleep(900) # 15 minutes
    Mutables.cooldown = False

def prepare_response(response):
    response_chunks = []

    if len(response) > 2000:
        lines = response.split('\n')
        buffer = ''
        for line in lines:
            if len(buffer) + len(line) + 1 > 2000:
                response_chunks.append(buffer)
                buffer = ''

            buffer += line + '\n'

        if buffer.strip():
            response_chunks.append(buffer)

    else:
        response_chunks.append(response)

    return response_chunks

async def get_predefined_objects(client):
    C.GUILD = client.get_guild(GUILD_ID)

    for registry in REGISTRIES:
        object_type = registry._object_type
        print(f'Getting pre-defined {object_type}s...', end='')
        objects_processed = await registry.hydrate(client)

        print(f' done! ({len(objects_processed.successes)} {object_type}s successfully grabbed)', end='')
        if objects_processed.failures:
            print(
                f' | FAILURES: the following {object_type}s could not be found. '
                f'Ensure the ID is correct and the bot has access to them - {objects_processed.failures}', end='')

        print()

async def list_welcomeable_members(client, WELCOME_CHANNEL):

    chapter_members = 0
    branch_members  = 0

    for user in client.solidarity_api.cached_users:
        user_object = client.solidarity_api.cached_users[user]
        data = user_object.data
        custom_data = user_object.data.get("custom_user_properties")

    #   Check if member
        print(custom_data)
        if custom_data.get('membership-status') and custom_data['membership-status'][0]['value'] == 'AfVqfj0n' and (data.get('chapter_id') == C.CHAPTER_ID or data.get('chapter_id') in C.BRANCHES):
            if custom_data.get('welcome-status') and custom_data['welcome-status'][0]['label'] == 'Awaiting Welcome':
                if data.get('chapter_id') == C.CHAPTER_ID:
                    chapter_members += 1
                else:
                    branch_members += 1

    message = ""

    if chapter_members:
        message += f"**Sonoma County** members in need of welcoming: {chapter_members}"

    if branch_members:
        message += f"\n**Branch** members in need of welcoming: {branch_members}"

    if message:
        await WELCOME_CHANNEL.send(message)

async def acquire_wisdom(message):
    words = re.findall(r"[a-zA-Z]+", message)

    scores = {}
    for question in Configuration.QUESTIONS:
        score = 0
        for trigger_group in question.trigger_words:
            for trigger_word in trigger_group:
                if trigger_word in words:
                    score += 1
                    break

        if question.imperative_words:
            for imperative_group in question.imperative_words:
                approved = False
                for imperative_word in imperative_group:
                    if imperative_word in words:
                        approved = True
                        break

                if not approved:
                    score = 0
                    break


        scores[random.choice(question.answers)] = score / len(words)

    print(scores)

    best = max(scores.items(), key=lambda x: x[1])
    if best[1] >= 0.25:
        return best[0]
    elif '?' in message:
        return random.choice(Configuration.MISUNDERSTANDING_ANSWERS)

    return None

async def check_election(channel):
    print('1')
    if Mutables.local_election_last_modified is None:
        await get_election_results()
        return

    print('2')
    previous_local_time    = Mutables.local_election_last_modified
    previous_governor_time = Mutables.governor_election_last_modified

    message = await get_election_results()

    new_governor_results = ""
    new_local_results    = ""

    print(f'{previous_local_time} vs {Mutables.local_election_last_modified}')
    print(f'{previous_governor_time} vs {Mutables.governor_election_last_modified}')

    if Mutables.local_election_last_modified != previous_local_time:
        new_local_results = "# 🚨 NEW SONOMA COUNTY RESULTS!\n"

   # if new_governor_results or new_local_results:
    if new_local_results:
        await channel.send(f"{new_local_results}{message}")

async def get_sonoma_election_link():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled",])

        context = await browser.new_context(
            user_agent = (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            locale     = "en-US",
            viewport   = {"width": 1920, "height": 1080},
        )

        # Remove navigator.webdriver = true
        await context.add_init_script("""
                    Object.defineProperty(navigator, 'webdriver', {
                        get: () => undefined
                    });
                """)

        # Fake Chrome-specific properties
        await context.add_init_script("""
                    Object.defineProperty(navigator, 'platform', {
                        get: () => 'Win32'
                    });
                """)

        page = await context.new_page()

        await page.goto("https://results.enr.clarityelections.com/CA/Sonoma/127275/web.345435/#/summary", wait_until="networkidle")

        await page.wait_for_selector(f"[aria-label='Download Summary CSV']")
        element = await page   .query_selector(f"[aria-label='Download Summary CSV']")
        link    = await element.get_attribute ("href")

        await browser.close()
        return link

async def get_election_results():
    joanna_results = [['Candidate', 'Votes', 'Percentage']]
    quinn_results  = [['Candidate', 'Votes', 'Percentage']]
    sarah_results  = [['Candidate', 'Votes', 'Percentage']]
    bagby_results  = [['Candidate', 'Votes', 'Percentage']]
    jackie_results = [['Candidate', 'Votes', 'Percentage']]
    kim_results    = [['Candidate', 'Votes', 'Percentage']]

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    }

    link     = await get_sonoma_election_link()
    response = requests.get(link, headers=headers)

    gmt_time       = parsedate_to_datetime(response.headers.get("Last-Modified"))
    local_time     = gmt_time.astimezone(ZoneInfo("America/Los_Angeles"))
    formatted_time = local_time.strftime("%B %d, %Y, %I:%M %p").replace(" 0", " ").replace("AM", "a.m.").replace("PM", "p.m.")

    Mutables.local_election_last_modified = formatted_time

    with zipfile.ZipFile(io.BytesIO(response.content)) as zipped:
        file_name = zipped.namelist()[0]

        with zipped.open(file_name) as file:
            text   = io.TextIOWrapper(file, encoding="utf-8", errors="replace")
            reader = csv.reader(text)

            for row in reader:
                if 'County Supervisor, 2nd District' in row[1]:
                    name = row[2] if row[2] == 'JOANNA PAUN' else row[2].title()
                    joanna_results.append([name, format(int(row[4]), ","), row[5] + '%'])
                elif 'Governing Board Member, Sonoma County Board of Education, Trustee Area 2' in row[1]:
                    name = row[2] if row[2] == 'CAITLIN QUINN' else row[2].title()
                    quinn_results.append([name, format(int(row[4]), ","), row[5] + '%'])
                elif 'Governing Board Member, Petaluma Joint Union High School District, Trustee Area 5' in row[1]:
                    name = row[2] if row[2] == 'SARAH SEITCHIK SEBASTIAN' else row[2].title()
                    sarah_results.append([name, format(int(row[4]), ","), row[5] + '%'])
                elif 'County Supervisor, 4th District' in row[1]:
                    name = row[2] if row[2] == 'MELANIE BAGBY' else row[2].title()
                    bagby_results.append([name, format(int(row[4]), ","), row[5] + '%'])
                elif 'Member of the State Assembly, 12th District' in row[1]:
                    name = row[2] if row[2] == 'JACKIE ELWARD' else row[2].title()
                    jackie_results.append([name, format(int(row[4]), ","), row[5] + '%'])
                elif 'Insurance Commissioner' in row[1]:
                    name = row[2] if row[2] == 'JANE KIM' else row[2].title()
                    kim_results.append([name, format(int(row[4]), ","), row[5] + '%'])

    return f'# 📈 Live Election Results\n' \
           f'## District 2 Race ({formatted_time})\n'          \
           f'{tableize(joanna_results)}\n'   \
           f'## Petaluma BOE Race ({formatted_time})\n'            \
           f'{tableize(quinn_results)}\n' \
           f'## Petaluma School Board Race ({formatted_time})\n' \
           f'{tableize(sarah_results)}\n' \
           f'## District 4 Race ({formatted_time})\n' \
           f'{tableize(bagby_results)}\n' \
           f'## Assembly Race (JUST SONOMA) ({formatted_time})\n' \
           f'{tableize(jackie_results)}\n' \
           f'## Insurance Commissioner Race (JUST SONOMA) ({formatted_time})\n' \
           f'{tableize(kim_results)}'

async def get_branches(client):
    for branch in BRANCHES:
        branch_data = BRANCHES[branch]
        try:
            BRANCHES[branch] = Branch(branch_data, client)

            print(f"Branch {branch_data['name']} successfully retrieved.")
        except Exception as error:
            print(f"Could not retrieve branch {branch_data['name']} - {error}")

async def update_events(client):
    try:
        await client.google_api    .get_events()
        await client.solidarity_api.get_events()
    except Exception as error:
        return f"Encountered error during event retrieval - deferring action so as to preserve calendar: {error}"

    engels_id = '15c2778ff1500632209a3609f5dea164325b8db50375c24ebea8e22e3ab8dca8@group.calendar.google.com'

    updated  = 0
    added    = 0
    deleted  = 0

    solidarity_events = client.solidarity_api.cached_events
    google_events     = client.google_api    .cached_events

    for solidarity_event_id, solidarity_event in solidarity_events.items():

        if solidarity_event_id in google_events:
            google_event = google_events[solidarity_event_id]
            if not solidarity_event == google_event:
                response = await client.google_api.update_event(solidarity_event.payload)
                print(f"Event updated: {response}")
                updated += 1
        else:
            print(solidarity_event.payload)
            response = await client.google_api.create_event(solidarity_event.payload)
            print(f"Event added: {response}")
            added += 1

    for google_event_id, google_event in google_events.items():
        if google_event_id not in solidarity_events and google_event.calendar_id == C.GOOGLE_CALENDAR_ID and google_event.status != 'cancelled':
            response = await client.google_api.delete_event(google_event)
            print(f"Deleted google event {google_event_id} from Engels' Calendar as it was not found in Solidarity Tech: {response}")
            deleted += 1

    diagnostics = f'Calendar events synced! ({added} added, {updated} updated, {deleted} deleted)'
    print(diagnostics)

    return diagnostics

async def announce_events(client):
    events = client.solidarity_api.cached_events
    for key, event in events.items():
        minutes_away = int((event.start_time - datetime.datetime.now().astimezone(ZoneInfo("America/Los_Angeles"))).total_seconds() // 60) + 1
        if 5 < minutes_away <= 60 and not event.virtual_pair:
            message = f"### {event.vague_title} is happening in {minutes_away} minutes!\n" \
                      f"The event is taking place at {event.payload['location']}.\n\n"      \
                      f"{event.payload['description'].split('RSVP: ')[0] if event.payload['description'] else ''}"

            if 'chapterbusiness' in event.tags:
                await C.CHANNELS.DSA_BUSINESS.send(message)
            elif 'social' in event.tags:
                await C.CHANNELS.DSA_CHATTING.send(message)

async def compile_meeting_message():

    events = []

    #   SANTA ROSA CITY COUNCIL

    url = "https://santa-rosa.legistar.com/DepartmentDetail.aspx?ID=17190&GUID=2FBCEAF9-1480-46F3-B6E3-855EC2714EA4&Mode=MainBody"

    resp = requests.get(url)

    soup = BeautifulSoup(resp.text, "html.parser")

    calendar = soup.find(id="ctl00_ContentPlaceHolder1_gridCalendar_ctl00")
    if calendar is None:
        raise ValueError("Target element not found")

    santa_rosa_events = calendar.find_all("tr")
    santa_rosa_event = santa_rosa_events[-1]

    values = santa_rosa_event.find_all("td")

#   The base event time may be the closed session - we will try to extract the public session time if available
    detailed_time = None
    accessible_agenda_element = values[6].find('a')
    if accessible_agenda_element:
        accessible_agenda_url = f"https://santa-rosa.legistar.com/{accessible_agenda_element.get('href')}"
        accessible_agenda_dom = requests.get(accessible_agenda_url)
        accessible_agenda     = BeautifulSoup(accessible_agenda_dom.text, "html.parser")
        spans = accessible_agenda.find_all("span")

        for i in range(min(100, len(spans))):
            span = spans[i]
            if "regular sess" in span.get_text().lower():
                detailed_time = span
                break

    flock_detected = False
    details_url = f"https://santa-rosa.legistar.com/{values[4].find('a').get('href')}"
    details_dom = requests.get(details_url)
    details     = BeautifulSoup(details_dom.text, "html.parser")
    grid        = details.find(id="ctl00_ContentPlaceHolder1_gridMain")
    body        = grid.find("tbody")
    entries     = body.find_all("tr")
    for entry in entries:
        contents = entry.find_all("td")
        if "flock" in contents[3].get_text().lower() or "flock" in contents[5].get_text().lower():
            flock_detected = True
            break

    date     = values[0].get_text(strip=True)
    time     = values[2].get_text(strip=True)
    if detailed_time:
        time = re.split(r'p\.m\.', detailed_time.get_text(strip=True), flags=re.I)[0] + "P.M."
    location = values[3].get_text(strip=True).replace("\r\n", " ")
    title    = "Santa Rosa City Council Meeting"
    agenda_url = None
    link = values[5].find("a")
    if link and link.get("href"):
        agenda_url = f"https://santa-rosa.legistar.com/{link.get('href')}"

    santa_rosa_meeting = GovernmentMeeting(date, time, location, title, agenda_url, flock_detected)

#   PETALUMA CITY COUNCIL

    petaluma_url = "https://cityofpetaluma.org/meetings/"

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled", ])

        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            locale="en-US",
            viewport={"width": 1920, "height": 1080},
        )

        # Remove navigator.webdriver = true
        await context.add_init_script("""
                    Object.defineProperty(navigator, 'webdriver', {
                        get: () => undefined
                    });
                """)

        # Fake Chrome-specific properties
        await context.add_init_script("""
                    Object.defineProperty(navigator, 'platform', {
                        get: () => 'Win32'
                    });
                """)

        page = await context.new_page()
        await page.goto(petaluma_url, wait_until="networkidle")

        frame = page.frame(name="contentframe")

        await frame.wait_for_selector("#upcomingMeetingsTable")
        event_list = frame.locator("#upcomingMeetingsTable").locator("tbody")

        petaluma_events = await event_list.locator("tr").all()

        for petaluma_event in petaluma_events:
            details = await petaluma_event.locator("td").all()
            if "city council" in (await details[0].inner_text()).lower():
                date_string = (await details[1].inner_text()).split(" ")

                flock_detected = False
                date = date_string[0] + " " + date_string[1] + " " + date_string[2]
                time = date_string[3] + " " + date_string[4]
                location = "Petaluma Community Center, 320 N. McDowell Blvd, Petaluma, CA 94954"
                title = "Petaluma City Council Meeting"
                agenda_url = None
                links = await petaluma_event.locator("a").all()
                if links:
                    agenda_url = "https://cityofpetaluma.primegov.com" + await links[0].get_attribute("href")
                    if len(links) > 1:
                        accessible_agenda_url = "https://cityofpetaluma.primegov.com" + await links[1].get_attribute("href")
                        accessible_agenda_dom = requests.get(accessible_agenda_url)
                        accessible_agenda = BeautifulSoup(accessible_agenda_dom.text, "html.parser")

                        divs = accessible_agenda.find(id="MeetingContents").find_all("div")

                        for i in range(min(5, len(divs))):
                            div = divs[i]
                            lines = div.get_text(separator="\n").split("\n")
                            for line in lines:
                                if "reg" in line.lower() and "session" in line.lower():
                                    parts = line.split(" ")
                                    time = parts[2] + (" " + parts[3] if len(parts) > 3 else "")
                                    break

                petaluma_meeting = GovernmentMeeting(date, time, location, title, agenda_url, flock_detected)
                events.append(petaluma_meeting)

                break

        await browser.close()

#   COTATI CITY COUNCIL

    cotati_url = "https://cotaticity.primegov.com/public/portal"

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled", ])

        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            locale="en-US",
            viewport={"width": 1920, "height": 1080},
        )

        # Remove navigator.webdriver = true
        await context.add_init_script("""
                        Object.defineProperty(navigator, 'webdriver', {
                            get: () => undefined
                        });
                    """)

        # Fake Chrome-specific properties
        await context.add_init_script("""
                        Object.defineProperty(navigator, 'platform', {
                            get: () => 'Win32'
                        });
                    """)

        page = await context.new_page()
        await page.goto(cotati_url, wait_until="networkidle")



        await page.wait_for_selector("#upcomingMeetingsTable")
        event_list = page.locator("#upcomingMeetingsTable").locator("tbody")

        cotati_events = await event_list.locator("tr").all()

        for cotati_event in cotati_events:
            details = await cotati_event.locator("td").all()
            if "city council" in (await details[0].inner_text()).lower():
                date_string = (await details[1].inner_text()).split(" ")

                flock_detected = False
                date = date_string[0] + " " + date_string[1] + " " + date_string[2]
                time = date_string[3] + " " + date_string[4]
                location = "City Council Chamber, City Hall 201 W. Sierra Avenue"
                title = "Cotati City Council Meeting"
                agenda_url = None
                links = await cotati_event.locator("a").all()
                if links:
                    agenda_url = "https://cotaticity.primegov.com" + await links[0].get_attribute("href")
                #   Revisit when meeting is closer so we know structure
                    if len(links) > 5:
                        accessible_agenda_url = "https://cotaticity.primegov.com" + await links[1].get_attribute("href")
                        accessible_agenda_dom = requests.get(accessible_agenda_url)
                        accessible_agenda = BeautifulSoup(accessible_agenda_dom.text, "html.parser")

                        divs = accessible_agenda.find(id="MeetingContents").find_all("div")

                        for i in range(min(5, len(divs))):
                            div = divs[i]
                            lines = div.get_text(separator="\n").split("\n")
                            for line in lines:
                                if "reg" in line.lower() and "session" in line.lower():
                                    parts = line.split(" ")
                                    time = parts[2] + (" " + parts[3] if len(parts) > 3 else "")
                                    break

                cotati_meeting = GovernmentMeeting(date, time, location, title, agenda_url, flock_detected)
                events.append(cotati_meeting)

                break

        await browser.close()

 #   ROHNERT PARK CITY COUNCIL

    rohnert_park_url = "https://www.rpcity.ca.gov/129/Meeting-Central"

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled", ])

        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            ),
            locale="en-US",
            viewport={"width": 1920, "height": 1080},
        )

        # Remove navigator.webdriver = true
        await context.add_init_script("""
                    Object.defineProperty(navigator, 'webdriver', {
                        get: () => undefined
                    });
                """)

        # Fake Chrome-specific properties
        await context.add_init_script("""
                    Object.defineProperty(navigator, 'platform', {
                        get: () => 'Win32'
                    });
                """)

        page = await context.new_page()
        await page.goto(rohnert_park_url, wait_until="networkidle")

        frame = page.frame(name="myiFrame")

        await frame.wait_for_selector("tbody")
        event_list = frame.locator("tbody")
        rohnert_park_events = await event_list.locator("tr").all()
        for event in rohnert_park_events:
            parts = await event.locator("td").all()
            first_part = (await parts[0].inner_text()).lower()
            if "city council" in first_part and not "cancel" in first_part and not "closed" in first_part:
                date_string = (await parts[1].inner_text()).split(" - ")

                flock_detected = False
                date = date_string[0]
                time = date_string[1]
                location = "City Hall, Council Chamber - 130 Avram Avenue, Rohnert Park, California"
                title = "Rohnert Park City Council Meeting"
                agenda_url = None

                if not await parts[2].get_attribute("id") and parts[2].locator("a"):
                    agenda_url = "https:" + await parts[2].locator("a").get_attribute("href")

                rohnert_park_meeting = GovernmentMeeting(date, time, location, title, agenda_url, flock_detected)
                events.append(rohnert_park_meeting)

                break

    events.append(santa_rosa_meeting)

    event_strings = []
    for event in events:
        event_strings.append(event.__str__())

    return "\n".join(event_strings)

def grab_square_image():
    url = C.SQUARE_STREAM_URL  # Replace with actual ID
    streams = streamlink.streams(url)
    best_stream_url = streams["best"].url

    cap = cv2.VideoCapture(best_stream_url)
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"{C.IMAGE_FILE_PATH}square.jpg", frame)
        cap.release()
    else:
        cap.release()
        raise Exception

def generate_spam_warning(message):

    return f'Class traitor detected: {message.author.mention}\n'                                                    \
           f'Location: {message.jump_url}\n'                                                                         \
           f'Recommended action: Gulag\n\n'                                                                           \
           f'{ROLES.MODERATOR.mention if ROLES.ADMIN not in message.author.roles else "(omitting ping for test)"}\n'   \
           f'{ROLES.ADMIN    .mention if ROLES.ADMIN not in message.author.roles else "(omitting ping for test)"}'

def tableize(array):

#   Get alignment of each column
    left_alignments = []
    for column in array[-1]:
        try:
            float(column.replace('%', '').replace('$', '').replace(',', ''))
        except ValueError:
            left_alignments.append(True)
        else:
            left_alignments.append(False)

#   Iterate through transposed 2D array to retrieve max length of each column
    max_lengths = []
    for column in zip(*array):
        max_length = 0
        for value in column:
            max_length = max(max_length, len(value))

        max_lengths.append(max_length)

    table = '```'
    first_row = True
    for row in array:
        table += '\n' if not first_row else ''
        for j in range(len(row)):
            left_alignment = True if first_row else left_alignments[j]
            if left_alignment:
                table += row[j] + ' ' * (max_lengths[j] - len(row[j]))
            else:
                table += ' ' * (max_lengths[j] - len(row[j])) + row[j]

            table += ' ' if j != len(row) - 1 else ''

        first_row = False

    table += '```'

    return table

async def create_forum_digest(client, channel_to_post):
    start_date = datetime.datetime.now() - datetime.timedelta(weeks=1)
    threads    = {}

    for channel in C.GUILD.text_channels:

        if channel.category not in C.CATEGORIES.ORGANIZATIONAL:
            continue

        async for thread in channel.archived_threads(limit=None):
            if not (thread.permissions_for(ROLES.DSA_MEMBER).read_messages or thread.permissions_for(ROLES.DSA_DISCORDER).read_messages):
                continue

            messages = 0
            async for message in thread.history(after=start_date, limit=None):
                messages += 1

            threads[thread] = messages


    for thread in C.GUILD.threads:
        if not (thread.permissions_for(ROLES.DSA_MEMBER).read_messages or thread.permissions_for(ROLES.DSA_DISCORDER).read_messages) or thread.category not in C.CATEGORIES.ORGANIZATIONAL:
            continue

        messages = 0
        async for message in thread.history(after=start_date, limit=None):
            messages += 1

        if threads.get(thread):
            threads[thread] += messages
        else:
            threads[thread]  = messages

    response = f"## Weekly Forum Digest\n" \
               f"Here are the most active threads / forum posts you may have missed this week!"

    sorted_threads = sorted(threads.items(), key=lambda x: x[1], reverse=True)

    i = 1
    for thread, count in sorted_threads:
        if count != 0:
            response += f'\n{i}. {thread.mention} - {count} messages'

        if i == 10:
            break

        i += 1

    await channel_to_post.send(response)

async def create_appreciation_digest(client, channel_to_post):

    records = await Airtable.get_appreciation_records()
    if not records:
        return

    users = {}
    for record in records:
        username = record['fields']['Username']

        try:
            user = Configuration.GUILD.get_member_named(username)
            user_appreciations = users.get(user)
            if not user_appreciations:
                user_appreciations = []
                users[user] = user_appreciations

            user_appreciations.append(record['fields']['Appreciation'].replace("\n", " "))

        except Exception as e:
            record['error'] = str(e)
            await Configuration.CHANNELS.BOT_TESTING.send(f"User {username} not taggable for appreciation - left the server? ({e})")

    response = f"## Weekly Appreciation Digest\n" \
               f"Here are the anonymous notes of appreciation members have received this week!"

    for user in users:
        response += f"\n- To {user.mention}:"

        appreciations = users[user]
        if len(appreciations) == 1:
            response += f" \"*{appreciations[0]}*\""
        else:
            for appreciation in appreciations:
                response += f"\n  - \"*{appreciation}*\""

    await channel_to_post.send(response, allowed_mentions=discord.AllowedMentions(users=False, roles=False, everyone=False))

    await Airtable.retire_appreciation_records(records)