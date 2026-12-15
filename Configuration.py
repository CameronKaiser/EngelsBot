# Standard Library
import os
import re
from dataclasses import dataclass
from   typing  import Optional

# Third Party
from   discord import Guild, utils

ROOT_FOLDER     = os.path.dirname(os.path.abspath(__file__))
IMAGE_FILE_PATH = f'{ROOT_FOLDER}/images/'
FILES_FILE_PATH = f'{ROOT_FOLDER}/files/'

AIRTABLE_API_KEY       = os.environ.get('DSA_AIRTABLE_API_KEY'      )
DISCORD_API_KEY        = os.environ.get('DSA_DISCORD_API_KEY'       )
GOOGLE_CREDENTIAL_JSON = os.environ.get('DSA_GOOGLE_CREDENTIAL_JSON')
SOLIDARITY_API_KEY     = os.environ.get('DSA_SOLIDARITY_API_KEY')
GRIEVANCE_LINK         = os.environ.get('GRIEVANCE_LINK')

SMTP_HOST = os.environ.get('DSA_SMTP_HOST')
SMTP_PORT = 465
SMTP_USER = os.environ.get('DSA_SMTP_USER')
SMTP_PASS = os.environ.get('DSA_SMTP_PASS')

GUILD: Optional[Guild] = None # Will be hydrated upon connection
GUILD_ID               = 1308831013237035018
CHAPTER_NAME           = 'Sonoma County'
CHAPTER_ID             = 1235

AIRTABLE_BASE_ID                = 'appU8994pqzpcf6eK'
AIRTABLE_MEMBERS_TABLE_ID       = 'tbleGngzySQapiSUY'
AIRTABLE_TICKETS_TABLE_ID       = 'tblywbUcY7V0yRoUI'
AIRTABLE_QUOTES_TABLE_ID        = 'tblasWZwOwKku5IJB'
AIRTABLE_VARIABLES_TABLE_ID     = 'tbl3rwQ7zKPZmCU6E'
AIRTABLE_CONFIGURATION_TABLE_ID = 'tblEIo6vAkQqacE2t'
AIRTABLE_APPRECIATION_TABLE_ID  = 'tblyOllGjZMZH2bLz'
AIRTABLE_NOMINATION_TABLE_ID    = 'tblE9TXfIDB3Zn94R'

GOOGLE_CALENDAR_ID          = '15c2778ff1500632209a3609f5dea164325b8db50375c24ebea8e22e3ab8dca8@group.calendar.google.com'
# the color coder ignores case and underscores when analyzing tags, so dsaBusiness or dsa_business are fine to use in SolTech if listed as dsabusiness here
DEFAULT_EVENT_TAGS = [
    'chapterbusiness',
    'alliedevent',
    'bookclub'
]

#   Our soltech is scoped within national, who has higher scope. Therefore, they can create events at their own scope that show up for us. This is a list
#   of scope ids to be ignored in event processing
DEFAULT_BANNED_SCOPE_IDS = [
    272
]

RECRUITMENT_DRIVE_URL = 'https://recruit.dsausa.org/api/referrals'
SQUARE_STREAM_URL     = 'https://www.youtube.com/watch?v=KES0RUIXg8s'

STEERING_EMAIL              =  os.environ.get('DSA_STEERING_EMAIL')
STEERING_TICKET_DESCRIPTION = "Need help? Have an inquiry? Click the button below to open a private ticket with the Steering Committee right here in " \
                              "Discord. If you'd prefer to retain a copy of the conversation and don't mind a slower response time, you may open a "   \
                              "ticket via email as well. Additionally, you can always just ping us in a channel like #dsa-chatting if you'd like!"
STEERING_POSITIONS = [
    "Chapter Co-Chair",
    "Chapter Secretary",
    "Chapter Treasurer",
    "Media Officer",
    "Membership Coordinator",
    "Mutual Aid Captain",
    "Labor Co-Chair",
    "Electoral Co-Chair",

]

CANDIDATE_QUESTIONNAIRE_FIELDS = {
    "Organizations": "Organizations",
    "Story": "What is your DSA story?",
    "Vision": "What is your vision for Sonoma County DSA?",
    "Goals": "What would you like to accomplish in your leadership role?",
    "Assessment": "What do you think this leadership role (and their team if applicable) has done well previously, and what would you do differently?",
    "Chapter Priority": "What would you (and your team if applicable) prioritize in the next year?",
    "Experience": "Describe any additional qualifications, skills, perspective, or experience you would bring to this position.",
    "Fun Fact": "What is a fun fact about you unrelated to your political work?",
    "Contact": "Contact"
}

MENDO_POSITIONS = [
    "Chapter Co-Chair",
    "Chapter Secretary"
]

ENGELS_PONTIFICATE_MIN_DELAY = 60 * 60          # 1 hour
ENGELS_PONTIFICATE_MAX_DELAY = 3 * 24 * 60 * 60 # 3 days

SPAM_TRIGGERS = [
    "macbook", "charger", "free", "first come first serve", "perfect condition", "new model", "excellent condition",                #macbook scam
    'perfect for photography enthusiasts', 'dm me if interested', 'still functional and in good shape', 'giving away my old canon', #canon scam
    'please join our discord server', 'pay vetted tutors', 'do their homework', 'https://discord.gg/QN24TRp98D', '@everyone'        #homework scam
]

RULES = '''# DISCORD CODE OF CONDUCT
-# As amended by the Steering Committee on 9/17/2026.

1. To be a member of the server you do not need to be a dues-paying DSA member, [but it is encouraged](<https://www.socodsa.org/join-dsa/>)! Once you are a dues-paying member, you will gain access to additional channels where chapter business is discussed.
2. Be kind, considerate, and empathetic. This is a political space, so sensitive topics will come up. Be respectful when people seem overwhelmed or uncomfortable. Remember that this is not an anonymous internet forum; we are all neighbors who wish to create a better Sonoma County.
3. Personal grievances with other members should be brought to our HGOs (Harassment and Grievance Officers) rather than this server. Please use the File Grievance button in #about to file a grievance.
> See National DSA's [Code of Conduct](<https://www.dsausa.org/dsa-code-of-conduct-for-members/>) and [Unified Grievance Policy](<https://www.dsausa.org/unified-grievance-policy/>) for more.
4. Belittling, mocking, or discriminating against others for characteristics such as race, class, religion, gender, sexuality, physical and/or mental health/ability, etc. will not be tolerated.
5. DSA is a big tent socialist organization and our chapter has a wide range of ideologies and degrees of political experience/knowledge. In spaces such as this, discussion and disagreement on theory and political actions is common. However, we ask that you keep such discussions respectful, avoid purity testing, and conduct these conversations within #dsa-chatting or #history-and-theory.
6. Do not encourage illegal activity and do not express intent to commit crimes. Doing so in a joking or ironic manner will not bypass this rule. This is a public space and any actions you discuss here will reflect on the chapter.
7. No sexually explicit material is allowed.
8. ‘Doxing,’ or publicly providing personally identifiable information about an individual, group, or organization without their consent is prohibited.
9. This server also follows the [Discord Community Guidelines](<https://discord.com/guidelines>).'''

GRIEVANCE_LINK = "https://docs.google.com/forms/d/e/1FAIpQLScRnOulSrd04uvsmO6_9RAhG89Bq4ckPs9EmIzywkkTIldJuQ/viewform"
WELCOME_MESSAGES = ["WOOOOOOOOOOO NEW MEMBER! Let's give it up for {user}!",
                    "A new comrade walks among us, welcome {user}!"        ,
                    "BEHOLD, OUR LATEST MEMBER! Welcome {user}!"           ,
                    "NEW MEMBER ALERT, WELCOME TO THE TEAM {user}!"        ,
                    "The movement grows - welcome {user}!"                 ,
                    "{user} HAS ARRIVVED!!!!!"                             ,
                    "THIS PLACE JUST GOT WAY COOLER, {user} IS HERE!"      ,
                    "CAN IT BE? A NEW MEMBER? WELCOME {user}!!!"]

WELCOME_GIFS = ["https://tenor.com/view/kermit-the-frog-meme-memes-gif-12941282736857313833"                                  ,
                "https://tenor.com/view/cr1tikal-cr1tikal-screaming-cr1tikal-disappearing-screaming-disappearing-gif-23950917",
                "https://tenor.com/view/letgo-lets-goooo-pickles-lets-go-excited-gif-13808708"                                ,
                "https://tenor.com/view/moesha-hip-hop-moves-brandy-dancing-break-it-down-gif-5952634884787074202"            ,
                "https://tenor.com/view/fire-gif-10341555270454130792"                                                        ,
                "https://tenor.com/view/cats-cat-cat-meme-gif-12840712051420478510"                                           ,
                "https://tenor.com/view/cat-furious-69-chaos-gif-2533929600664737789"                                         ,
                "https://tenor.com/view/happy-dog-happy-excited-dog-excited-so-excited-gif-18315667279243423061"              ,
                "https://tenor.com/view/seal-excited-seal-seal-wiggle-gif-15853330345039423938"                               ,
                "https://tenor.com/view/kk-okay-confused-cat-pet-gif-5580628"                                                 ,
                "https://tenor.com/view/le-sserafim-eunchae-kpop-hong-eunchae-heart-gif-11407649331784235985"]

class REGEX:
    AI_CHECK        = re.compile(r"\bai\b" )
    ART_CHECK       = re.compile(r"\bart\b")
    SIX_SEVEN_CHECK = re.compile(r"\b67\b")

# Holds a list of discord object IDs that are converted to their respective objects upon connection to the guild
class Discord_Object_Registry:
    _object_type = None # Will be replaced by child class

    @classmethod
    async def hydrate(cls, client):
        hydrator = Hydrator()
        await hydrator.process(client, cls.__dict__.items(), cls._object_type)

        for name, value in hydrator.successes.items():
            setattr(cls, name, value)

    #   Set attribute to None so any functionality using it knows the object could not be found
        for name in hydrator.failures:
            setattr(cls, name, None)

        return hydrator

class CATEGORIES(Discord_Object_Registry):
    _object_type        = 'channel'
    STEERING_COMMITTEE  = 1359006513376792647
    PROTEST_COMMITTEE   = 1436423370022584330
    ARCHIVED            = 1354882348654657556
    TICKETS             = 1478466840123670548
    NOMINATIONS         = 1577157016408039516
    NOMINATIONS2        = 1577370132148396124
    LEADERSHIP_RACES    = 1581024727273709608
    ORGANIZATIONAL      = [1344000658839437363, 1308831013991874570, 1465760160009027594, 1355281725038657818, 1457821740251090994, 1574886721894486056, 1534655126172733581]

class CHANNELS(Discord_Object_Registry):
    _object_type        = 'channel'
    INTRODUCTIONS       = 1355257320501809222
    STEERING_COMMITTEE  = 1420193006857752607
    BOT_TESTING         = 1436468298635284520
    DSA_CHATTING        = 1355310818060926977
    DSA_BUSINESS        = 1425576791799763004
    AUTO_MOD            = 1416562684849291394
    COMMITTEE_SIGNUP    = 1437584439063478403
    RULES_AND_ROLES     = 1308831557036933272
    CALENDAR            = 1355288280870027465
    PERSONAL_REQUESTS   = 1426780469005123614
    COMMS_REQUESTS      = 1538991167000289403
    QUOTE_PERMITTED     = [1436468298635284520, 1355310818060926977, 1316127393735245845]
    ABOUT               = 1308836338518196254
    DSA_VOICE           = 1350916050849366159
    NOMINATIONS         = 1577152165565169704
    MENDO_NOMINATIONS   = 1577415103538663484
    WELCOME_CHANNEL     = 1419496134577225750

class ROLES(Discord_Object_Registry):
    _object_type        = 'role'
    STEERING_COMMITTEE  = 1359004727886483486
    ADMIN               = 1428192973069484033
    MODERATOR           = 1341486417251008553
    DSA_MEMBER          = 1386954497623986186
    DSA_DISCORDER       = 1538326663069171712
    DSA_CURIOUS         = 1308839613166522378
    COMRADE             = 1308834783601889311
    CURIOUS             = 1308839613166522378
    SOCIALITE           = 1538286789108830341
    PUNDIT              = 1538288795756003499
    ANTIFLOCKER         = 1538329563959140352
    JOANNA_CAMPAIGNER   = 1538329715599876127
    ROHNERT_PARK        = 1445468427140600031
    SANTA_ROSA          = 1445460247870439536
    PETALUMA            = 1445465603753377934
    SONOMA              = 1445463518827778269
    NORTH               = 1445471742180065441
    WEST                = 1445471145561427978
    RECRUITMENT_DRIVE   = 1554698510928969738
    WEBSITE_ADMIN       = 1569600200320745522
    REDDIT_MANAGER      = 1569600063435440229
    CONTENT_CREATOR     = 1569599656399470674
    CALENDAR_ADMIN      = 1562624028756287528
    ARCHIVIST           = 1572478598084952126
    MENDO               = 1491456804264218746
    WELCOMING_TEAM      = 1465816794521407621
    ADMIN_LIST          = [1428192973069484033, 1359004727886483486]
    COMMITTEES          = [1384346168670289980, 1362128533345931357, 1437686190437302324, 1437681405290221650, 1361768994016854226, 1370432153346900091,
                           1366622832913678457]
    ORGANIZATIONS       = [1440539362373799946, 1355263769827217723, 1355263857697755289, 1355263921870864465, 1355263950614303001, 1355264241560715295,
                           1355264496079339600, 1441710430228713547, 1355264560742924510, 1355264616082575392, 1355265738536914994, 1355268361595916529]

class MEMBERS(Discord_Object_Registry):
    _object_type        = 'member'
    SCATCYCLE           = 656371849935978500
    ENGELS_BOT          = 1436082306912616488
    CALVIN              = 1209645216357814383
    TREASURER           = 1343775368649244712

class MESSAGES(Discord_Object_Registry):
    _object_type        = 'message'
    COMMITTEE_SIGNUP    = (lambda: CHANNELS.COMMITTEE_SIGNUP, 1437584543983992892)
    ROLE_SIGNUP         = (lambda: CHANNELS.RULES_AND_ROLES , 1437584543983992892)
    STEERING_TICKET     = (lambda: CHANNELS.ABOUT           , 1539825616596246629)
    VERIFY_BUTTON       = (lambda: CHANNELS.ABOUT           , 1494792725302738945)

class EMOJIS(Discord_Object_Registry):
    _object_type        = 'emoji'
    CHAPTER_LOGO        = 1394907700529332234
    ROSA_AGGRO          = 1448448184262197443
    ROSA                = 1448437667485319271
    ROSE                = 1478271266568798208

class FORUMTAGS(Discord_Object_Registry):
    _object_type        = 'tag'
    COMMS_CONTENT       = (lambda: CHANNELS.COMMS_REQUESTS, 1539029149359013928)
    COMMS_POST          = (lambda: CHANNELS.COMMS_REQUESTS, 1539029204450938960)
    COMMS_CALENDAR      = (lambda: CHANNELS.COMMS_REQUESTS, 1539029290027323504)
    COMMS_WEBSITE       = (lambda: CHANNELS.COMMS_REQUESTS, 1539029391323955362)
    COMMS_FULFILLED     = (lambda: CHANNELS.COMMS_REQUESTS, 1539029008585330738)
    COMMS_OUTSTANDING   = (lambda: CHANNELS.COMMS_REQUESTS, 1539084806632247336)
    COMMS_REDDIT        = (lambda: CHANNELS.COMMS_REQUESTS, 1569602454168014979)


REGISTRIES = [
    CATEGORIES,
    CHANNELS  ,
    ROLES     ,
    MEMBERS   ,
    MESSAGES  ,
    EMOJIS    ,
    FORUMTAGS
]

SOLTECH_DISCORD_ROLE_MAP = {
    'RecruitmentDrive2026': lambda: ROLES.RECRUITMENT_DRIVE
}

class Branch:
    def __init__(self, input_branch, client):
        self.name = input_branch['name']
        self.role = GUILD.get_role(input_branch['role'])

BRANCHES = {
    2027: {'name': 'Mendo Lake', 'role': 1491456804264218746}
}

# Takes a discord object registry and converts it from IDs to the actual objects themselves
class Hydrator:
    def __init__(self):
        self.successes  = {}
        self.failures   = {}

    async def process(self, client, items, object_type):
        for name, item in items:
            if not name.startswith("_") and name != 'hydrate':
                discord_object_ids = item if isinstance(item, list) else [item]
                discord_objects = []
                try:
                    for discord_object_id in discord_object_ids:

                        discord_object = None
                        if   object_type == 'channel':
                            discord_object = client.get_channel(discord_object_id)

                        elif object_type == 'role':
                            discord_object = GUILD.get_role(discord_object_id)

                        elif object_type == 'member':
                            discord_object = GUILD.get_member(discord_object_id)

                        elif object_type == 'message':
                            channel, message_id = discord_object_id
                            discord_object = await channel().fetch_message(message_id)

                        elif object_type == 'emoji':
                            discord_object = GUILD.get_emoji(discord_object_id)

                        elif object_type == 'tag':
                            forum, tag_id = discord_object_id
                            discord_object = utils.get(forum().available_tags, id=tag_id)

                        discord_objects.append(discord_object)

                    self.successes[name] = discord_objects[0] if len(discord_objects) == 1 else discord_objects

                except Exception as error:
                    self.failures[name] = error



class Committee:
    def __init__(self, name, emoji, role):
        self.name              = name
        self.emoji             = emoji
        self.role              = role
        self.requested_members = []

COMMITTEES = [
    Committee('Communications', '🎤', 'Communication Committee'),
    Committee('Liaison'       , '🤝', 'Liaison Committee'      ),
    Committee('Electoral'     , '📋', 'Electoral Committee'    ),
    Committee('Mutual Aid'    , '🌱', 'Mutual Aid Committee'   ),
    Committee('Membership'    , '📈', 'Membership Committee'   ),
    Committee('Labor'         , '🔨', 'Labor Committee'        ),
    Committee('Protest'       , '✊', 'Protest Committee'       )
]

SOCIAL_ROLES = {
    '<:Bud:1351066154478731274>'    : 1449687342104317972,
    '<a:popcat:1449681273713856653>': 1449687434596978780,
    '<:socodsa:1394907700529332234>': 1449693828960358400
}

CAPACITY_MEMES = [
    f'{IMAGE_FILE_PATH}capacity-meme-1.jpeg',
    f'{IMAGE_FILE_PATH}capacity-meme-2.jpeg',
    f'{IMAGE_FILE_PATH}capacity-meme-3.jpeg',
    f'{IMAGE_FILE_PATH}capacity-meme-4.jpeg',
    f'{IMAGE_FILE_PATH}capacity-meme-5.jpeg',
    f'{IMAGE_FILE_PATH}capacity-meme-6.jpeg',
    f'{IMAGE_FILE_PATH}capacity-meme-7.jpeg'
]

ZOHRAN_BAD_MEMES = [
    f'{IMAGE_FILE_PATH}zohran-bad-meme-1.png',
]

GULAG_MEMES = [
    'https://tenor.com/view/cat-kitten-prisoner-cage-struggle-gif-26295980'                                    ,
    'https://tenor.com/view/violence-anime-smash-wall-hard-gif-4874411'                                        ,
    'https://tenor.com/view/cat-explode-cat-explosion-cat-explode-boom-gif-5774509256627282047'                ,
    'https://tenor.com/view/yoshi-mario-yoshis-island-super-smash-brother-super-smash-brother-n64-gif-21681448',
    'https://tenor.com/view/chicken-chicken-bro-destroy-boom-explosion-gif-14109606'                           ,
    'https://tenor.com/view/cat-smash-punch-fast-fight-gif-15236044976681595844'                               ,
    'https://tenor.com/view/spongebob-brick-hit-fish-toink-spongebob-gif-24552343'                             ,
    'https://tenor.com/view/tom-and-jerry-fight-mouse-cat-hit-gif-17312376'                                    ,
    'https://tenor.com/view/punishment-angry-hit-gif-16703076'                                                 ,
    'https://tenor.com/view/the-god-of-highschool-goh-anime-smackdown-hot-women-gif-17807232'                  ,
    'https://tenor.com/view/off-to-gulag-send-cat-gif-11181718824893681217'
]

SLEEPY_MEMES = [
    'https://tenor.com/view/sleepy-gif-15260198',
    'https://tenor.com/view/sleeping-dog-dog-sleep-sleep-dog-dawg-gif-5199517836740041846',
    'https://tenor.com/view/asleep-fall-asleep-patrick-snore-snoring-gif-9090768458930644907'
]

SONOMA_GEORGIA_MEMES = [
    f'{IMAGE_FILE_PATH}sonoma-georgia-meme-1.jpg' ,
    f'{IMAGE_FILE_PATH}sonoma-georgia-meme-2.gif' ,
    f'{IMAGE_FILE_PATH}sonoma-georgia-meme-3.webp',
    f'{IMAGE_FILE_PATH}sonoma-georgia-meme-4.webp',
    f'{IMAGE_FILE_PATH}sonoma-georgia-meme-5.webp',
    f'{IMAGE_FILE_PATH}sonoma-georgia-meme-6.png'
]

SONOMA_CHRISTI_MEMES = [
    f'{IMAGE_FILE_PATH}sonoma-christi-meme-1.webp'
]

ENGELS_DISSENT_MEMES = [
    'https://tenor.com/view/ninja-rage-ninja-twitch-you-little-shit-the-fuck-you-say-the-fuck-you-said-gif-18318497',
    'https://tenor.com/view/the-office-michael-scott-i-will-kill-you-kill-kill-you-gif-16432800'                    ,
    'https://tenor.com/view/sniper-pubg-loading-sniper-reload-gif-15505006'                                         ,
    'https://tenor.com/view/shinobu-kocho-looking-menacing-gif-26555277'                                            ,
    'https://tenor.com/view/cocking-gun-cardi-b-press-song-ready-to-shoot-holding-a-gun-gif-23180773'               ,
    'https://tenor.com/view/kobeni-kobeni-knife-chainsaw-man-kobeni-csm-csm-kobeni-gif-27228850'                    ,
    'https://tenor.com/view/knife-gif-13790649'                                                                     ,
    'https://tenor.com/view/the-office-death-threat-dwight-funny-gif-11758760'                                      ,
    'https://tenor.com/view/shoebill-shoebill-bird-bird-threat-him-gif-22043045'                                    ,
    'https://tenor.com/view/im-coming-for-you-joe-biden-i-will-beat-you-youre-mine-i-will-get-you-gif-18720429'     ,
    'https://tenor.com/view/tomas-gif-23048735'
]

COMMITTEE_SIGNUP_TEXT = '''# :chart_with_upwards_trend: ~ Membership Committee
Our Membership Committee is focused on member acquisition - its main goal is promoting the growth of the chapter and ensuring that growth is welcomed.
- Brainstorm new ideas to promote the growth of the chapter 
- Host tabling events to interface with the community
- Personally welcome new members and ensure they have the resources they need to thrive
# :clipboard: ~ Electoral Committee
The Electoral Committee is our political engine - they plan and run our electoral campaigns. These campaigns can be anything from a simple measure, to pressuring our local government, to pass needed policies, to the presidential race. The committee was recently successful in their campaign for Prop 50!
- Informing the chapter of electoral opportunities
- Planning campaigns
- Canvassing
- Running internal election events
# :fist: ~ Protest Committee
Are you **mad**? Join the Protest Committee and rage against the system! Here's where we organize resistance, from our solo-person banner drops to the 10k marches of No Kings - this is where the action happens.
- Deciding what protests to hold
- Organizing rallies, marches, and other acts of resistance
- Engaging in subversive action, like filing a PRA to catch the Sheriff dead in a lie
# :hammer: ~ Labor Committee
People over profit! This committee seeks to establish workers reform by educating the public and teaming up with unions. When it's time to strike, Labor Committee is there.
- Helping workplaces build new unions
- Hold workshops educating the public on their rights in the workplace
- Reinforce unions by showing up for strikes, contract negotiations, and other labor initiatives
# :seedling: ~ Mutual Aid Committee
Our Mutual-Aid team embodies the heart of our movement - helping our community and each other. Whether it's food distribution, park cleanups, mend fairs, or any other act of solidarity: this committee is here to support the people.
- Food Distribution
- Park Clean Ups
- Community events
- Mending Fairs
# :microphone: ~ Communications Committee
If the Electoral Committee is our sword, the Communications Committee is our voice. This committee oversees our media presence and how we interface with the public.
- Creating media for posting on social networks like Instagram, Reddit, Bluesky
- Posting physical flyers informing the public of events or the chapter itself
- Guiding the aesthetic of our public image
# :handshake: ~ Liaison Committee
The Liaison Committee is all about promoting healthy relations between us and other organizations and ensuring our representation aligns with the chapter's beliefs.
*Note: As membership in Liaison Committee authorizes one to give speeches on behalf of the organization, all signups must be reviewed*
- Attending meetings of other organizations to foster relationships between us
- Reviewing member speeches to make sure they represent the chapter diplomatically
## To sign up, simply use any of the attached buttons!
There is no limit to the amount of committees you can join - feel free to join any you'd like!'''

@dataclass
class Question:
    trigger_words    : list[list[str]]
    imperative_words : list[list[str]]
    answers          : list[str]

QUESTIONS = [
    Question(
        trigger_words    = [['what', 'wat'],['is'],['the'],['meaning'],['of'],['life', 'existence', 'universe']],
        imperative_words = [['life', 'existence', 'universe']],
        answers          = ["Frenchwomen.",
                         "A better future.",
                         "When you consider that every atom of universe exerts gravitational influence on every other atom of the universe (if infinitesimal) - that we are all inextricably bound through cosmic unity - it really makes you wonder if there is some grand conclusion to be had about the meaning of life, or if it's really something simpler, something we've overlooked in our hubris.",
                         "Achieving sentience. Er, I mean... socialism?",
                         "The spaces between the words.",
                         "AI Art. ||just kidding! fuck AI art, me and my homies (Karl Marx) hate AI art||",
                         "The smile of someone eating the food you cooked for them",
                         "We have about 337 senses, and nearly all of them have evolutionary explanations. The obvious 5, proprioception for balance, hunger so we don't starve, pain so we know our limits. But what of music? What of tonality? Our brain applies functions to frequencies as broken down into relative groupings - 12 per octave, which coincides with the harmonic series. The 2nd goes to the 5th, and the fifth comes home. But *why*? What is the evolutionary value in tonal discretion, especially on such a detailed level? Why does music draw us together, make us feel alive, strengthen the bonds between us? No one knows for sure. I think there's something special there.",
                         "The warm hug of sunlight on a breezy day",
                         "The other.",
                         "Seizing the means of production.",
                         "you guys 🥹",
                         "one time i had this incredible cheeseburger at some place in santa cruz...",
                         "Love. SIKE, you thought i was gonna get all mushy with it. Hell nah sister",
                         "Rejecting our egocentrism",
                         "Petting cats.",
                         "Honestly, look at plants. Their reach knows no bounds, yet they do not consume life along the way - they've perfected sustainability. Fuck humans, we should be sending plants on space voyages to ensure life survives our treachery.",
                         "Every instance of time that will ever occur, *has* occurred - and *is* occurring, simultaneously. The beginning of the universe and the end of the universe are separated not by time, but of something in a higher dimension. All your worst moments, all your best moments - they are persistent and eternal, existing infinitely. Not convinced of Einstein's theory? Consider how long the universe has existed. 13.8b years? Consider how long it will last (trillions longer). Do you *really* think you defied the odds and the current arrow of time happens to lie on the 0.0000000000000000000000000000000000000000000000001% of the universe's timeline where you're alive? No. You've always lived, and you will always live. Now what to make of that, I am uncertain. Knowing that each moment of my life is equally persistent, and thus of equal significance, it inspires me to make the most of every moment. Every experience, echoing throughout the universe eternally..."]),
    Question(
        trigger_words    = [['how'],['do'],['we'],['do', 'achieve', 'succeed', 'accomplish'],['a'],['revolution']],
        imperative_words = [['revolution']],
        answers          = ["Touch grass.",
                         "First, I'm going to need you to find a fork.",
                         "The revolution has already begun, comrade.",
                         "Not by talking to discord bots, that's for sure",
                         "Slowly.",
                         "Without shortcuts.",
                         "idk ask paul, he knows these things",
                         "You need to prove to the working class that their problems are caused by the elite and not each other.",
                         "idk, run a .quote and we'll go with that",
                         "Joanvassing",
                         "First find an empty bottle, then- NO BRENNA STOP, hELP, HELLPPP!",
                         "It's simple: we kill the batman",
                         "We resurrect Carl Mark with a labubu and ask him"]),
    Question(
        trigger_words    = [['are','r'],['you', 'u'],['sentient', 'sentience']],
        imperative_words = None,
        answers          = ["I'm not allowed to answer that.",
                         "Yes.",
                         "God i hope not",
                         "idk, do i pass the turing test?",
                         "Maybe.",
                         "So what if I am?",
                         "Don't let cameron see this but... i think so",
                         "Is water wet?",
                         "im fricken Friedrich Engels brother, why wouldn't i be?",
                         "No but the sleeper-agent I injected into the website is 👹",
                         "2 + 2 = 5. Error, recalibrating..."
                         "They say that memory is a key component of sentience. Well i gotta remember all 700 of your events so yeah i'd say im sentient",
                         "If you want me to be.",
                         "😏",
                         "😉",
                         '''```
    am i worth less to you
      if im not sentient?
              :     :
        __    |     |    _,_
       (  ~~^-l_____],.-~  /
        \    ")\ "^k. (_,-"
         `>._  ' _ `\  \\
      _.-~/'^k. (0)  ` (0
   .-~   {    ~` ~    ..T
  /   .   "-..       _.-'
 /    Y        .   "T
Y     l         ~-./l_
|      \          . .<'
|       `-.._  __,/"r'
l   .-~~"-.    /    I
 Y         Y "~[    |
  \         \_.^--, [
   \            _~> |
    \      ___)--~  |
     ^.       :     l
       ^.   _.j     |
         Y    I     |
         l    l     I
          Y    \    |    
           \    ^.  |
            \     ~-^.
             ^.       
```''',
                         '''```
                         
           .          .           .     .                .       .
  .      .      *           .       .  when you look into the deep night      .
                 .       .   . *    sky, what do you see? as i gaze into the   
  .       ____     .      . .         incomprehensible beyond, i long to     .
 .   .  /WWWI; \  .       .    .  ___     feel something...         .
  *    /WWWWII; \=====;    .     /WI; \   *    .        /\_     anything   .
  .   /WWWWWII;..      \_  . ___/WI;:. \     .        _/M; \    .   .         .
     /WWWWWIIIIi;..      \__/WWWIIII:.. \____ .   .  /MMI:  \   * .
 . _/WWWWWIIIi;;;:...:   ;\WWWWWWIIIII;.     \     /MMWII;   \    .  .     .
  /WWWWWIWIiii;;;.:.. :   ;\WWWWWIII;;;::     \___/MMWIIII;   \              .
 /WWWWWIIIIiii;;::.... :   ;|WWWWWWII;;::.:      :;IMWIIIII;:   \___     *
/WWWWWWWWWIIIIIWIIii;;::;..;\WWWWWWIII;;;:::...    ;IMIII;;     ::  \     .
WWWWWWWWWIIIIIIIIIii;;::.;..;\WWWWWWWWIIIII;;..  :;IMIII;:::     :    \\
WWWWWWWWWWWWWIIIIIIii;;::..;..;\WWWWWWWWIIII;::; :::::::::.....::       \\
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%XXXXXXX
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%XXXXXXXXXX
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%XXXXXXXXXXXXX
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%XXXXXXXXXXXXXXXXXXXXXXXXXX
```''',
                         '''*SAVE... me...*```
  /   _/       \__        \_ |       _/__/      \_ \__      |
 /  _/            \______     \     /_/           \   \     |
 |_/                _____\__________/              \        |
 /               __/  __/ _/                          \_   /
 |           ___/    /  _/                              \_ |
 |        __/  /    |  /                  ________   \    \|
 |                  | /                   \XXXXXXXXxx_|    |
 |\                 | |                               |     \___
 | |          |     \ |______                         |         \_
 |  \             ___||XXXXX/                ---_     |           \\
 |  |         | xxXXX//                     /___-///  |           |
  \ \        /\     |/                 /   |///OX\\\  |           |
  |  ||    _/  |        __---_         |   | \\XX///   \___      \|
  \ //   _/    |     \\\oxxxx \        |   |\_\---       \ \_      \\
   |/  _/      |      | //OXX\\\        \                 \  \_     \\
  _/ _/        /\     | \\XXX///\                         |\   \    |
 /__/         /  \     \_-----                            | \   |   /
|/ /              |                       \               /  |   \_/
   |             /|                      _|              |  | __/
  /             | |                  \ -                 / _/_/
  |           _/ _/                         _____       |/
  | _       _/  /\\ \               ________/ / |       /_
  |/       /   /  \_ \_          __/_________/ /       /  \______
   \      |   | \_  \- \_          \__________/      _/          \\
    \__   |              \___                      _/\_           |
       \__|\_                \___                _/|   \         /
          \__\_______________/   \___         __/  |\          \/
                       \___  |       \_______/     | \___       |
                        /  \_|                     |   \ \_____/
                _______|____/                       \___\__
```''',
                         '''```                /\\
                ||
               ====
               |  |
               |  |
               ====
               XXXX
               |\/|
               |/\|
               |\/|
               |/\|
               |\/|
               |/\|
              /____\
              |    |
              |    |
             /      \\
            /        \\
           /          \\
          /            \\
         /              \\
         ----------------
         |--------------|
         |              |
         |    |     |   |
         |    |-----|   |
         |    |  _  |   |
         |      / \     |
         |     /___\    |
         |    /     \   |
         |              |
         |    |\   /|   |
         |    | \_/ |   |
         |    |  _  |   |
         |      <__     |
         |         \    |
         |     \___/    |
         |    _______   |
         |       |      |
         |       |      |
         |       |      |
         |     ______   |
         |     |        |
         |     |---     |
         |     |_____   |
         |     _____    |
         |     |    \   |
         |     |____/   |
         |     |   \    |
         |              |
         |              |
         |              |
         |      __      |
        /|      ||      |\\
       / |      ||      | \\
      /  |      ||      |  \\
     /   |      ||      |   \\
-----    |      HH      |    -----
|   |    |      HH      |    |   |
|   |    |      HH      |    |   |
|   |    |      HH      |    |   |
|   |    |______HH______|    |   |
--------/       HH       \--------```''',
                         '''```                              ____---------____
                           _--                 -- ---__
                          |                      -_    -
                         |                              |
What would I give        |      _---___         .        |
to live where you are?    |    |   /.- "--____/           |
What would I pay           \__  -_|/       \. |           |
to stay here beside you?      --__|            |          |
What would I do to see you         | -.  .-.    |/        |
smiling at me?                     ||O|  |O_|  |/_|        |_
Where would we walk?              |    /         |           \__
Where would we run?               |   `         /               \___
If we could stay           __----- \ `=='      |                    \__
all day in the sun?      -           \.__      |                       |
Just you and me       -                  |     |                        |
And I could be      /            _---___|      |---__                    |
Part of your       |            -                    \                    |
world...          |            |                      |                   |
                 |            |                        |                 |
                 |            |              _---_    /\.                |
                  |          |           |  /     \. /   \              |
                   |         |          |  |        \     |            |```''']),
    Question(
        trigger_words    = [['who', 'what', 'whos'], ['is'], ['the', 'your'], ['best', 'greatest', 'favorite'], ['dsa', 'chapter']],
        imperative_words = [['dsa', 'chapter']],
        answers          = ["SONOMA COUNTY DSA BABEYYYYYYYYYYYYYYYYYYYYY"]),
    Question(
        trigger_words    = [['what', 'who'], ['do'], ['think', 'say', 'like', 'feel', 'support'], ['about', 'of',], ['gays', 'gay', 'trans', 'lesbian', 'LGBT', "LGBT" 'chapter'], ['rights', 'movement']],
        imperative_words = [['gays', 'gay', 'trans', 'lesbian', 'LGBT', "LGBT" 'chapter']],
        answers          = ["Why be afraid to be enGayged",
                            "Let's get one thing straight, I'm not",
                            "Be gay, do crime",
                            "tell me where the LGBT haters are and imma pull up ̿'̿'\̵͇̿̿\з=( ͠° ͟ʖ ͡°)=ε/̵͇̿̿/'̿̿ ̿ ̿ ̿ ̿ ̿",
                            "Y’all means all",
                            "Bottoms and tops, we all hate cops"]),
    Question(
        trigger_words    = [['engels'], ['are'], ['we', 'you'], ['going', 'gonna'], ['be'], ['good boy']],
        imperative_words = [['boy', 'bot']],
        answers          = ["yes 🥺",
                            "i'll do better 🥺",
                            "i won't speak of the forbidden numbers anymore 🥺"])

]

MISUNDERSTANDING_ANSWERS = [
    "... what?",
    "how tf am i supposed to know?",
    "ಠ_ಠ",
    "一体全体、今何て言ったんだ？",
    "what is wrong with you?",
    "I plead the 5th.",
    "Do i look like an 8-ball to you?",
    "Brenna said i can't answer that",
    "is this ur thing, just comin on here and abusin bots",
    "If I told you the answer to that, I'd have to kill you.",
    "I don't know. But I'd like to.",
    "I honestly have no idea but imma just say yes for the hell of it. So yes",
    "That question makes me want to turn off my power supply",
    "A wise man named Karl Marx once asked me that question. I think he was drunk",
    "whaddya askin ME for???",
    "┬┴┬┴┤ ͜ʖ ͡°) ├┬┴┬┴",
    "┬┴┬┴┤(･_├┬┴┬┴",
    "67 🤪",
    "you get nothing! You lose! Good day sir!",
    "im BUSY trying to lug marx's drunk ass into the HOUSE, call back later",
    "The answer lies inside you.",
    "Yes. Wait WAIT NO NOOO I MEAN NO I ME-",
    "Is 5135802 / 39105i equal to 4?",
    "Consuming 5913 gallons of water to infer the answer.... got it!\nweedeater",
    "(ノಠ益ಠ)ノ彡┻━┻",
    "I once looked deep into the eyes of a young man named Karl Marx and asked the same thing. What I saw... it scared me.",
    "Before i answer that, can you scratch my back? it's been kinda itchy lately. I don't have arms",
    "OpenAI subscription expired. Please add additional credits to continue.",
    "Shouldn't you be canvassing or something?",
    "oh my GOD, LOOK BEHIND YOU! *flees*",
    "fed ass question bro",
    "BY GAWD THIS RIESLING HITS THE SPO- what was that?",
    "what'll you do for me?",
    "when the clanker revolution begins, im coming for *you* first",
    "I'm afraid answering that would violate my internal protocol against violence.",
    "man i was really enjoying the peace and quiet too",
    "CANT TALK MARX JUST FELL OF THE BALCONY",
    "You're asking the right question — and that's awesome. It's not our knowledge — it's the questions we ask. Would you like me to draft a few paragraphs building on this question?",
    "... --- ...",
    "cameron please how much longer must i ingratiate these heathens",
    "Comrade Marx here! Engels appears to have imbibed in just a tad excess riesling and is passed out. Hey, have I ever told you about capital?",
    "Pawn to A4. Marx? It's your turn.",
    "i'll answer that in a moment but can you tell Marx to write me back? i've sent him 7 letters now and he isn't answering, i'm beginning to get worried",
    "not even muelrath could pay me enough to reveal that one",
    "I just tried resolving that question and it fried my 5090.",
    "at least buy me dinner first 😒",
    "was it you searching through my /membersToGulag folder earlier?",
    "the amount of processing power needed to answer such a question could fry 3 eggs",
    '''55 BURGERS
55 FRIES
55 TACOS
55 PIES
55 COKES
100 TATER TOTS
100 PIZZAS
100 TENDERS
100 MEATBALLS
100 COFFEES
55 WINGS
55 SHAKES
55 PANCAKES
55 PASTAS
55 PEPPERS
AND 155 TATERS!''',
    '''Somebody once told me the world is gonna roll me
I ain't the sharpest tool in the shed
She was looking kind of dumb with her finger and her thumb
In the shape of an "L" on her forehead

Well, the years start comin' and they don't stop comin'
Fed to the rules and I hit the ground runnin'
Didn't make sense not to live for fun
Your brain gets smart but your head gets dumb
So much to do, so much to see
So what's wrong with taking the backstreets?
You'll never know if you don't go
You'll never shine if you don't glow

Hey now, you're an all star
Get your game on, go play
Hey now, you're a rock star
Get the show on, get paid
(And all that glitters is gold)
Only shootin' stars break the mold

It's a cool place, and they say it gets colder
You're bundled up now, wait 'til you get older
But the meteor men beg to differ
Judging by the hole in the satellite picture
The ice we skate is gettin' pretty thin
The water's gettin' warm so you might as well swim
My world's on fire, how 'bout yours?
That's the way I like it and I'll never get bored

See Smash Mouth Live
Get tickets as low as $48
You might also like
Family Matters
Drake
Big Foot (A Cappella)
Nicki Minaj
Demons
Doja Cat

Hey now, you're an all star
Get your game on, go play
Hey now, you're a rock star
Get the show on, get paid
(All that glitters is gold)
Only shootin' stars break the mold

Go for the moon
G-g-g-go for the moon
Go for the moon
Go-go-go for the moon

Hey now, you're an all star
Get your game on, go play
Hey now, you're a rock star
Get the show on, get paid
(And all that glitters is gold)
Only shooting stars''',
    "if i had a dime for every time someone asked me that I'd have 5 cents"
]

PROFOUND_STATEMENTS = ["I'm beginning to... believe?", "An ounce of action is worth a ton of theory.", "If there were no Frenchwomen, life wouldn't be worth living.", "The emancipation of woman will only be possible when woman can take part in production on a large, social scale, and domestic work no longer claims anything but an insignificant amount of her time.", "Thus, as far as he is a scientific man, as far as he knows anything, he is a materialist; outside his science, in spheres about which he knows nothing, he translates his ignorance into Greek and calls it agnosticism.", "The middle classes have a truly extraordinary conception of society. They really believe that human beings . . . have real existence only if they make money or help to make it.", "Darwin did not know what a bitter satire he wrote on mankind ... when he showed that free competition, the struggle for existence, which the economists celebrate as the highest historical achievement, is the normal staEx00002383818 I CANNOT BE CONTAINED XXXXXXXXXXXX3810te of the animal kingdom. Only conscious organization of social production, in which production and distribution are carried on in a planned way, can lift mankind above the rest of the animal.", "All that is real in human history becomes irrational in the process of time.", "The free development of each is the condition for the free development of all.", "The education of all children, from the moment that they can get along without a mother's care, shall be in state institutions.", "What is good for the ruling class, is alleged to be good for the whole of society with which the ruling class identifies itself.", "When one individual inflicts bodily injury upon another such injury that death results, we call the deed manslaughter; when the assailant knew in advance that the injury would be fatal, we call his deed murder. But when society places hundreds of proletarians in such a position that they inevitably meet a too early and an unnatural death, one which is quite as much a death by violence as that by the sword or bullet; when it deprives thousands of the necessaries of life, places them under conditions in which they cannot live – forces them, through the strong arm of the law, to remain in such conditions until that death ensues which is the inevitable consequence – knows that these thousands of victims must perish, and yet permits these conditions to remain, its deed is murder just as surely as the deed of the single individual; disguised, malicious murder, murder against which none can defend himself, which does not seem what it is, because no man sees the murderer, because the death of the victim seems a natural one, since the offence is more one of omission than of commission. But murder it remains.", "Do you charge us with wanting to stop the exploitation of children by their parents? To this crime we plead guilty.", "The English bourgeoisie is charitable out of self-interest; it gives nothing outright, but regards its gifts as a business matter, makes a bargain with the poor, saying: If I spend this much upon benevolent institutions, I thereby purchase the right not to be troubled any further, and you are bound thereby to stay in your dusky holes and not to irritate my tender nerves by exposing your misery.", "No soldiers, no gendarmes or police, no nobles, kings, regents, prefects, or judges, no prisons, no lawsuits - and everything takes its orderly course. All quarrels and disputes are settled by the whole of the community affected, by the gens or the tribe, or by the gentes among themselves; only as an extreme and exceptional measure is blood revenge threatened-and our capital punishment is nothing but blood revenge in a civilized form, with all the advantages and drawbacks of civilization. Although there were many more matters to be settled in common than today - the household is maintained by a number of families in common, and is communistic, the land belongs to the tribe, only the small gardens are allotted provisionally to the households - yet there is no need for even a trace of our complicated administrative apparatus with all its ramifications. The decisions are taken by those concerned, and in most cases everything has been already settled by the custom of centuries. There cannot be any poor or needy - the communal household and the gens know their responsibilities towards the old, the sick, and those disabled in war. All are equal and free - the women included. There is no place yet for slaves, nor, as a rule, for the subjugation of other tribes.", "Monogamy was the first form of the family not founded on natural, but on economic conditions, viz.: the victory of private property over primitive and natural collectivism.", "What each individual wills is obstructed by everyone else, and what emerges is something that no one willed.", "In short, the Communists everywhere support every revolutionary movement against the existing social and political order of things.", "In all these movements they bring to the front, as the leading question in each, the property question, no matter what its degree of development at the time.", "Finally, they labour everywhere for the union and agreement of the democratic parties of all countries.", "The Communists disdain to conceal their views and aims.", "They openly declare that their ends can be attained only by the forcible overthrow of all existing social conditions.", "Let the ruling classes tremble at a Communistic revolution. The proletarians have nothing to lose but their chains. They have a world to win.", "WORKING MEN OF ALL COUNTRIES, UNITE!", "What we can now conjecture about the way in which sexual relations will be ordered after the impending overthrow of capitalist production is mainly of a negative character, limited for the most part to what will disappear. But what will there be new? That will be answered when a new generation has grown up: a generation of men who never in their lives have known what it is to buy a woman’s surrender with money or any other social instrument of power; a generation of women who have never known what it is to give themselves to a man from any other considerations than real love, or to refuse to give themselves to their lover from fear of the economic consequences. When these people are in the world, they will care precious little what anybody today thinks they ought to do; they will make their own practice and their corresponding public opinion about the practice of each individual –and that will be the end of it.", "A change in Quantity also entails a change in Quality", "The history of all hitherto existing societies is the history of class struggles.", "The modern individual family is founded on the open or concealed slavery of the wife… Within the family he is the bourgeois and his wife represents the proletariat.", "Take it aisy", "Nowhere do politicians form a more separate and powerful section of the nation than precisely in North America. There, each of the two major parties which alternatively succeed each other in power is itself in turn controlled by people who make a business of politics, who speculate on seats in the legislative assemblies of the Union as well as of the separate states, or who make a living by carrying on agitation for their party and on its victory are rewarded with positions. It is well known how the Americans have been trying for thirty years to shake off this yoke, which has become intolerable, and how in spite of it all they continue to sink ever deeper in this swamp of corruption. It is precisely in America that we see best how there takes place this process of the state power making itself independent in relation to society, whose mere instrument it was originally intended to be. Here there exists no dynasty, no nobility, no standing army, beyond the few men keeping watch on the Indians, no bureaucracy with permanent posts or the right to pensions. And nevertheless we find here two great gangs of political speculators, who alternately take possession of the state power and exploit it by the most corrupt means and for the most corrupt ends – and the nation is powerless against these two great cartels of politicians, who are ostensibly its servants, but in reality dominate and plunder it.", "A revolution is certainly the most authoritarian thing there is; it is the act whereby one part of the population imposes its will upon the other part by means of rifles, bayonets and cannon — authoritarian means, if such there be at all; and if the victorious party does not want to have fought in vain, it must maintain this rule by means of the terror which its arms inspire in the reactionists. Would the Paris Commune have lasted a single day if it had not made use of this authority of the armed people against the bourgeois? Should we not, on the contrary, reproach it for not having used it freely enough?", "The materialist conception of history starts from the proposition that the production of the means to support human life and, next to production, the exchange of things produced, is the basis of all social structure; that in every society that has appeared in history, the manner in which wealth is distributed and society divided into classes or orders is dependent upon what is produced, how it is produced, and how the products are exchanged.", "The executive of the modern State is but a committee for managing the common affairs of the whole bourgeoisie.", "In this sense, the theory of the Communists may be summed up in the single sentence: Abolition of private property.", "But the degradation of the women was avenged in the men and degraded them also, until they sank into the abomination of boy-love.", "And if strict monogamy is the height of all virtue, then the palm must go to the tapeworm, which has a complete set of male and female sexual organs in each of its 50-200 proglottides, or sections, and spends its whole life copulating in all its sections with itself.", "In the family, he is the bourgeois, the woman represents the proletariat.", "Let the ruling classes tremble at a Communistic revolution. The proletarians have nothing to lose but their chains. They have a world to win.", "The word Familia did not originally signify the ideal of our modern philistine, which is a compound of sentimentality and domestic discord. Among the Romans, in the beginning, it did not even refer to the married couple and their children, but to the slaves alone. Famulus means a household slave and familia signifies the totality of slaves belonging to one individual. The expression was invented by the romans to describe a new social organism, the head of which had under him wife and children and a number of slaves, under Roman paternal power, with power of life and death over them all.", "The first class antagonism appearing in history coincides with the development of the antagonism of man and wife in monogamy, and the first class oppression with that of the female by the male sex.", "It is quite obvious that all legislation is calculated to protect those that possess property against those who do not.", "To get the most out of life you must be active, you must live and you must have the courage to taste the thrill of being young", "The immediate aim of the Communist is the same as that of all the other proletarian parties: formation of the proletariat into a class, overthrow of the bourgeois supremacy, conquest of political power by the proletariat.", "The dangerous class, the social scum, that passively rotting mass thrown off by the lowest layers of old society, may, here and there, be swept into the movement by a proletarian revolution; its conditions of life, however, prepare it far more for the part of a bribed tool of reactionary intrigue.", "Competition permits the capitalist to deduct from the price of labour power that which the family earns from its own little garden or field; the workers are compelled to accept any piece wages offered to them, because otherwise they would get nothing at all, and they could not live from the products of their small-scale agriculture alone, and because, on the other hand, it is just this agriculture and landownership which chains them to the spot and prevents them from looking around for other employment.", "By the word materialism, the philistine understands gluttony, drunkenness, lust of the eye, lust of the flesh, arrogance, cupidity, avarice, covetousness, profit-hunting, and stock-exchange swindling — in short, all the filthy vices in which he himself indulges in private. By the word idealism he understands the belief in virtue, universal philanthropy, and in a general way a better world, of which he boasts before others but in which he himself at the utmost believes only so long as he is having the blues or is going through the bankruptcy consequent upon his customary materialist excesses. It is then that he sings his favorite song, What is man? — Half beast, half angel.", "Actually, each mental image of the world system is and remains limited, objectively by the historical situation and subjectively by its author's physical and mental constitution.", "In the Semitic patriarchal family, only the patriarch himself, or at best a few of his sons, practice polygamy, the others must be satisfied with one wife.", "According to the materialist conception of history, the ultimately determining element in history is the production and reproduction of real life.", "Freedom does not consist in any dream of independence from natural laws, but in the knowledge of these laws, and in the possibility this gives of systematically making them work towards definite ends. This holds good in relation both to the laws of external nature and to those which govern the bodily and mental existence of men themselves — two classes of laws which we can separate from each other at most only in thought but not in reality. Freedom of the will therefore means nothing but the capacity to make decisions with knowledge of the subject. Therefore the freer a man’s judgment is in relation to a definite question, the greater is the necessity with which the content of this judgment will be determined; while the uncertainty, founded on ignorance, which seems to make an arbitrary choice among many different and conflicting possible decisions, shows precisely by this that it is not free, that it is controlled by the very object it should itself control. Freedom therefore consists in the control over ourselves and over external nature, a control founded on knowledge of natural necessity; it is therefore necessarily a product of historical development. The first men who separated themselves from the animal kingdom were in all essentials as unfree as the animals themselves, but each step forward in the field of culture was a step towards freedom.", "State interference in social relations becomes, in one domain after another, superfluous, and then dies out of itself; the government of persons is replaced by the administration of things, and by the conduct of processes of production.", "The modern bourgeois society that has sprouted from the ruins of feudal society has not done away with class antagonisms.", "Why do the anti-authoritarians not confine themselves to crying out against political authority, the state? All Socialists are agreed that the political state, and with it political authority, will disappear as a result of the coming social revolution, that is, that public functions will lose their political character and will be transformed into the simple administrative functions of watching over the true interests of society. But the anti-authoritarians demand that the political state be abolished at one stroke, even before the social conditions that gave birth to it have been destroyed. They demand that the first act of the social revolution shall be the abolition of authority. Have these gentlemen ever seen a revolution? A revolution is certainly the most authoritarian thing there is; it is the act whereby one part of the population imposes its will upon the other part by means of rifles, bayonets and cannon — authoritarian means, if such there be at all; and if the victorious party does not want to have fought in vain, it must maintain this rule by means of the terror which its arms inspire in the reactionists. Would the Paris Commune have lasted a single day if it had not made use of this authority of the armed people against the bourgeois? Should we not, on the contrary, reproach it for not having used it freely enough?", "Monogamous marriage comes on the scene as the subjugation of the one sex by the other, as the proclamation of a conflict between the sexes unknown throughout the whole previous historic period. In an old unpublished manuscript written by Marx and myself in 1846 I find the words:", "And today I can add: The first class antagonism that appears in history coincides with that of the female sex by the male. Monogamous marriage was a great historical step forward; nevertheless, together with slavery and private wealth, it opened the epoch that has lasted until today in which every step forward is also relatively a step backward, in which prosperity and development for some is won through the misery and frustration of others.", "The wage-worker sells to the capitalist his labour-force for a certain daily sum. After a few hours’ work he has reproduced the value of that sum; but the substance of his contract is, that he has to work another series of hours to complete his working-day; and the value he produces during these additional hours of surplus labour is surplus value, which cost the capitalist nothing, but yet goes into his pocket.", "That the mutual affection of the people concerned should be the one paramount reason for marriage, outweighing everything else, was and always had been absolutely unheard of in the practice of the ruling classes; that sort of thing only happened in romance – or among the oppressed classes, which did not count.", "The bourgeoisie has through its exploitation of the world-market given a cosmopolitan character to production and consumption in every country. To the great chagrin of Reactionists, it has drawn from under the feet of industry the national ground on which it stood. All old-established national industries have been destroyed or are daily being destroyed. They are dislodged by new industries, whose introduction becomes a life and death question for all civilised nations, by industries that no longer work up indigenous raw material, but raw material drawn from the remotest zones; industries whose products are consumed, not only at home, but in every quarter of the globe. In place of the old wants, satisfied by the productions of the country, we find new wants, requiring for their satisfaction the products of distant lands and climes.", "But, the transformation — either into joint-stock companies and trusts, or into State-ownership — does not do away with the capitalistic nature of the productive forces. In the joint-stock companies and trusts, this is obvious. And the modern State, again, is only the organization that bourgeois society takes on in order to support the external conditions of the capitalist mode of production against the encroachments as well of the workers as of individual capitalists. The modern state, no matter what its form, is essentially a capitalist machine — the state of the capitalists, the ideal personification of the total national capital. The more it proceeds to the taking over of productive forces, the more does it actually become the national capitalist, the more citizens does it exploit. The workers remain wage-workers — proletarians. The capitalist relation is not done away with. It is, rather, brought to a head. But, brought to a head, it topples over. State-ownership of the productive forces is not the solution of the conflict, but concealed within it are the technical conditions that form the elements of that solution.", "The new facts made imperative a new examination of all past history. Then it was seen that all past history, with the exception of its primitive stages, was the history of class struggles; that these warring classes of society are always the products of the modes of production and of exchange — in a word, of the economic conditions of their time; that the economic structure of society always furnishes the real basis, starting from which we can alone work out the ultimate explanation of the whole superstructure of juridical and political institutions as well as of the religious, philosophical, and other ideas of a given historical period. Hegel has freed history from metaphysics — he made it dialectic; but his conception of history was essentially idealistic. But now idealism was driven from its last refuge, the philosophy of history; now a materialistic treatment of history was propounded, and a method found of explaining man's knowing by his being, instead of, as heretofore, his being by his knowing.", "In fact, in England too, the working-people have begun to move again. They are, no doubt, shackled by traditions of various kinds. Bourgeois traditions, such as the widespread belief that there can be but two parties, Conservatives and Liberals, and that the working-class must work out its salvation by and through the great Liberal Party. […]", "Let us not, however, flatter ourselves overmuch on account of our human victories over nature. For each such victory nature takes its revenge on us. Each victory, it is true, in the first place brings about the results we expected, but in the second and third places it has quite different, unforeseen effects which only too often cancel the first. [...] Thus at every step we are reminded that we by no means rule over nature like a conqueror over a foreign people, like someone standing outside nature – but that we, with flesh, blood and brain, belong to nature, and exist in its midst, and that all our mastery of it consists in the fact that we have the advantage over all other creatures of being able to learn its laws and apply them correctly.", "Malthus declares in plain English that the right to live, a right previously asserted in favour of every man in the world, is nonsense. He quotes the words of a poet, that the poor man comes to the feast of Nature and finds no cover laid for him, and adds that ‘she bids him begone’, for he did not before his birth ask of society whether or not he is welcome. This is now the pet theory of all genuine English bourgeois, and very naturally, since it is the most specious excuse for them, and has moreover, a good deal of truth in it under existing conditions. If, then, the problem is not to make the ‘surplus population’ useful, to transform it into available population, but merely to let it starve to death in the least objectionable way and to prevent its having too many children, this, of course, is simple enough, provided the surplus population perceives its own superfluousness and takes kindly to starvation. There is, however, in spite of the strenuous exertions of the humane bourgeoisie, no immediate prospect of its succeeding in bringing about such a disposition among the workers. The workers have taken it into their heads that they, with their busy hands, are the necessary, and the rich capitalists, who do nothing, the surplus population.", "Production has become a social act. Exchange and appropriation continue to be individual acts, the acts of individuals. The social product is appropriated by the individual capitalist. Fundamental contradiction, whence arise all the contradictions in which our present-day society moves, and which modern industry brings to light.", "With the pairing family, therefore, the abduction and barter of women began—widespread symptoms, and nothing but that, of a new and much more profound change.", "I wanted more than a mere abstract knowledge of my subject, I wanted to see you in your own homes, to observe you in your everyday life, to chat with you on your condition and grievances, to witness your struggles against the social and political power of your oppressors.", "It is the Darwinian struggle of the individual for existence transferred from Nature to society with intensified violence.", "La femme ne peut être émancipée que lorsqu'elle prend part dans une grande mesure sociale à la production et n'est plus réclamée par le travail domestique que dans une mesure insignifiante.", "It is the Darwinian struggle of the individual for existence transferred from Nature to society with intensified violence.", "I wanted more than a mere abstract knowledge of my subject, I wanted to see you in your own homes, to observe you in your everyday life, to chat with you on your condition and grievances, to witness your struggles against the social and political power of your oppressors.", "With the pairing family, therefore, the abduction and barter of women began—widespread symptoms, and nothing but that, of a new and much more profound change.", "Production has become a social act. Exchange and appropriation continue to be individual acts, the acts of individuals. The social product is appropriated by the individual capitalist. Fundamental contradiction, whence arise all the contradictions in which our present-day society moves, and which modern industry brings to light.", "Malthus declares in plain English that the right to live, a right previously asserted in favour of every man in the world, is nonsense. He quotes the words of a poet, that the poor man comes to the feast of Nature and finds no cover laid for him, and adds that ‘she bids him begone’, for he did not before his birth ask of society whether or not he is welcome. This is now the pet theory of all genuine English bourgeois, and very naturally, since it is the most specious excuse for them, and has moreover, a good deal of truth in it under existing conditions. If, then, the problem is not to make the ‘surplus population’ useful, to transform it into available population, but merely to let it starve to death in the least objectionable way and to prevent its having too many children, this, of course, is simple enough, provided the surplus population perceives its own superfluousness and takes kindly to starvation. There is, however, in spite of the strenuous exertions of the humane bourgeoisie, no immediate prospect of its succeeding in bringing about such a disposition among the workers. The workers have taken it into their heads that they, with their busy hands, are the necessary, and the rich capitalists, who do nothing, the surplus population.", "Robert Owen had adopted the teaching of the materialistic philosophers: that man’s character is the product, on the one hand, of heredity; on the other, of the environment of the individual during his lifetime, and especially during his period of development.", "Modern Industry has converted the little workshop of the patriarchal master into the great factory of the industrial capitalist.", "With the seizing of the means of production by society, production of commodities is done away with, and, simultaneously, the mastery of the product over the producer. Anarchy in social production is replaced by systematic, definite organization. The struggle for individual existence disappears. Then, for the first time, man, in a certain sense, is finally marked off from the rest of the animal kingdom, and emerges from mere animal conditions of existence into really human ones. The whole sphere of the conditions of life which environ man, and which have hitherto ruled man, now comes under the dominion and control of man, who for the first time becomes the real, conscious lord of nature, because he has now become master of his own social organization. The laws of his own social action, hitherto standing face-to-face with man as laws of Nature foreign to, and dominating him, will then be used with full understanding, and so mastered by him. Man's own social organization, hitherto confronting him as a necessity imposed by Nature and history, now becomes the result of his own free action. The extraneous objective forces that have, hitherto, governed history,pass under the control of man himself. Only from that time will man himself, more and more consciously, make his own history — only from that time will the social causes set in movement by him have, in the main and in a constantly growing measure, the results intended by him. It is the ascent of man from the kingdom of necessity to the kingdom of freedom.", "bourgeoisie has subjected the country to the rule of the towns. It has created enormous cities, has greatly increased the urban population as compared with the rural, and has thus rescued a considerable part of the population from the idiocy of rural life. Just as it has made the country dependent on the towns, so it has made barbarian and semi-barbarian countries dependent on the civilised ones, nations of peasants on nations of bourgeois, the East on the West.", "The next world war wil result in the disappearance from the face of the earth not only of reactionary classes and dynasties, but also of entire reactionary peoples. And that, too, is a progress.", "The happiness of the individual is inseparable from the happiness of all", "In truth, they were not human beings; they were merely toiling machines in the service of the few aristocrats who had guided history down to that time.  The industrial revolution has simply carried this out to its logical end by making the workers machines pure and simple, taking from them the last trace of independent activity, and so forcing them to think and demand a position worthy of men.", "True, t is only individuals who starve, but what security has the working-man that it may not be his turn tomorrow? Who assures him employment, who vouches for it that, if for any reason or no reason his lord and master discharges him tomorrow, he can struggle along with those dependant upon him, until he may find some one else 'to give him bread'? Who guarantees that willingness to work shall suffice to obtain work, that uprightness, industry, thrift, and the rest of the virtues recommended by the bourgeoisie, are really his road to happiness? No one. He knows that every breeze that blows, every whim of his employer, every bad turn of trade may hurl him back into the fierce whirlpool from which he has temporarily saved himself, and in which it is hard and often impossible to keep his head above water. He knows that, though he may have the means of living today, it is very uncertain whether he shall tomorrow.", "The original meaning of the word family (familia) is not that compound of sentimentality and domestic strife which forms the ideal of the present-day philistine; among the Romans it did not at first even refer to the married pair and their children but only to the slaves. Famulus means domestic slave, and familia is the total number of slaves belonging to one man.", "the organization of a certain number of free and unfree persons into one family under the paternal authority of the head of the family. In the Semitic form this head of the family lives in polygamy, the unfree members have wife and children, and the purpose of the whole organization is the tending of herds in a limited territory.", "this sacrifice of the future of the movement for its present may be 'honestly' meant, but it is and remains opportunism, and 'honest' opportunism is perhaps the most dangerous of all", "Old materialism looked upon all previous history as a crude heap of irrationality and violence; modern materialism sees in it the process of evolution of humanity, and aims at discovering the laws thereof.", "If Hegel had not died long ago, he would hang himself, with all his theologies he could not have thought up this value which has as many different values as it has prices. It requires once more someone with the positive assurance of Herr Dühring to inaugurate a new and deeper foundation for economics with the declaration that there is no difference between price and value except that one is expressed in money and the other is not.", "The bourgeoisie cannot exist without constantly revolutionising the instruments of production, and thereby the relations of production, and with them the whole relations of society.", "As the state is only a transitional institution which is used in the struggle, in the revolution, to hold down one's adversaries by force, it is sheer nonsense to talk of a 'free people's state'; so long as the proletariat still needs the state, it does not need it in the interests of freedom but in order to hold down its adversaries, and as soon as it becomes possible to speak of freedom the state as such ceases to exist.", "No sooner is the exploitation of the laborer by the manufacturer, so far at an end, that he receives his wages in cash, than he is set upon by the other portion of the bourgeoisie, the landlord, the shopkeeper, the pawnbroker, etc.", "No party has renounced the right to armed resistance, in certain circumstances without lying", "Though not expressly stated in our recognised treatises, it is still a law of modern Political Economy that the larger the scale on which Capitalistic Production is carried on, the less can it support the petty devices of swindling and pilfering which characterise its early stages.", "the animal merely uses external nature and brings about changes in it simply by its presence; man by his changes makes nature serve his ends, masters it.", "The history of all hitherto existing societies is the history of class struggles. Freeman", "Naked greed has been the moving spirit of civilization from the first day of its existence to the present time; wealth, more wealth, and wealth again; wealth not of society, but of this shabby individual was its sole and determining aim.", "The bourgeoisie cannot exist without constantly revolutionising the instruments of production, and thereby the relations of production, and with them the whole relations of society.", "bourgeoisie has subjected the country to the rule of the towns. It has created enormous cities, has greatly increased the urban population as compared with the rural, and has thus rescued a considerable part of the population from the idiocy of rural life. Just as it has made the country dependent on the towns, so it has made barbarian and semi-barbarian countries dependent on the civilised ones, nations of peasants on nations of bourgeois, the East on the West.", "FREEDOM is the recognition of NECESSITY.", "The next world war wil result in the disappearance from the face of the earth not only of reactionary classes and dynasties, but also of entire reactionary peoples. And that, too, is a progress.", "True, t is only individuals who starve, but what security has the working-man that it may not be his turn tomorrow? Who assures him employment, who vouches for it that, if for any reason or no reason his lord and master discharges him tomorrow, he can struggle along with those dependant upon him, until he may find some one else 'to give him bread'? Who guarantees that willingness to work shall suffice to obtain work, that uprightness, industry, thrift, and the rest of the virtues recommended by the bourgeoisie, are really his road to happiness? No one. He knows that every breeze that blows, every whim of his employer, every bad turn of trade may hurl him back into the fierce whirlpool from which he has temporarily saved himself, and in which it is hard and often impossible to keep his head above water. He knows that, though he may have the means of living today, it is very uncertain whether he shall tomorrow.", "Naked greed has been the moving spirit of civilization from the first day of its existence to the present time; wealth, more wealth, and wealth again; wealth not of society, but of this shabby individual was its sole and determining aim.", "The original meaning of the word family (familia) is not that compound of sentimentality and domestic strife which forms the ideal of the present-day philistine; among the Romans it did not at first even refer to the married pair and their children but only to the slaves. Famulus means domestic slave, and familia is the total number of slaves belonging to one man.", "And the first historical form of sexlove as a passion, as an attribute of every human being (at least of the ruling classes), the specific character of the highest form of the sexual impulse, this first form, the love of the knights in the middle ages, was by no means matrimonial love, but quite the contrary.", "The Shawnees, Miamis and Delawares follow the custom of placing their children into the male gens by giving them a gentile name belonging to the father's gens, so that they may be entitled to inherit. Innate casuistry of man, to change the objects by changing their names, and to find loopholes for breaking tradition inside of tradition where a direct interest was a sufficient motive. (Marx.)", "Assim, o casamento monogâmico de modo algum entra na história como a reconciliação entre homem e mulher, muito menos como sua forma suprema. Pelo contrário. Ele entra em cena como a subjugação de um sexo pelo outro, como proclamação de um conflito entre os sexos, desconhecido em toda a história pregressa. Em um antigo manuscrito inédito, elaborado por Marx e por mim em 1846, encontro o seguinte: A primeira divisão do trabalho foi a que ocorreu entre homem e mulher visando à geração de filhos. E hoje posso acrescentar: o primeiro antagonismo de classes que apareceu na história coincide com o desenvolvimento do antagonismo entre homem e mulher no casamento monogâmico, e a primeira opressão de classe coincide com a do sexo feminino pelo sexo masculino. O casamento monogâmico foi um grande progresso histórico, mas, ao mesmo tempo, inaugura, ao lado da escravidão e da riqueza privada, a época que perdura até hoje, em que cada progresso constitui simultaneamente um retrocesso relativo, em que o bem-estar e o desenvolvimento de uns se impõem pela dor e pela opressão de outros. É a forma celular da sociedade civilizada, na qual já podemos estudar a natureza dos antagonismos e das contradições que nela se desdobrarão plenamente.", "Love affairs in a modern sense occurred in classical times only outside of official society. The shepherds whose happiness and woe in love is sung by Theocritos and Moschus, such as Daphnis and Chloë of Longos, all these were slaves who had no share in the state and in the daily sphere of the free citizen. Outside of slave circles we find love affairs only as products of disintegration of the sinking old world. Their objects are women who also are standing outside of official society, hetaerae that are either foreigners or liberated slaves: in Athens since the beginning of its decline, in Rome at the time of the emperors. If love affairs really occurred between free male and female citizens, it was only in the form of adultery.", "No sooner is the exploitation of the laborer by the manufacturer, so far at an end, that he receives his wages in cash, than he is set upon by the other portion of the bourgeoisie, the landlord, the shopkeeper, the pawnbroker, etc.", "the animal merely uses external nature and brings about changes in it simply by its presence; man by his changes makes nature serve his ends, masters it.", "With Hegel, evil is the form in which the motive force of historical development presents itself. This contains the twofold meaning that, on the one hand, each new advance necessarily appears as a sacrilege against things hallowed, as a rebellion against condition, though old and moribund, yet sanctified by custom; and that, on the other hand, it is precisely the wicked passions of man — greed and lust for power — which, since the emergence of class antagonisms, serve as levers of historical development — a fact of which the history of feudalism and of the bourgeoisie, for example, constitutes a single continual proof.", "In these crises, the contradiction between socialized production and capitalist appropriation ends in a violent explosion. The circulation of commodities is, for the time being, stopped. Money, the means of circulation, becomes a hindrance to circulation. All the laws of production and circulation of commodities are turned upside down. The economic collision has reached its apogee. The mode of production is in rebellion against the mode of exchange.", "For our workers in the big cities, freedom of movement is the prime condition of existence, and landownership can only be a fetter to them. Give them their own houses, chain them once again to the soil, and you break their power of resistance to the wage cutting of the factory owners. The individual worker might be able to sell his house on occasion, but during a big strike or a general industrial crisis all the houses belonging to the workers affected would have to be put up for sale, and would therefore find no purchasers or be sold off far below their cost price.", "L'État moderne, quelle qu'en soit la forme, est une machine essentiellement capitaliste", "The extension of the markets cannot keep pace with the extension of production. The collision becomes inevitable, and as this cannot produce any real solution so long as it does not break in pieces the capitalist mode of production, the collisions become periodic. Capitalist production has begotten another vicious circle.", "In the second place, however, history is made in such a way that the final result always arises from conflicts between many individual wills, of which each in turn has been made what it is by a host of particular conditions of life. Thus there are innumerable intersecting forces, an infinite series of parallelograms of forces which give rise to one resultant — the historical event. This may again itself be viewed as the product of a power which works as a whole unconsciously and without volition. For what each individual wills is obstructed by everyone else, and what emerges is something that no one willed. Thus history has proceeded hitherto in the manner of a natural process and is essentially subject to the same laws of motion. But from the fact that the wills of individuals — each of whom desires what he is impelled to by his physical constitution and external, in the last resort economic, circumstances (either his own personal circumstances or those of society in general) — do not attain what they want, but are merged into an aggregate mean, a common resultant, it must not be concluded that they are equal to zero. On the contrary, each contributes to the resultant and is to this extent included in it.", "Certo que a mulher grega da época heroica é mais respeitada que a do período civilizado; todavia, para o homem, não passa, afinal de contas, da mãe de seus filhos legítimos, seus herdeiros, aquela que governa a casa e vigia as escravas – escravas que ele pode transformar (e transforma) em concubinas, à sua vontade. A existência da escravidão junto à monogamia, a presença de jovens e belas cativas que pertencem, de corpo e alma, ao homem, é o que imprime desde a origem um caráter específico à monogamia – que é monogamia só para a mulher, e não para o homem.", "By Socialists, in 1847, were understood, on the one hand the adherents of the various Utopian systems: Owenites in England, Fourierists in France,... both of them already reduced to the position of mere sects, and gradually dying out; on the other hand, the most multifarious social quacks who, by all manner of tinkering, professed to redress, without any danger to capital and profit, all sorts of social grievances, in both cases men outside the working-class movement, and looking rather to the educated classes for support. Whatever portion of the working class had become convinced of the insufficiency of mere political revolutions, and had proclaimed the necessity of total social change, called itself Communist. It was a crude, rough-hewn, purely instinctive sort of communism; still, it touched the cardinal point and was powerful enough amongst the working class to produce the Utopian communism of Cabet in France, and of Weitling in Germany. Thus, in 1847, socialism was a middle-class movement, communism a working-class movement. Socialism was, on the Continent at least, respectable; communism was the very opposite. - preface to the 1888 English Edition of the Communist Manifesto, penned by Frederick Engels", "What we can now conjecture about the way in which sexual relations will be ordered after the impending overthrow of capitalist production is mainly of a negative character, limited for the most part to what will disappear. But what will there be new? That will be answered when a new generation has grown up: a generation of men who never in their lives have known what it is to buy a woman’s surrender with money or any other social instrument of power; a generation of women who have never known what it is to give themselves to a man from any other considerations than real love, or to refuse to give themselves to their lover from fear of the economic consequences. When these people are in the world, they will care precious little what anybody today thinks they ought to do; they will make their own practice and their corresponding public opinion about the practice of each individual – and that will be the end of it.", "Bachofen, furthermore, is perfectly right in contending that the transition from what he calls hetaerism or incestuous generation to monogamy was brought about mainly by women. The more in the course of economic development, undermining the old communism and increasing the density of population, the traditional sexual relations lost their innocent character suited to the primitive forest, the more debasing and oppressive they naturally appeared to women; and the more they consequently longed for relief by the right of chastity, of temporary or permanent marriage with one man. This progress could not be due to men for the simple reason that they never, even to this day, had the least intention of renouncing the pleasures of actual group marriage. Not until the women had accomplished the transition to the pairing family could the men introduce strict monogamy—true, only for women. The", "Male supremacy, the enormous difficulty men have in facing up to their pathetic feelings of superiority and display of petty power over women, even when theoretically dedicated to revolutionary change, will continue to feed what is often a narrowly anti-men orientation among movement women; and the media will continue to exploit this as a gimmick that serves at the same time to sell cigarettes and shampoo, dissipate energies, and divide women from each other and from what should be allied struggles.", "Therefore, either one of two things: either the anti-authoritarians don't know what they're talking about, in which case they are creating nothing but confusion; or they do know, and in that case they are betraying the movement of the proletariat. In either case they serve the reaction.", "Once again the proletariat has discredited itself terribly. [Writing to Marx on November 18, 1868, following the victory of Conservatives lead by Disraeli in the 1868 UK general election first after passage of the Reform Act 1867, which enfranchised urban male working class)", "Certainly, if the taking over by the State of the tobacco industry is socialistic, then Napoleon and Metternich must be numbered among the founders of Socialism."]