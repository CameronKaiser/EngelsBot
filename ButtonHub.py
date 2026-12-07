import discord
import asyncio

import Airtable
import Configuration
from Configuration import CHANNELS, MEMBERS, ROLES, MESSAGES, EMOJIS, BRANCHES, FORUMTAGS, STEERING_EMAIL, STEERING_POSITIONS, MENDO_POSITIONS, CATEGORIES
from Ticket import TicketModal


class DiscordButtonHub(discord.ui.View):
    def __init__(self):
        #   We have to initialize the button and add the emoji after in the constructor otherwise it seems to initialize asychronously which means it
        #   happens before the EMOJIS class is hydrated, meaning it tries to inject an int, which fails. Time travel I guess, I don't know
        super().__init__(timeout=None)
        button = self.remove
    #   button.emoji = EMOJIS.ROSA or '✔️'

    async def interaction_check(self, interaction: discord.Interaction) -> bool:

        if ROLES.DSA_MEMBER not in interaction.user.roles:
            await interaction.response.send_message("This interaction is for DSA Members only.", ephemeral=True)
            return False

        return True

    @discord.ui.button(emoji="🔄", row=0, label="Reset all channels to defaults \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.blurple, custom_id='reset_roles_button')
    async def remove(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.user.remove_roles(ROLES.SOCIALITE, ROLES.PUNDIT, ROLES.JOANNA_CAMPAIGNER, ROLES.ANTIFLOCKER, ROLES.ARCHIVIST)
        await interaction.user.add_roles(ROLES.DSA_DISCORDER)
        await interaction.response.send_message(f'All roles and channels have been reset to their defaults.', ephemeral=True)

    @discord.ui.button(emoji="🙋", row=1, label="Toggle social / chat channels \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.green, custom_id='toggle_social_role_button')
    async def toggle_social(self, interaction: discord.Interaction, button: discord.ui.Button):
        if ROLES.SOCIALITE not in interaction.user.roles:
            await interaction.user.add_roles(ROLES.SOCIALITE)
            await interaction.response.send_message(f"Social role added - you'll see the added social channels on the left!", ephemeral=True)
        else:
            await interaction.user.remove_roles(ROLES.SOCIALITE)
            await interaction.response.send_message(f"Social role removed.", ephemeral=True)

    @discord.ui.button(emoji="🗞️", row=1, label="Toggle news / theory channels", style=discord.ButtonStyle.green, custom_id='toggle_theory_button')
    async def toggle_theory(self, interaction: discord.Interaction, button: discord.ui.Button):
        if ROLES.PUNDIT not in interaction.user.roles:
            await interaction.user.add_roles(ROLES.PUNDIT)
            await interaction.response.send_message(f"Pundit role added - you'll see the added news/theory channels on the left!", ephemeral=True)
        else:
            await interaction.user.remove_roles(ROLES.PUNDIT)
            await interaction.response.send_message(f"Pundit role removed.", ephemeral=True)

    @discord.ui.button(emoji="📈", row=2, label="Toggle Joanna Campaign Focus \u200b", style=discord.ButtonStyle.red, custom_id='toggle_joanna_button')
    async def toggle_joanna(self, interaction: discord.Interaction, button: discord.ui.Button):
        if ROLES.JOANNA_CAMPAIGNER not in interaction.user.roles:
            await interaction.user.remove_roles(ROLES.SOCIALITE, ROLES.PUNDIT, ROLES.DSA_DISCORDER)
            await interaction.user.add_roles(ROLES.JOANNA_CAMPAIGNER)
            await interaction.response.send_message(f"Joanna Campaign focused - all non-critical channels hidden", ephemeral=True)
        else:
            await interaction.user.add_roles(ROLES.DSA_DISCORDER)
            await interaction.user.remove_roles(ROLES.JOANNA_CAMPAIGNER)
            await interaction.response.send_message(f"General channel visibility restored", ephemeral=True)

    @discord.ui.button(emoji="📷", row=2, label="Toggle Anti-Flock Focus \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.red, custom_id='toggle_flock_button')
    async def toggle_flock(self, interaction: discord.Interaction, button: discord.ui.Button):
        if ROLES.ANTIFLOCKER not in interaction.user.roles:
            await interaction.user.remove_roles(ROLES.SOCIALITE, ROLES.PUNDIT, ROLES.DSA_DISCORDER)
            await interaction.user.add_roles(ROLES.ANTIFLOCKER)
            await interaction.response.send_message(f"Flock initiative focused - all non-critical channels hidden", ephemeral=True)
        else:
            await interaction.user.add_roles(ROLES.DSA_DISCORDER)
            await interaction.user.remove_roles(ROLES.ANTIFLOCKER)
            await interaction.response.send_message(f"General channel visibility restored", ephemeral=True)

    @discord.ui.button(emoji="📁", row=3, label="Toggle Archived Channels \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.gray, custom_id='toggle_archivist_button')
    async def toggle_archivist(self, interaction: discord.Interaction, button: discord.ui.Button):
        if ROLES.ARCHIVIST not in interaction.user.roles:
            await interaction.user.add_roles(ROLES.ARCHIVIST)
            await interaction.response.send_message(f"Archivist role added - you can now see archived channels at the very bottom of your channel sidebar. Stop by here again when you're done looking!", ephemeral=True)
        else:
            await interaction.user.remove_roles(ROLES.ARCHIVIST)
            await interaction.response.send_message(f"Archivist role removed.", ephemeral=True)

class ActionHub(discord.ui.View):
    def __init__(self):
        #   We have to initialize the button and add the emoji after in the constructor otherwise it seems to initialize asychronously which means it
        #   happens before the EMOJIS class is hydrated, meaning it tries to inject an int, which fails. Time travel I guess, I don't know
        super().__init__(timeout=None)
        button = self.remove
    #   button.emoji = EMOJIS.ROSA or '✔️'

    async def interaction_check(self, interaction: discord.Interaction) -> bool:

        if ROLES.DSA_MEMBER not in interaction.user.roles and interaction.data["custom_id"] not in ["locale_button", "open_ticket_button", "open_email_ticket_button"]:
            await interaction.response.send_message("This interaction is for DSA Members only.", ephemeral=True)
            return False

        return True

    @discord.ui.button(emoji="📤", row=0, label="Submit Request to Communications \u200b \u200b \u200b  \u200b", style=discord.ButtonStyle.blurple, custom_id='comms_request_buttom')
    async def remove(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(CommsRequestModal(interaction.user, interaction.client))

    @discord.ui.button(emoji="🏷", row=0, label="Purchase Reimbursement Form \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.blurple, custom_id='reimbursement_button')
    async def reimbursement(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f'Please use the following link to submit a reimbursement request: https://form.jotform.com/261456838739069',ephemeral=True)

    @discord.ui.button(emoji="📊", row=0, label="Ask our Treasurer Anything \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.blurple, custom_id='treasurer_button')
    async def treasurer(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f'Feel free to @ {MEMBERS.TREASURER.mention} in {CHANNELS.DSA_CHATTING.mention}, DM them, or email at: treasurer@socodsa.org',ephemeral=True)

    @discord.ui.button(emoji="🤍", row=1, label="Appreciate a DSA Member \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.red, custom_id='appreciate_member_button')
    async def appreciate(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(
            'Anonymous appreciation form - Select a member to appreciate!',
            view=SelectMember(interaction.user, interaction.client),
            ephemeral=True)

    @discord.ui.button(emoji="❤️‍🩹", row=1, label="File a Grievance to our HGO Team \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.gray, custom_id='file_grievance_button')
    async def grievance(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f'Please use the following link to file a grievance: [File Grievance]({Configuration.GRIEVANCE_LINK})', ephemeral=True)

    @discord.ui.button(emoji="🚨", row=1, label=" Alert the Moderators to an Issue \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.gray, custom_id='alert_moderators_button')
    async def alert(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(AlertModal(interaction.user))

    @discord.ui.button(emoji="✨", row=2, label="Committee Signup Form  \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.green, custom_id='committee_button')
    async def committee(self, interaction: discord.Interaction, button: discord.ui.Button):
        available_committees = []
        for committee_role in Configuration.ROLES.COMMITTEES:
            print(committee_role.name)
            if committee_role not in interaction.user.roles:
                available_committees.append(discord.CheckboxGroupOption(label=committee_role.name, value=committee_role.name))

        if available_committees:
            await interaction.response.send_modal(CommitteeSignupModal(interaction.user, available_committees))
        else:
            await interaction.response.send_message(f"You're already in every committee!", ephemeral=True)

    @discord.ui.button(emoji="📈", row=2, label="Recruitment Drive Portal \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.green, custom_id='drive_button')
    async def drive(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f'Visit the Recruitment Drive Portal [here](https://solidarity.socodsa.org/recruitment-drive-2026)!',ephemeral=True)

    @discord.ui.button(emoji="🌎", row=2, label="Set your Local Region Role \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.green, custom_id='locale_button')
    async def locale(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(LocationSetModal(interaction.user, interaction.client))

    @discord.ui.button(emoji="💬", row=3, label=" Open Ticket with Steering Committee \u200b", style=discord.ButtonStyle.blurple, custom_id='open_ticket_button')
    async def create(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(TicketModal(interaction.user))

    @discord.ui.button(emoji="✉️", row=3, label="Open ticket with Steering via Email \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.gray, custom_id='open_email_ticket_button')
    async def send_email_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        subject = f'TICKET: {interaction.user.name} ({interaction.user.display_name}): '

        import urllib.parse
        url = (
            f"mailto:{STEERING_EMAIL}"
            f"?subject={urllib.parse.quote(subject)}"
        )
        await interaction.response.send_message(f'Please use the following personalized link to email Steering Committee: [Email Steering]({url})', ephemeral=True)

    @discord.ui.button(emoji="📑", row=3, label="View Chapter Resources \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.gray, custom_id='resources_button')
    async def resources(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f'Our chapter resources can be found [here](https://airtable.com/appU8994pqzpcf6eK/shr3kdEEJr2D5FWBH)!',ephemeral=True)

    @discord.ui.button(emoji="📯", row=4, label=" Nominate a Comrade for Office \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b \u200b", style=discord.ButtonStyle.red, custom_id='nominate_button')
    async def nominate(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(NominationModal(interaction.user))

class SelectMember(discord.ui.View):
    def __init__(self, user, client):
        super().__init__(timeout=60)
        self.user   = user
        self.client = client

    @discord.ui.select(cls=discord.ui.UserSelect, placeholder="Member you want to appreciate", min_values=1, max_values=1)
    async def select_member(self, interaction, select):
        member = select.values[0]
        await interaction.response.send_modal(AppreciationModal(interaction.user, interaction.client, member=member))

class AppreciationModal(discord.ui.Modal, title="Member Appreciation Form"):
    def __init__(self, user, client, member):
        super().__init__()
        self.user    = user
        self.client  = client
        self.member  = member

    appreciation = discord.ui.TextInput(
        label=f"Leave an anonymous note for them!",
        placeholder="You saved me hours by helping with...",
        style=discord.TextStyle.long,
        required=True,
    )

    async def on_submit(self, interaction: discord.Interaction):

        await interaction.response.defer(ephemeral=True, thinking=True)

        try:

            record = {'Username': self.member.name, 'Appreciation': self.appreciation.value}
            await Airtable.upload_record(Configuration.AIRTABLE_APPRECIATION_TABLE_ID, record)

            await interaction.followup.send(f"Appreciation received for {self.member.mention}! It'll feature in the next Appreciation Digest this Saturday. Thank you so much 💖", ephemeral=True)

        except Exception as error:
            await CHANNELS.BOT_TESTING.send(f'‼️ User {self.user.mention}s appreciation request failed: {error}')
            await interaction.followup.send(
                content=f"We're sorry, an error occurred and we were unable to submit your appreciation. A log has been sent to the admin team and we will try to fix this ASAP!",
                ephemeral=True)


class LocationSetModal(discord.ui.Modal, title="Locale Role Setter"):
    def __init__(self, user, client):
        super().__init__()
        self.user   = user
        self.client = client

    location = discord.ui.Label(
        text="Locale",
        description="Set your local region. This can be used to ping certain areas in case of emergency (e.g. fires)",
        component=discord.ui.RadioGroup(
            options=[
                discord.RadioGroupOption(label="Cotati / Rohnert Park", value="rohnert" ),
                discord.RadioGroupOption(label="North County"         , value="north"   ),
                discord.RadioGroupOption(label="Petaluma / Penngrove" , value="petaluma"),
                discord.RadioGroupOption(label="Santa Rosa"           , value="santa"   ),
                discord.RadioGroupOption(label="Sonoma Valley"        , value="sonoma"  ),
                discord.RadioGroupOption(label="West County"          , value="west"    ),
                discord.RadioGroupOption(label="None (remove role)"   , value="remove"  )
            ]
        )
    )

    async def on_submit(self, interaction: discord.Interaction):

        role = None
        if self.location.component.value == "rohnert":
            role = ROLES.ROHNERT_PARK
        elif self.location.component.value == "north":
            role = ROLES.NORTH
        elif self.location.component.value == "petaluma":
            role = ROLES.PETALUMA
        elif self.location.component.value == "santa":
            role = ROLES.SANTA_ROSA
        elif self.location.component.value == "sonoma":
            role = ROLES.SONOMA
        elif self.location.component.value == "west":
            role = ROLES.WEST

        await interaction.user.remove_roles(ROLES.ROHNERT_PARK, ROLES.NORTH, ROLES.PETALUMA, ROLES.SANTA_ROSA, ROLES.SONOMA, ROLES.WEST)

        if role:
            await interaction.user.add_roles(role)
            await interaction.response.send_message("Location role set!", ephemeral=True)
        else:
            await interaction.response.send_message("Locale role removed!", ephemeral=True)

class NominationView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(emoji="📯", label=" Nominate a Comrade", style=discord.ButtonStyle.red, custom_id='nomination_button')
    async def nominate(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(NominationModal(interaction.user))

    @discord.ui.button(emoji="❔", label=" What the heck is all this?", style=discord.ButtonStyle.blurple, custom_id='heck_button')
    async def question(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("More information [here](https://discord.com/channels/1308831013237035018/1425576791799763004/1577200745810366577). If that doesn't answer your question, yell at Cameron in #dsa-chatting!", ephemeral=True)

class NominationModal(discord.ui.Modal, title="Anonymous Candidate Nomination Form"):
    def __init__(self, user):
        super().__init__()
        self.user   = user

        positions = []

        for position in STEERING_POSITIONS:
            positions.append(discord.RadioGroupOption(label=position, value=position))

        self.position = discord.ui.Label(
            text="Position",
            component=discord.ui.RadioGroup(
                options=positions,
                required=True
            )
        )

        self.add_item(self.position)

        self.member = discord.ui.Label(
            text="Comrade to Nominate (can be yourself!)",
            component=discord.ui.UserSelect(
                min_values=1,
                max_values=1,
                required=True,
                placeholder = "Choose a Member"
            )
        )

        self.add_item(self.member)

    async def on_submit(self, interaction: discord.Interaction):

        user = interaction.user
        server = interaction.guild

        try:

            await interaction.response.defer(ephemeral=True, thinking=True)

            position = self.position.component.value
            nominee  = self.member.component.values[0]

            if ROLES.DSA_MEMBER not in nominee.roles:
                await interaction.followup.send(f"{nominee.mention} has not verified yet! If they are a member, please direct them to #about to verify and then try again.", ephemeral=True)
                return

            nomination_record = await Airtable.get_nominee(position, nominee.name, "Sonoma County")
            if nomination_record is not None:
                await interaction.followup.send(f"{nominee.mention} has already been nominated for {position}!",ephemeral=True)
                return

            overwrites = {
                server.default_role: discord.PermissionOverwrite(view_channel=False),
                nominee: discord.PermissionOverwrite(view_channel=True, send_messages=True),
                server.me: discord.PermissionOverwrite(view_channel=True),
            }

            channel = await CATEGORIES.NOMINATIONS2.create_text_channel(
                name=f"{nominee.name}-{position}-"[:99],
                overwrites=overwrites,
                reason="Member nominated",
                topic=position
            )

            embed = discord.Embed(
                title=f"Nomination for {nominee.display_name}: {position}",
                description=f"A comrade has nominated you for the role of {position} on the 2027 Steering Committee! If you accept, the chapter can vote on your candidacy at the convention in January. You may accept multiple nominations. Please use the buttons to confirm or decline this nomination.",
                color=discord.Color.blue()
            )

            await channel.send(content=f'{nominee.mention}', embed=embed, view=DecideNominationView())

            await Airtable.upload_nominee(position, nominee.name, nominee.display_name, "Sonoma County")

            await CHANNELS.BOT_TESTING.send(f'{nominee.mention} been nominated for {position}')
            await interaction.followup.send(f"Nomination received for {position}! {nominee.mention} has been notified, and will be announced as a candidate if they accept!", ephemeral=True)

        except Exception as error:
            await CHANNELS.BOT_TESTING.send(f'‼️ User {user.mention}s comms request failed: {error}')
            await interaction.followup.send.send_message(
                content   = f"We're sorry, an error occurred and we were unable to submit your nomination. A log has been sent to the admin team and we will try to fix this ASAP! In the meantime, feel free to email secretary@socodsa.org!",
                ephemeral = True)

class DecideNominationView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Accept", style=discord.ButtonStyle.green, custom_id='accept_nomination_button')
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        await Airtable.update_nominee(interaction.channel.topic, interaction.user.name, "Sonoma County", "Accepted")
        woohoo = await CHANNELS.NOMINATIONS.send(f'**WOOHOO 🎉!** {interaction.user.mention} has officially accepted the nomination of {interaction.channel.topic}!')
        await woohoo.forward(CHANNELS.DSA_CHATTING)
        await interaction.response.send_message("Nomination accepted! Ticket will be closed shortly.", ephemeral=True)
        await asyncio.sleep(3)
        await interaction.channel.delete(reason=f"Nomination accepted by {interaction.user.name}")

    @discord.ui.button(label="Decline", style=discord.ButtonStyle.red, custom_id='decline_nomination_button')
    async def decline(self, interaction: discord.Interaction, button: discord.ui.Button):

        await Airtable.update_nominee(interaction.channel.topic, interaction.user.name, "Sonoma County", "Declined")
        await interaction.response.send_message("Nomination declined. Ticket will be closed shortly.", ephemeral=True)
        await asyncio.sleep(3)
        await interaction.channel.delete(reason=f"Nomination declined by {interaction.user.name}")

# This is TERRIBLE code practice but I need mendo-election online and don't have time to code a dynamic system. Will fix next year
class NominationViewMendo(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(emoji="📯", label=" Nominate a Comrade", style=discord.ButtonStyle.green, custom_id='nomination_button_mendo')
    async def nominate(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(NominationModalMendo(interaction.user))

    @discord.ui.button(emoji="❔", label=" What the heck is all this?", style=discord.ButtonStyle.blurple, custom_id='heck_button_mendo')
    async def question(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("More information [here](https://discord.com/channels/1308831013237035018/1425576791799763004/1577200745810366577). If that doesn't answer your question, yell at Cameron in #dsa-chatting!", ephemeral=True)

class NominationModalMendo(discord.ui.Modal, title="Anonymous Candidate Nomination Form (Mendo)"):
    def __init__(self, user):
        super().__init__()
        self.user   = user

        positions = []

        for position in MENDO_POSITIONS:
            positions.append(discord.RadioGroupOption(label=position, value=position))

        self.position = discord.ui.Label(
            text="Position",
            component=discord.ui.RadioGroup(
                options=positions,
                required=True
            )
        )

        self.add_item(self.position)

        self.member = discord.ui.Label(
            text="Comrade to Nominate (can be yourself!)",
            component=discord.ui.UserSelect(
                min_values=1,
                max_values=1,
                required=True,
                placeholder = "Choose a Member"
            )
        )

        self.add_item(self.member)

    async def on_submit(self, interaction: discord.Interaction):

        user = interaction.user
        server = interaction.guild

        try:

            await interaction.response.defer(ephemeral=True, thinking=True)

            position = self.position.component.value
            nominee  = self.member.component.values[0]

            if ROLES.DSA_MEMBER not in nominee.roles:
                await interaction.followup.send(f"{nominee.mention} has not verified yet! If they are a member, please direct them to #about to verify and then try again.", ephemeral=True)
                return

            if ROLES.MENDO not in nominee.roles:
                await interaction.followup.send(f"{nominee.mention} is not a Mendo-Lake member in our system. If you believe them to be, check with Cameron!", ephemeral=True)
                return

            nomination_record = await Airtable.get_nominee(position, nominee.name, "Mendo-Lake")
            if nomination_record is not None:
                await interaction.followup.send(f"{nominee.mention} has already been nominated for {position} in Mendo-Lake!",ephemeral=True)
                return

            overwrites = {
                server.default_role: discord.PermissionOverwrite(view_channel=False),
                nominee: discord.PermissionOverwrite(view_channel=True, send_messages=True),
                server.me: discord.PermissionOverwrite(view_channel=True),
            }

            channel = await CATEGORIES.NOMINATIONS2.create_text_channel(
                name=f"{nominee.name}-{position}-"[:99],
                overwrites=overwrites,
                reason="Member nominated",
                topic=position
            )

            embed = discord.Embed(
                title=f"Nomination for {nominee.display_name}: {position}",
                description=f"A comrade has nominated you for the role of {position} on the 2027 Steering Committee of the Mendo-Lake Branch! If you accept, the chapter (or Mendo-Lake, unsure yet) can vote on your candidacy at the convention in January. You may accept multiple nominations. Please use the buttons to confirm or decline this nomination.",
                color=discord.Color.green()
            )

            await channel.send(content=f'{nominee.mention}', embed=embed, view=DecideNominationViewMendo())

            await Airtable.upload_nominee(position, nominee.name, nominee.display_name, "Mendo-Lake")

            await CHANNELS.BOT_TESTING.send(f'{nominee.mention} been nominated for {position} in Mendo-Lake')
            await interaction.followup.send(f"Nomination received for {position} in Mendo-Lake! {nominee.mention} has been notified, and will be announced as a candidate if they accept!", ephemeral=True)

        except Exception as error:
            await CHANNELS.BOT_TESTING.send(f'‼️ User {user.mention}s comms request failed: {error}')
            await interaction.followup.send.send_message(
                content   = f"We're sorry, an error occurred and we were unable to submit your nomination. A log has been sent to the admin team and we will try to fix this ASAP! In the meantime, feel free to email secretary@socodsa.org!",
                ephemeral = True)

class DecideNominationViewMendo(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Accept", style=discord.ButtonStyle.green, custom_id='accept_nomination_button_mendo')
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        await Airtable.update_nominee(interaction.channel.topic, interaction.user.name, "Mendo-Lake", "Accepted")
        woohoo = await CHANNELS.MENDO_NOMINATIONS.send(f'**WOOHOO 🎉!** {interaction.user.mention} has officially accepted the nomination of {interaction.channel.topic} for Mendo-Lake!')
        await woohoo.forward(CHANNELS.DSA_CHATTING)
        await interaction.response.send_message("Nomination accepted! Ticket will be closed shortly.", ephemeral=True)
        await asyncio.sleep(3)
        await interaction.channel.delete(reason=f"Nomination accepted by {interaction.user.name}")

    @discord.ui.button(label="Decline", style=discord.ButtonStyle.red, custom_id='decline_nomination_button_mendo')
    async def decline(self, interaction: discord.Interaction, button: discord.ui.Button):

        await Airtable.update_nominee(interaction.channel.topic, interaction.user.name, "Mendo-Lake", "Declined")
        await interaction.response.send_message("Nomination declined. Ticket will be closed shortly.", ephemeral=True)
        await asyncio.sleep(3)
        await interaction.channel.delete(reason=f"Nomination declined by {interaction.user.name}")

class CloseCommsTicketView(discord.ui.View):
    def __init__(self, requester: discord.user):
        super().__init__(timeout=None)
        self.requester = requester

    @discord.ui.button(label="Fulfill Request", style=discord.ButtonStyle.blurple, custom_id='close_comms_ticket_button')
    async def close(self, interaction: discord.Interaction, button: discord.ui.Button):

        requester = interaction.message.mentions[0]

        request = interaction.channel
        tags    = request.applied_tags
        tags.remove(FORUMTAGS.COMMS_OUTSTANDING)
        tags.append(FORUMTAGS.COMMS_FULFILLED  )
        await request.edit(applied_tags=tags)

        button.disabled = True
        button.label = "Request Fulfilled!"
        button.style = discord.ButtonStyle.green
        await interaction.message.edit(view=self)

        try:
            await self.requester.send(f"Hello {self.requester.display_name}, this is an automated notice to let you know that the Communications Committee has fulfilled the following request of yours: **{interaction.channel.name}**")
            await interaction.response.send_message(f"Request fulfilled by {interaction.user.mention} - {self.requester.mention} has been notified via DM and the post has been re-tagged and closed!", allowed_mentions=discord.AllowedMentions.none())
        except Exception as error:
            message = await CHANNELS.DSA_CHATTING.send(f"{self.requester.mention} we were unable to reach you via DMs, but letting you know here that the Communications Committee has fulfilled the following request of yours: **{interaction.channel.name}**")
            await interaction.response.send_message(f"Request fulfilled by {interaction.user.mention} - {self.requester.mention} has been notified in [dsa-chatting here]({message.jump_url} (DMs closed) and the post has been re-tagged and closed!", allowed_mentions=discord.AllowedMentions.none())

        await request.edit(archived=True)



class CommitteeSignupModal(discord.ui.Modal, title="Committee Signup Form"):
    def __init__(self, user, committees):
        super().__init__()
        self.user   = user
        self.committees = committees

        self.committee_list = discord.ui.Label(
            text="Committee(s) to Join",
            component=discord.ui.CheckboxGroup(
                options=committees,
                min_values=1
            )
        )

        self.add_item(self.committee_list)

    async def on_submit(self, interaction: discord.Interaction):

        try:

            user = interaction.user

            await interaction.response.defer(ephemeral=True, thinking=True)

            committee_list = self.committee_list.component.values

            await CHANNELS.AUTO_MOD.send(f'{user.mention} has issued a request to join the following committee(s): {", ".join(committee_list)}')

            await interaction.followup.send("Request received! An admin will add you to the committee(s) when they see it.", ephemeral=True)

        except Exception as error:
            await CHANNELS.BOT_TESTING.send(f'‼️ User {user.mention}s comms request failed: {error}')
            await interaction.followup.send.send_message(
                content   = f"We're sorry, an error occurred and we were unable to submit your request. A log has been sent to the admin team and we will try to fix this ASAP! In the meantime, feel free to let us know your request in {CHANNELS.DSA_CHATTING.mention}!",
                ephemeral = True)

class CommsRequestModal(discord.ui.Modal, title="Comms Request Form"):
    def __init__(self, user, client):
        super().__init__()
        self.user   = user
        self.client = client

    request_type = discord.ui.Label(
        text="Request Type (select all that apply)",
        component=discord.ui.CheckboxGroup(
            options=[
                discord.CheckboxGroupOption(label="Content Creation" , value="content" ),
                discord.CheckboxGroupOption(label="Social Media Post", value="post"    ),
                discord.CheckboxGroupOption(label="Calendar Update"  , value="calendar"),
                discord.CheckboxGroupOption(label="Website Update"   , value="website" ),
                discord.CheckboxGroupOption(label="Reddit Post"      , value="reddit"  )
            ],
            min_values=1
        )
    )

    headline = discord.ui.TextInput(
        label="Title",
        placeholder="e.g. Cold Ones with Comrades 8/24",
        style=discord.TextStyle.short,
        required=True,
    )

    notes = discord.ui.TextInput(
        label="Notes",
        placeholder="e.g. 8/24 6:00 - 9:00pm at Shady Oak Brewery",
        style=discord.TextStyle.long,
        required=True,
    )

    files = discord.ui.Label(
        text="Attachment (optional)",
        component=discord.ui.FileUpload(required=False, max_values=10),
    )

    async def on_submit(self, interaction: discord.Interaction):

        try:

            user = interaction.user

            await interaction.response.defer(ephemeral=True, thinking=True)

            request_type = self.request_type.component.values
            title        = self.headline.value
            notes        = self.notes.value
            files        = [await file.to_file() for file in self.files.component.values]

            tags = [FORUMTAGS.COMMS_OUTSTANDING]
            pings = []

            if "content" in request_type:
                tags.append(FORUMTAGS.COMMS_CONTENT)
                pings.append(ROLES.CONTENT_CREATOR.mention)
            if "post" in request_type:
                tags.append(FORUMTAGS.COMMS_POST)
                pings.append(ROLES.CONTENT_CREATOR.mention)
            if "calendar" in request_type:
                tags.append(FORUMTAGS.COMMS_CALENDAR)
                pings.append(ROLES.CALENDAR_ADMIN.mention)
            if "website" in request_type:
                tags.append(FORUMTAGS.COMMS_WEBSITE)
                pings.append(ROLES.WEBSITE_ADMIN.mention)
            if "reddit" in request_type:
                tags.append(FORUMTAGS.COMMS_REDDIT)
                pings.append(ROLES.REDDIT_MANAGER.mention)

            ping_list = f"\nWork required by: {', '.join(set(pings))}" if pings else ""

            await CHANNELS.COMMS_REQUESTS.create_thread(
                name=title,
                content=f"Request submitted by: {user.mention}{ping_list}\n\n{notes}\n \u200b ­",
                files=files,
                applied_tags=tags,
                view=CloseCommsTicketView(interaction.user)
            )

            await interaction.followup.send("Request received! We'll fulfill it as soon as we can 🪄", ephemeral=True)

        except Exception as error:
            await CHANNELS.BOT_TESTING.send(f'‼️ User {user.mention}s comms request failed: {error}')
            await interaction.followup.send.send_message(
                content   = f"We're sorry, an error occurred and we were unable to submit your request. A log has been sent to the admin team and we will try to fix this ASAP! In the meantime, feel free to let us know your request in {CHANNELS.DSA_CHATTING.mention}!",
                ephemeral = True)

class AlertModal(discord.ui.Modal, title="Alert the Moderators (Anonymous Form)"):
    def __init__(self, user):
        super().__init__()
        self.user   = user

    channel = discord.ui.Label(
        text="Channel of Infraction",
        component=discord.ui.ChannelSelect(
            min_values=1,
            max_values=1,
            placeholder="Select a channel",
            required=True
        )
    )

    notes = discord.ui.TextInput(
        label="Tell us what we're looking for",
        placeholder="e.g. User X violated the Discord Code of Conduct",
        style=discord.TextStyle.long,
        required=True,
    )

    async def on_submit(self, interaction: discord.Interaction):

        try:

            user = interaction.user

            await interaction.response.defer(ephemeral=True, thinking=True)

            channel      = self.channel.component.values[0]
            notes        = self.notes.value

            await CHANNELS.AUTO_MOD.send(f'🚨 Disturbance Reported: {channel.mention}\n' 
           f'Details: {notes}\n\n'
           f'{ROLES.MODERATOR.mention}\n'
           f'{ROLES.ADMIN    .mention}')

            await interaction.followup.send("Thank you for alerting us, the moderators have been notified! We will resolve the issue as fast as we can.", ephemeral=True)

        except Exception as error:
            await CHANNELS.BOT_TESTING.send(f'‼️ User {user.mention}s comms request failed: {error}')
            await interaction.followup.send_message(
                content   = f"We're sorry, an error occurred and we were unable to submit your request. A log has been sent to the admin team.",
                ephemeral = True)