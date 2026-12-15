# Standard library
import asyncio
import datetime
import os
import random
import statistics

import requests
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron      import CronTrigger
from collections import defaultdict

# Third party
import numpy as np
import discord
import discord.ext

import ButtonHub
import Configuration
# Local Modules
import Configuration as C
import Airtable
import HelperMethods
import RecruitmentDrive
import Ticket
import Mutables

# Easy Access
from GoogleAPI import GoogleApi
from HelperMethods import is_admin
from Configuration import (DISCORD_API_KEY, CATEGORIES, CHANNELS, ROLES, MEMBERS, MESSAGES, EMOJIS, GUILD_ID, REGEX)
from Models        import Member, Quote, QuoteRequest
import SolidarityAPI

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

intents                 = discord.Intents.default()
intents.message_content = True
intents.members         = True
intents.reactions       = True
intents.dm_reactions    = True
intents.guilds          = True


client    = discord.Client(intents=intents)
tree      = discord.app_commands.CommandTree(client)
scheduler = AsyncIOScheduler()

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
#    ~ Initialization ~
# -------------------------------------------------------------------------------------------------------------------------------------------------------------

@client.event
async def on_ready():
    print(f'{client.user.name} has connected to Discord!')

    await HelperMethods.get_predefined_objects(client)
    await HelperMethods.get_branches(client)

    client.solidarity_api = SolidarityAPI.SolidarityAPI(C.SOLIDARITY_API_KEY)

    client.loop.create_task(Airtable.get_quotes())

    client.add_view(Ticket       .CreateTicketButton  ())
    client.add_view(Ticket       .CloseTicketButton   ())
    client.add_view(SolidarityAPI.VerifyButton        ())
    client.add_view(ButtonHub    .DiscordButtonHub    ())
    client.add_view(ButtonHub    .ActionHub           ())
    client.add_view(ButtonHub    .NominationView      ())
    client.add_view(ButtonHub    .DecideNominationView())
    client.add_view(ButtonHub    .NominationViewMendo      ())
    client.add_view(ButtonHub    .DecideNominationViewMendo())
    client.add_view(ButtonHub    .CloseCommsTicketView     (None))

    if CHANNELS.DSA_CHATTING:
        client.loop.create_task(random_thought(CHANNELS.DSA_CHATTING))

    await CHANNELS.BOT_TESTING.send("Engels Online")

    tags = await Airtable.get_calendar_tags()
    if tags:
        Mutables.calendar_tags = tags
        print(f'Tags Synced: {tags}')

    banned_scope_ids = await Airtable.get_banned_scope_ids()
    if banned_scope_ids:
        Mutables.banned_scope_ids = [int(scope_id) for scope_id in banned_scope_ids]
        print(f'Banned scope IDs Synced: {banned_scope_ids}')

    client.google_api = GoogleApi(C.GOOGLE_CREDENTIAL_JSON)
    print('Google API initialized')

    await client.solidarity_api.get_users()
    await client.solidarity_api.get_events()

    if not scheduler.running:
        scheduler.start()
        scheduler.add_job(HelperMethods.create_forum_digest       , CronTrigger(day_of_week = 'sun',       hour = 9), args=[client, CHANNELS.DSA_BUSINESS])
        scheduler.add_job(client.solidarity_api.get_users         , CronTrigger(hour        = '0,4-23'             )                                      )
        scheduler.add_job(HelperMethods.update_events             , CronTrigger(hour        = '0,4-23', minute = 58), args=[client]                       )
      # scheduler.add_job(HelperMethods.check_election            , CronTrigger(minute      = "*/5"                ), args=[CHANNELS.DSA_CHATTING]        )
        scheduler.add_job(HelperMethods.announce_events           , CronTrigger(hour        = '0,5-23'             ), args=[client]                       )
        scheduler.add_job(HelperMethods.create_appreciation_digest, CronTrigger(day_of_week = 'sat',       hour = 9), args=[client, CHANNELS.DSA_BUSINESS])
        scheduler.add_job(HelperMethods.list_welcomeable_members, CronTrigger(day_of_week = 'mon',       hour = 9), args=[client, CHANNELS.WELCOME_CHANNEL])

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
#    ~ Cron Jobs ~
# -------------------------------------------------------------------------------------------------------------------------------------------------------------

async def random_thought(channel):
    while True:
        delay   = random.randint(C.ENGELS_PONTIFICATE_MIN_DELAY, C.ENGELS_PONTIFICATE_MAX_DELAY)
        await asyncio.sleep(delay)
        message = await channel.send(random.choice(C.PROFOUND_STATEMENTS))

        Mutables.thoughtful_messages.add(message.id)

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
#    ~ Webhooks ~
# -------------------------------------------------------------------------------------------------------------------------------------------------------------

@client.event
async def on_member_join(member):
    embed = discord.Embed(
        title       = "DSA Member Verification",
        description = f"Verifying your DSA membership gives you access to a wealth of channels we use to organize! If you're a member (or once you become one), [click here to verify]({MESSAGES.VERIFY_BUTTON.jump_url})!",
        color       = discord.Color.red(),
        url         = MESSAGES.VERIFY_BUTTON.jump_url
    )

    message = f"Hi {member.mention}, welcome to the {C.CHAPTER_NAME} DSA Discord server! {EMOJIS.ROSE if EMOJIS.ROSE else '🌹'}\n\n" \
              f"Please introduce yourself here!\n" \
              f"What are your name and pronouns? How did you hear about us? What got you interested in socialism? Are you a DSA member? Are you a member of any other organizations (Indivisible, WFP, etc)?\n\n" \
              f"Then check out {CHANNELS.ABOUT.mention} to get acquainted with us and read our rules and select your roles!"

    await CHANNELS.INTRODUCTIONS.send(content=message, embed=embed)

@client.event
async def on_message_delete(message):

    if message.channel == CHANNELS.AUTO_MOD or message.channel == CHANNELS.CALENDAR:
        return

    embed = discord.Embed(
        title       = "Message Deleted",
        description =  message.content or "(attachment only)",
        color       =  discord.Color.red()
    )
    embed.set_author(name=str(message.author), icon_url=message.author.display_avatar.url)
    embed.add_field(name="Channel", value=message.channel.mention)

#   Steering related messages shall be sent to the Steering channel rather than the moderator channel for confidentiality
    if message.channel.category == CATEGORIES.STEERING_COMMITTEE or message.channel.category == CATEGORIES.TICKETS:
        channel = CHANNELS.STEERING_COMMITTEE
    else:
        channel = CHANNELS.AUTO_MOD

    await channel.send(embed=embed)

    if message.attachments:
        files = [await a.to_file() for a in message.attachments]
        await channel.send(files=files)

        close_embed = discord.Embed(
            title = "Message's attachments included above",
            color =  discord.Color.red()
        )

        await channel.send(embed=close_embed)

    if message.embeds:
        await channel.send(embeds=message.embeds)

        close_embed = discord.Embed(
            title = "Message's embeds included above",
            color =  discord.Color.red()
        )

        await channel.send(embed=close_embed)

@client.event
async def on_raw_message_delete(payload: discord.RawMessageDeleteEvent):
    # If cached_message exists, on_message_delete already handled it
    if payload.cached_message:
        return

    if payload.channel_id == CHANNELS.AUTO_MOD.id or payload.channel_id == CHANNELS.CALENDAR.id:
        return

    embed = discord.Embed(
        title       =  "Message Deleted (uncached - cannot get information)",
        description = f"Message ID: `{payload.message_id}`",
        color       =   discord.Color.orange()
    )
    embed.add_field(name="Channel", value=f"<#{payload.channel_id}>")

    await CHANNELS.AUTO_MOD.send(embed=embed)

@client.event
async def on_raw_reaction_add(payload):

    emoji = payload.emoji
    user  = payload.member

    if user.bot:
        return

    if str(emoji) == '💬':
        channel = await C.GUILD.fetch_channel(payload.channel_id)
        message = await channel.fetch_message(payload.message_id)

        if message.content and not message.author.bot:

            if any(quote.message_id == message.id for quote in Mutables.quote_cache.values()):
                return

            await message.add_reaction("💬")

            quote = Airtable.upload_quote(message.content, message.author.id, message.id, message.jump_url)
            quote_number = int(quote['fields']['Number'])

            Mutables.quote_cache[quote_number] = Quote(message.content, quote_number, int(message.author.id), message.jump_url, quote['id'], message.id)
            print(f"Added quote {quote['fields']['Number']} to cache ({message.id})")

            await channel.send(f"Quote #{quote['fields']['Number']} has been added by {user.mention}: [({message.id})]({message.jump_url})")

    if MESSAGES.COMMITTEE_SIGNUP is not None and payload.message_id == MESSAGES.COMMITTEE_SIGNUP.id:
    #   Committee Reaction
        print(f'{user.name} has reacted to the Committee signup message with {emoji}')

        chosenCommittee = None
        currentRoles    = []
        for role in user.roles:
            currentRoles.append(role.name)

        for committee in C.COMMITTEES:
            if committee.emoji == str(emoji):
                if committee.role in currentRoles or user.name in committee.requested_members:
                #   Duplicate request - ignore
                    print(f'{user.name} has sent a duplicate request. Ignoring')
                    return

                chosenCommittee = committee
                committee.requested_members.append(user.name)
                break

        if chosenCommittee:
            await CHANNELS.AUTO_MOD.send(f'{user.mention} has issued a request to join the {chosenCommittee.name} Committee {emoji}!')
        else:
            print(f'Removing extraneous react: {emoji}')
            await MESSAGES.COMMITTEE_SIGNUP.remove_reaction(emoji, user)

        return

    if MESSAGES.ROLE_SIGNUP is not None and payload.message_id == MESSAGES.ROLE_SIGNUP.id:
    #   Role Reaction
        print(f'{user.name} has reacted to the Role selection message with {emoji}')

        social_roles = C.SOCIAL_ROLES

        role_chosen = social_roles[str(emoji)]
        if not role_chosen:
            await MESSAGES.ROLE_SIGNUP.remove_reaction(emoji, user)
            return

        dsa_member = False
        for role in user.roles:
            if role.name == 'DSA Member':
                dsa_member = True
                break

        if not dsa_member:
            return

        if role_chosen:
            for role in social_roles:
                if role != str(emoji):
                    await MESSAGES.ROLE_SIGNUP.remove_reaction(role, user)

            role_to_add = C.GUILD.get_role(social_roles[str(emoji)])

            await user.add_roles(role_to_add)

        return

    return

@client.event
async def on_raw_reaction_remove(payload):

    user = C.GUILD.get_member(payload.user_id)
    if user is None:
        user = await C.GUILD.fetch_member(payload.user_id)
    emoji = payload.emoji

    if MESSAGES.ROLE_SIGNUP is not None and payload.message_id == MESSAGES.ROLE_SIGNUP.id:
    #   Role Reaction
        print(f'{user.name} has unreacted to the Role selection message with {emoji}')

        role_id = C.SOCIAL_ROLES[str(emoji)]
        if role_id:
            role = C.GUILD.get_role(role_id)
            await user.remove_roles(role)

    return

# Automatically follows all users to a thread. Note: may not work - we may need to make a post and edit pings into it, rather than use no_ping
@client.event
async def on_thread_create(thread):
    no_ping = discord.AllowedMentions(users=False, roles=False, everyone=False)

    if thread.parent.topic and "motion" in thread.parent.topic and "Meta" not in thread.name:
        new_name = f"Direct Response by {thread.owner.display_name}"[:100]
        await thread.edit(name=new_name, slowmode_delay=900)

    await asyncio.sleep(3)
    if thread.parent == CHANNELS.PERSONAL_REQUESTS:
        message = await thread.send(f'Engels is ensuring this thread is visible to everyone: \n\n'
                                    f'{ROLES.DSA_MEMBER.mention}\n'
                                    f'{ROLES.CURIOUS   .mention}\n'
                                    f'{ROLES.COMRADE   .mention}', allowed_mentions=no_ping)
        await asyncio.sleep(3)
        await message.delete()

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
#    ~ Slash Commands ~
# -------------------------------------------------------------------------------------------------------------------------------------------------------------

@tree.command(name="sync_commands", description="Syncs commands to the server", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    await tree.sync(guild=discord.Object(id=GUILD_ID))
    await interaction.response.send_message('Commands Synced!') # type: ignore

@tree.command(name="sync_calendar_tags", description="Sync calendar tags to Engels. Note: You still need to update the javascript on events page", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    tags = await Airtable.get_calendar_tags()
    if tags:
        Mutables.calendar_tags = tags
        await interaction.response.send_message(f'Tags Synced: {tags}')  # type: ignore
    else:
        await interaction.response.send_message('No tags found. Consider checking your Airtable Configuration.')  # type: ignore

@tree.command(name="sync_events", description="Syncs all events from Solidarity Tech to Google Calendar", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not ROLES.CALENDAR_ADMIN in interaction.user.roles:
        if not is_admin(interaction.user.roles):
            await interaction.response.send_message('sorry boss, admin only') # type: ignore
            return

    await interaction.response.defer()  # type: ignore

    diagnostics = await HelperMethods.update_events(client)

    await interaction.followup.send(diagnostics)

@tree.command(name="summon_rules", description="Summons the rules as defined in Configuration, in the given channel", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    response_chunks = HelperMethods.prepare_response(Configuration.RULES)

    channel = await client.fetch_channel(int(channel_id))

    for response in response_chunks:
        message = await channel.send(response)

    await interaction.response.send_message(f'Rules summoned at at: {message.jump_url}')  # type: ignore

@tree.command(name="list_welcomeable_members", description="Lists the number of users that need to be welcomed", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    channel = await client.fetch_channel(int(channel_id))

    await HelperMethods.list_welcomeable_members(client, channel)

@tree.command(name="call_vote", description="Calls a vote with the input question", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, question: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    poll = discord.Poll(
        question=question,
        duration=datetime.timedelta(hours=1),  # Sets how long the poll is active
        multiple=False  # True lets users pick multiple choices
    )
    poll.add_answer(text="Yes", emoji="✅")
    poll.add_answer(text="No", emoji="❌")
    poll.add_answer(text="Abstain", emoji="〰️")

    await interaction.response.send_message(poll=poll)  # type: ignore

@tree.command(name="spawn_nomination_post", description="Spawns a nomination post for convention", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    try:
        embed = discord.Embed(
            title       = "Nomination Process",
            description = "We will be voting on 2027's Steering Committee at Convention on January 30th! You may nominate any member, including yourself, for any position. Should they accept, their candidacy will be announced here - you may thread the post to discuss if you'd like! In addition to this channel, all accepted nomination can be [tracked at a glance here](https://airtable.com/appU8994pqzpcf6eK/shrTgmkPR7BP5GSAm).\n\nIf you would like to nominate someone, please use the button below. All valid positions will be visible in the popup window.",
            color       = discord.Color.red()
        )

        channel = await client.fetch_channel(int(channel_id))
        message = await channel.send(embed=embed, view=ButtonHub.NominationView())
        await interaction.response.send_message(f'Nomination System at: {message.jump_url}') # type: ignore

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk, prolly add a proper channel ID ({e})') # type: ignore

@tree.command(name="spawn_nomination_post_mendo", description="Spawns a nomination post for mendo convention", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    try:
        embed = discord.Embed(
            title       = "Nomination Process",
            description = "You may nominate any Mendo-Lake member, including yourself, for any position. Should they accept, their candidacy will be announced here - you may thread the post to discuss if you'd like! In addition to this channel, all accepted nomination can be [tracked at a glance here](https://airtable.com/appU8994pqzpcf6eK/shrTgmkPR7BP5GSAm).\n\nIf you would like to nominate someone, please use the button below. All valid positions will be visible in the popup window.",
            color       = discord.Color.green()
        )

        channel = await client.fetch_channel(int(channel_id))
        message = await channel.send(embed=embed, view=ButtonHub.NominationViewMendo())
        await interaction.response.send_message(f'Nomination System at: {message.jump_url}') # type: ignore

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk, prolly add a proper channel ID ({e})') # type: ignore

async def event_autocomplete(interaction: discord.Interaction, entry: str):
    data    = interaction.data

    events = interaction.client.solidarity_api.quickdraw_events.keys() if data['name'] == 'ping_event_attendees' else interaction.client.solidarity_api.quickdraw_vague_events.keys()

    matches = [event for event in events if entry.lower() in event.lower()]
    matches = matches[:10]

    return [
        discord.app_commands.Choice(name=event, value=event) for event in matches
    ]

@tree.command(name="ping_event_attendees", description="Makes Engels ping all attendees of an event session (if username is in soltech)", guild=discord.Object(id=GUILD_ID))
@discord.app_commands.autocomplete(event=event_autocomplete)
async def slash_command(interaction: discord.Interaction, event: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    event = interaction.client.solidarity_api.quickdraw_events[event]

    rsvp_list = await interaction.client.solidarity_api.get_event_rsvp_list(event.id)

    discord_users = []
    unable_to_tag = []
    for user in rsvp_list:
        user_details = user['user_details']
        discord_user = None
        if user_details.get('custom_user_properties') and     user_details['custom_user_properties'].get('discord-handle'):
            discord_user = interaction.guild.get_member_named(user_details['custom_user_properties']    ['discord-handle'])
        if discord_user:
            discord_users.append(discord_user.mention)
        else:
            unable_to_tag.append(f"{user_details.get('first_name')} {user_details.get('last_name')}")


    await interaction.channel.send(f"{event.dated_title} RSVPs: {', '.join(discord_users)}")

    if unable_to_tag:
        await interaction.response.send_message(
            content   = f"Unable to tag the following comrades: {', '.join(unable_to_tag)}",
            ephemeral = True)
    else:
        return

@tree.command(name="delete_event_lineup", description="Deletes all event session under the selected name", guild=discord.Object(id=GUILD_ID))
@discord.app_commands.autocomplete(event_name=event_autocomplete)
async def slash_command(interaction: discord.Interaction, event_name: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    deleted_events  = []
    failed_deletion = []
    for event_id in interaction.client.solidarity_api.cached_events:
        event = interaction.client.solidarity_api.cached_events[event_id]

        if event.vague_title == event_name:
            response = await interaction.client.solidarity_api.delete_event_session(event_id)
            if response and response.ok:
                deleted_events .append(event_id)
            else:
                failed_deletion.append(event_id)

    failure_clause = "" if not failed_deletion else f"\nFailed to delete the following event sessions: {', '.join(failed_deletion)}"
    await interaction.response.send_message(f"Successfully deleted the following event sessions: {', '.join(deleted_events)}{failure_clause}\nIf you want them off the calendar, you still need to sync.")

@tree.command(name="summon_forum_digest", description="Summons a forum digest ranking threads and forum posts", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    await interaction.response.defer()  # type: ignore

    await HelperMethods.create_forum_digest     (client, interaction.channel)
    await interaction  .delete_original_response(                           )

@tree.command(name="summon_appreciation_digest", description="Summons an appreciation digest detailing latest submissinos", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    await interaction.response.defer()  # type: ignore

    await HelperMethods.create_appreciation_digest(client, interaction.channel)
    await interaction  .delete_original_response  (                           )

@tree.command(name="remind_nominees", description="Pings all nominee channels, reminding the nominee", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    await interaction.response.defer()  # type: ignore

    nominees = 0

    for channel in interaction.guild.channels:
        if channel.category and "NOMINATIONS" in channel.category.name:
            async for message in channel.history(limit=1, oldest_first=True):
                nominee = message.mentions[0]

            await channel.send(f"Hello {nominee.mention}, this is an automated ping to remind you of your open nomination. If you are still deciding then no worries!")
            nominees += 1

    await interaction.followup.send(f"Update pings sent to {nominees} nominees!")

@tree.command(name="create_candidate_forums", description="Creates a set of forums for each race. Use only once", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    await interaction.response.defer()  # type: ignore

    candidates = await Airtable.get_filtered_records(C.AIRTABLE_NOMINATION_TABLE_ID, {'Status': 'Accepted'})

    race_map = defaultdict(dict)
    for candidate in candidates:
        fields = candidate['fields']
        username = fields['Username']
        race     = fields['Position']

        user = interaction.guild.get_member_named(username)

        candidate_map = race_map[race]
        candidate_map[user] = fields

    total_races      = 0
    total_candidates = 0

    for race in race_map:
        forum = await CATEGORIES.LEADERSHIP_RACES.create_forum(
            name=race,
            reason="Engels automation",
            topic="where does this show up?",
            slowmode_delay=21600
        )

        candidate_map = race_map[race]
        for candidate in candidate_map:

            fields = candidate_map[candidate]

            if not fields.get('Story'):
                thread, _ = await forum.create_thread(
                    name=fields['Member'],  # CHANGE TO Name WHEN LIVE
                    content=f"**Candidate**: {fields['Member']}\n"
                            f"**Position**: {race}\n"
                            f"*Candidate did not answer the questionnaire, so further information is not available.*\n\n"
                            f"**RULES**: You may post *one* positive motivation for this candidate if you please. Do not Direct Response others, and do not criticize other candidates. Do not leave negative reactions (positive reactions welcome!). If you have questions, prepare them for convention where you will be able to ask the candidates!\n\n"
                            f"*Note*: This post will be locked until voting begins. After convention, post away!",
                    slowmode_delay=21600,
                )

                await thread.edit(locked=True)

                total_candidates += 1
                continue

            photo_url = fields['Photo'][0]['url'     ]
            file_name = fields['Photo'][0]['filename']
            photo_response = requests.get(photo_url)

            with open(file_name, "wb") as file:
                file.write(photo_response.content)

            thread, _ = await forum.create_thread(
                name=fields['Member'], # CHANGE TO Name WHEN LIVE
                content=f"**Candidate**: {fields['Member']}\n"
                        f"**Position**: {race}\n"
                        f"**Caucus**: {fields['True Caucus']}\n"
                        f"**Pronouns**: {fields['Pronouns'][0]}\n\n"
                        f"**RULES**: You may post *one* positive motivation for this candidate if you please. Do not Direct Response others, and do not criticize other candidates. Do not leave negative reactions (positive reactions welcome!). If you have questions, prepare them for convention where you will be able to ask the candidates!\n\n"
                        f"*Note*: This post will be locked until voting begins. After convention, post away!",
                slowmode_delay=21600,
                file=discord.File(file_name)
            )

            os.remove(file_name)

            questionnaire = f"## {race} Questionnaire - Answered by {fields['Member']} ({candidate.mention})"
            for field in C.CANDIDATE_QUESTIONNAIRE_FIELDS:
                questionnaire += f"\n### {C.CANDIDATE_QUESTIONNAIRE_FIELDS[field]}\n{fields[field][0]}"

            post_chunks = HelperMethods.prepare_response(questionnaire)

            for post in post_chunks:
                await thread.send(post, allowed_mentions=discord.AllowedMentions.none())

            await thread.edit(locked=True)

            total_candidates += 1

        total_races += 1

    await interaction.followup.send(f"Created {total_races} Race Forums for {total_candidates} Candidates")

@tree.command(name="simulate_user_join", description="Simulates the joining of a new discord user for testing", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message('sorry boss, admin only') # type: ignore
        return

    embed = discord.Embed(
        title       = "DSA Member Verification",
        description = f"Verifying your DSA membership gives you access to a wealth of channels we use to organize! If you're a member (or once you become one), [click here to verify]({MESSAGES.VERIFY_BUTTON.jump_url})!",
        color       = discord.Color.red(),
        url         = MESSAGES.VERIFY_BUTTON.jump_url
    )

    message = f"Hi {interaction.user.mention}, welcome to the {C.CHAPTER_NAME} DSA Discord server! {EMOJIS.ROSE if EMOJIS.ROSE else '🌹'}\n\n" \
              f"Please introduce yourself here!\n"                                                      \
              f"What are your name and pronouns? How did you hear about us? What got you interested in socialism? Are you a DSA member? Are you a member of any other organizations (Indivisible, WFP, etc)?\n\n" \
              f"Then check out {CHANNELS.ABOUT.mention} to get acquainted with us and {CHANNELS.RULES_AND_ROLES.mention} to read our rules and select your roles!"

    await CHANNELS.BOT_TESTING.send(content=message, embed=embed)
    await interaction.response.send_message(
        content   = f"User join simulated in {CHANNELS.BOT_TESTING}",
        ephemeral = True)

@tree.command(name="get_channel_leaderboard", description="Gets statistics on channels. Don't spam this", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, months: int):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    if months > 12 or months < 1:
        await interaction.response.send_message("Please choose a number of months from 1-12") # type: ignore
        return

    await interaction.response.defer() # type: ignore

    start_date = datetime.datetime.now() - datetime.timedelta(days=months * 31)
    channels   = {}

    for channel in C.GUILD.text_channels:

        if channel.category == CATEGORIES.ARCHIVED:
            continue

        messages = 0
        async for message in channel.history(after=start_date, limit=None):
            messages += 1

        channels[channel] = messages

        thread_messages = 0
        async for thread in channel.archived_threads(limit=None):
            async for message in thread.history(after=start_date, limit=None):
                thread_messages += 1

        channels[channel] += thread_messages

    for thread in C.GUILD.threads:
        channel = thread.parent

        if channel.category == CATEGORIES.ARCHIVED:
            continue

        messages = 0
        async for message in thread.history(after=start_date, limit=None):
            messages += 1

        if channels.get(channel):
            channels[channel] += messages
        else:
            channels[channel] = messages

    response = f"## Channels ranked by number of messages (past {months} months)\n"

    sorted_channels = sorted(channels.items(), key=lambda x: x[1], reverse=True)
    i = 1
    for channel, count in sorted_channels:
        response += f'{i}. {channel.mention}: {count}\n'
        i += 1

    response_chunks = HelperMethods.prepare_response(response)

    for response in response_chunks:
        await CHANNELS.BOT_TESTING.send(response)

    await interaction.followup.send(f'Analytics have been sent to {CHANNELS.BOT_TESTING.mention}. Users will only be able to see channel names of those '
                                    f'they have access to - feel free to forward wherever.')

@tree.command(name="spawn_ticket_system", description="Spawns a ticket requesting system in the channel input", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    try:
        embed = discord.Embed(
            title       = "Steering Committee Ticket System",
            description = C.STEERING_TICKET_DESCRIPTION,
            color       = discord.Color.blue()
        )

        channel = await client.fetch_channel(int(channel_id))
        message = await channel.send(embed=embed, view=Ticket.CreateTicketButton())
        await interaction.response.send_message(f'Ticket System generated at: {message.jump_url}') # type: ignore

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk, prolly add a proper channel ID ({e})') # type: ignore

@tree.command(name="spawn_verify_system", description="Spawns the verification system in the channel input", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    try:
        embed = discord.Embed(
            title       = "DSA Member Verification",
            description = 'Verifying your DSA membership gives you access to a wealth of channels we use to organize!',
            color       = discord.Color.red()
        )

        channel = await client.fetch_channel(int(channel_id))
        message = await channel.send(embed=embed, view=SolidarityAPI.VerifyButton())
        await interaction.response.send_message(f'Verification system generated at: {message.jump_url}') # type: ignore

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk, prolly add a proper channel ID ({e})') # type: ignore

@tree.command(name="spawn_role_hub", description="Spawns the role hub in the channel input", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    try:
        embed = discord.Embed(
            title       = "Personal Channel Management",
            description = 'Use this hub to manage your experience. Do you JUST want to work on the Joanna Campaign? Are you JUST here for flock? Try using the "Focus" button, which will hide all non-critical channels!',
            color       = discord.Color.dark_blue()
        )

        channel = await client.fetch_channel(int(channel_id))
        message = await channel.send(embed=embed, view=ButtonHub.DiscordButtonHub())
        await interaction.response.send_message(f'Channel management system generated at: {message.jump_url}') # type: ignore

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk, prolly add a proper channel ID ({e})') # type: ignore

@tree.command(name="spawn_action_hub", description="Spawns the action hub in the channel input", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, channel_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    try:
        embed = discord.Embed(
            title       = "Action Hub",
            description = "Use this hub to perform actions. If you click a button and don't see anything happen, scroll down! There will be a message waiting for you below.",
            color       = discord.Color.blue()
        )

        channel = await client.fetch_channel(int(channel_id))
        message = await channel.send(embed=embed, view=ButtonHub.ActionHub())
        await interaction.response.send_message(f'Action hub generated at: {message.jump_url}') # type: ignore

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk, prolly add a proper channel ID ({e})') # type: ignore

@tree.command(name="replicate_role", description="Finds all members with input role and adds new role to them", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, existing_role_id: str, new_role_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    await interaction.response.defer()  # type: ignore

    try:
        roles = await interaction.guild.fetch_roles()

        existing_role = discord.utils.get(roles, id=int(existing_role_id))
        new_role      = discord.utils.get(roles, id=int(new_role_id))

        members_processed = 0
        async for member in interaction.guild.fetch_members(limit=None):
            if existing_role in member.roles:
                await member.add_roles(new_role)
                members_processed += 1

        await interaction.followup.send(f'Role {new_role.name} added to {members_processed} users!')

    except Exception as e:
        await interaction.followup.send_message(f'shit borked idk, prolly add a proper role ID ({e})') # type: ignore

@tree.command(name="quorum_check", description="Tallies the number of voting members in #DSA Member Voice", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    channel_members = CHANNELS.DSA_VOICE.members
    voting_members = 0
    for member in channel_members:
        if ROLES.DSA_MEMBER in member.roles:
            voting_members += 1

    await interaction.response.send_message(f"There are {voting_members} voting members in {CHANNELS.DSA_VOICE.mention}.")

@tree.command(name="sync_airtable", description="Updates the members airtable with current information", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    await interaction.response.defer() # type: ignore

    try:
        members = {}

        server = interaction.guild
        for member in server.members:
            members[member.name] = Member(member)

        await asyncio.to_thread(Airtable.update_members_table, members)

        await interaction.followup.send('Airtable synced!')

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk ({e})') # type: ignore

@tree.command(name="sus", description="when something is sus", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    await interaction.response.send_message(file=discord.File(Configuration.FILES_FILE_PATH + "Sus.mp3"))

@tree.command(name="sync_airtable_analytics", description="Heavy data crunching. Don't spam this", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    await interaction.response.defer() # type: ignore

    try:
        members = {}

        for member in C.GUILD.members:
            members[member.name] = Member(member)

        last_month = datetime.datetime.now() - datetime.timedelta(days=31)
        total_messages = 0
        for channel in C.GUILD.text_channels:
            async for message in channel.history(after=last_month, limit=None):
                member = members.get(message.author.name)
                if member:
                    member.message_count += 1

                total_messages += 1

            async for thread in channel.archived_threads(limit=None):
                async for message in thread.history(after=last_month, limit=None):
                    member = members.get(message.author.name)
                    if member:
                        member.message_count += 1

                    total_messages += 1

        for thread in C.GUILD.threads:
            async for message in thread.history(after=last_month, limit=None):
                member = members.get(message.author.name)
                if member:
                    member.message_count += 1

                total_messages += 1

        counts = []
        for member in members:
            member_object = members[member]

            if member_object.message_count > 0:
                counts.append(member_object.message_count)

        median = statistics.median(counts)
        q1, q3 = np.percentile(counts, [25, 75])

        print(f'q1 = {q1} and q3 = {q3}')

        for member in members:
            member_object = members[member]
            message_count = member_object.message_count

            relative_activity_level = None

            if message_count < q1:
                relative_activity_level = 'Low'
            elif message_count < q3:
                relative_activity_level = 'Average'
            else:
                relative_activity_level = 'High'

            member_object.relative_activity_level = relative_activity_level

            activity_level = None

            if message_count == 0:
                activity_level = 'Missing'
            elif message_count < 100:
                activity_level = 'Low'
            elif message_count < 500:
                activity_level = 'Medium'
            else:
                activity_level = 'High'

            member_object.activity_level = activity_level

        Airtable.update_members_table(members)

        await interaction.followup.send('Analytics synced to airtable O_O')

    except Exception as e:
        await interaction.response.send_message(f'shit borked idk ({e})') # type: ignore

@tree.command(name="forumize_category", description="Will convert an entire category into forums. Enter ID of category and name of forum", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, id: str, name: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    category = C.GUILD.get_channel(int(id))

    for channel in category.text_channels:
        if channel.topic is None:
            await interaction.response.send_message(f"Please add a topic for all channels in the category ({channel.mention})") # type: ignore
            return

    await interaction.response.defer() # type: ignore

    forum    = await C.GUILD.create_forum(name=name, category=category)
    no_ping  = discord.AllowedMentions(users=False, roles=False, everyone=False)

    try:

        for channel in category.text_channels:
            messages = []

            async for message in channel.history(limit=None):
                member = message.author.display_name
                urls   = []
                for attachment in message.attachments:
                    urls.append(attachment.url)

                message_to_send = f'**{member}**: {message.content}'

                if urls:
                    message_to_send += '\n\n' + '\n'.join(urls)

                messages.append(message_to_send)

            thread, _ = await forum.create_thread(name=channel.name.replace('-', ' ').title(), content=channel.topic)

            message_to_send = ''
            for message in reversed(messages):
                if len(message) + len(message_to_send) > 1998:
                    if len(message_to_send) > 2000:
                        await thread.send(message_to_send[:2000 ], allowed_mentions=no_ping)
                        await thread.send(message_to_send[ 2000:], allowed_mentions=no_ping)
                    else:
                        await thread.send(message_to_send        , allowed_mentions=no_ping)
                    message_to_send = message
                else:
                    message_to_send += f'\n\n{message}'

        #   Catch and send the last message if there is one
            if message_to_send:
                if len(message_to_send) > 2000:
                    await thread.send(message_to_send[:2000], allowed_mentions=no_ping)
                    await thread.send(message_to_send[2000:], allowed_mentions=no_ping)
                else:
                    await thread.send(message_to_send, allowed_mentions=no_ping)

        await interaction.followup.send(f"Category forumized: {forum.mention}")

    except Exception as e:
        await interaction.followup.send(f'shit borked idk ({e})') # type: ignore

@tree.command(name="copy_forum_post", description="Copies a forum post to a forum. Enter post ID and then Forum ID", guild=discord.Object(id=GUILD_ID))
async def slash_command(interaction: discord.Interaction, post_id: str, destination_id: str):
    if not is_admin(interaction.user.roles):
        await interaction.response.send_message("sorry boss, that's for admins only") # type: ignore
        return

    post = await C.GUILD.fetch_channel(int(post_id))
    forum = C.GUILD.get_channel(int(destination_id))

    await interaction.response.defer() # type: ignore

    messages = []

    no_ping = discord.AllowedMentions(users=False, roles=False, everyone=False)

    try:

        async for message in post.history(limit=None):
            member = message.author.display_name
            urls   = []
            for attachment in message.attachments:
                urls.append(attachment.url)

            message_to_send = f'**{member}**: {message.content}'

            if urls:
                message_to_send += '\n\n' + '\n'.join(urls)

            messages.append(message_to_send)

        thread, _ = await forum.create_thread(name=post.name, content=f"Archived version of {post.name}")

        message_to_send = ''
        for message in reversed(messages):
            if len(message) + len(message_to_send) > 1998:
                if len(message_to_send) > 2000:
                    await thread.send(message_to_send[:2000 ], allowed_mentions=no_ping)
                    await thread.send(message_to_send[ 2000:], allowed_mentions=no_ping)
                else:
                    await thread.send(message_to_send        , allowed_mentions=no_ping)
                message_to_send = message
            else:
                message_to_send += f'\n\n{message}'

    #   Catch and send the last message if there is one
        if message_to_send:
            if len(message_to_send) > 2000:
                await thread.send(message_to_send[:2000], allowed_mentions=no_ping)
                await thread.send(message_to_send[2000:], allowed_mentions=no_ping)
            else:
                await thread.send(message_to_send, allowed_mentions=no_ping)

        await interaction.followup.send(f"Post moved: {thread.mention}")

    except Exception as e:
        await interaction.followup.send(f'shit borked idk ({e})') # type: ignore

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
#    ~ Message Interactions ~
# -------------------------------------------------------------------------------------------------------------------------------------------------------------

@client.event
async def on_message(message):

    server = message.guild

    if message.author.id == client.user.id or server is None or server != C.GUILD:
        return

    admin = is_admin(message.author.roles)

    text     = message.content.lower()
    raw_text = message.content

#   We get scam spam all the time. This alerts moderators so they can ban immediately
    spam_score = 0
    for spam_trigger in C.SPAM_TRIGGERS:
        if spam_trigger in text:
            spam_score = spam_score + 1

    if spam_score >= 3:
        await message.add_reaction('🤨')
        await CHANNELS.AUTO_MOD.send(HelperMethods.generate_spam_warning(message))
        return

    if len(text) >= 6 and text[:6] == 'engels':
        response = await HelperMethods.acquire_wisdom(text)

        if response:
            await message.channel.send(response)
            return

    if '.quote' in text and message.channel in CHANNELS.QUOTE_PERMITTED:

        quote_request = QuoteRequest(text)

        if not quote_request.valid:
            await message.channel.send('idk what you mean dawg')
            return

        quote_number = quote_request.number
        if quote_request.delete:
            if not admin:
                await message.channel.send("sorry boss, that's for admins only")  # type: ignore
                return

            if quote_number in Mutables.quote_cache:
                try:
                    Airtable.delete_quote(Mutables.quote_cache[quote_number])
                    await message.channel.send(f'Quote #{quote_number} deleted')

                except Exception as error:
                    await message.channel.send(f'Unable to delete quote ({error})')

                return

            if quote_number:
                await message.channel.send(f'quote #{quote_number} does not exist')

            else:
                await message.channel.send(f'give me a number numbnuts')

            return

        if quote_number:
            quote = Mutables.quote_cache.get(quote_number)
            if not quote:
                await message.channel.send(f'quote #{quote_number} does not exist')
                return
        else:
            if len(Mutables.quote_cache) == 0:
                await message.channel.send('there *are* no quotes!!!')
                return

            quote = random.choice(list(Mutables.quote_cache.values()))

        embed = discord.Embed(
            title       = f"Quote #{quote.number}",
            description = f'{quote.text}\n'
                          f'• <@!{quote.user_id}> [(See Message)]({quote.jump_url})',
            color       = MEMBERS.ENGELS_BOT.color
        )

        await message.channel.send(embed=embed)
        return

    if 'flockwatch' in text:
        meetings = await HelperMethods.compile_meeting_message()
        await message.channel.send(meetings)

#   Grabs a realtime photo of Old Courthouse Square using the livestream (currently broken due to youtube changing URL functionality)
    if ('city square' in text or 'courthouse square' in text or text == 'square' or 'santa rosa square' in text) and len(text) < 30:

        try:
            await asyncio.to_thread(HelperMethods.grab_square_image)

        except Exception as error:
            await message.channel.send(f'stream pull is borked sorry ({error})')
            return

        now  = datetime.datetime.now()
        time = now.strftime("%I:%M%p").lower()

        await message.channel.send(content=f"Santa Rosa Courthouse Square on {now.strftime('%B')} {now.day}, {now.year} ~ {time}", file=discord.File(f'{C.IMAGE_FILE_PATH}square.jpg'))

    if message.reference is not None and message.reference.message_id in Mutables.thoughtful_messages:
        await message.reply(random.choice(C.ENGELS_DISSENT_MEMES))
        Mutables.thoughtful_messages.remove(message.reference.message_id)
        return

    if 'engels choose a random person to ban' in text:
        if message.author == MEMBERS.CALVIN:
            await message.channel.send('i already chose you unc')
        else:
            await message.channel.send(MEMBERS.CALVIN.mention)

    if   'ROSA' in raw_text:
        await message.add_reaction(EMOJIS.ROSA_AGGRO)
    elif 'rosa' in text and not ('santa rosa' in text or 'santarosa' in text):
        await message.add_reaction(EMOJIS.ROSA)

    if text == 'scoreboard' or text == 'leaderboard' :

        results = RecruitmentDrive.Recruitment_Drive_Processor()

        if results.errors:
            await message.channel.send(f'sorry boss the gig is up ({results.errors})')
            return

        content = f'## ➕ Member Increase Leaderboard\n'                          \
                  f'{HelperMethods.tableize(results.absolute_increase_array)}\n'   \
                  f'## 📈 Percent Increase Leaderboard\n'                           \
                  f'{HelperMethods.tableize(results.relative_increase_array)}\n­'

        sonoma_embed = discord.Embed(title=f'{C.CHAPTER_NAME} {EMOJIS.CHAPTER_LOGO}', color=0xff0000)
        sonoma_embed.add_field(name='Member Increase' , value=str(results.chapter_absolute_increase), inline=True)
        sonoma_embed.add_field(name='Percent Increase', value=str(results.chapter_relative_increase), inline=True)

        await message.channel.send(content=content, embed=sonoma_embed)
        return

    if text == 'election results':
        results = await HelperMethods.get_election_results()
        await message.channel.send(results)

    if 'capacity meme' in text:
        await message.channel.send(file=discord.File(random.choice(C.CAPACITY_MEMES)))

    if text == 'gulag':
        await message.channel.send(random.choice(C.GULAG_MEMES))

    if 'zohran bad' in text:
        await message.channel.send(file=discord.File(random.choice(C.ZOHRAN_BAD_MEMES)))

    if 'sonoma' in text and 'christi' in text:
        await message.channel.send(file=discord.File(random.choice(C.SONOMA_CHRISTI_MEMES)))

    if 'sonoma' in text and 'georgia' in text:
        await message.channel.send(file=discord.File(random.choice(C.SONOMA_GEORGIA_MEMES)))

    if 'wtf engels'  in text or 'shut up engels' in text or 'stfu engels' in text or 'fuck you engels' in text or 'watch yourself engels' in text or \
       'engels cmon' in text or ('fuck' in text and 'engels' in text) or ('pig' in text and 'engels' in text):
        if message.author == MEMBERS.CALVIN:
            await message.channel.send('okay unc')
        else:
            await message.channel.send(random.choice(C.ENGELS_DISSENT_MEMES))

    if 'just do a revolution' in text or 'just seize the means of production' in text:
        await message.channel.send('https://tenor.com/view/drake-gif-25177956')

    if 'i love dems' in text or 'i love democrats' in text or 'we love the dems' in text:
        await message.channel.send('https://tenor.com/view/stop-it-get-some-help-gif-15058124')

    if REGEX.AI_CHECK.search(text) and REGEX.ART_CHECK.search(text) and not Mutables.cooldown:
        asyncio.create_task(HelperMethods.start_cooldown())
        await message.channel.send('https://tenor.com/view/ah-shit-here-we-go-again-ah-shit-cj-gta-gta-san-andreas-gif-13933485')

    if REGEX.SIX_SEVEN_CHECK.search(text):
        await message.channel.send('https://tenor.com/view/cat-67-scp-67-funyuns-funny-gif-75413186200073602')

    if 'read theory' in text:
        await message.channel.send(random.choice(C.SLEEPY_MEMES))

    if text == 'stalinism':
        await message.add_reaction('👻')

    if 'clanker' in text:
        await message.add_reaction('😔')

    if 'engels' in text:
        await message.add_reaction('😛')

    if 'avakian' in text:
        await message.channel.send(file=discord.File(f'{C.IMAGE_FILE_PATH}avakian_meme.jpg'))


client.run(DISCORD_API_KEY)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

