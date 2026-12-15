# Third Party
from random import randint

from   pyairtable import Api
from pyairtable.formulas import AND, GTE, Field, match

# Local Modules
from Configuration import (AIRTABLE_API_KEY, AIRTABLE_BASE_ID, AIRTABLE_MEMBERS_TABLE_ID, AIRTABLE_TICKETS_TABLE_ID, AIRTABLE_VARIABLES_TABLE_ID,
                           AIRTABLE_QUOTES_TABLE_ID, AIRTABLE_CONFIGURATION_TABLE_ID, AIRTABLE_APPRECIATION_TABLE_ID, AIRTABLE_NOMINATION_TABLE_ID)
from   Models        import Quote
import Mutables

api = Api(AIRTABLE_API_KEY)

def update_members_table(members):
    table = api.table(AIRTABLE_BASE_ID, AIRTABLE_MEMBERS_TABLE_ID)

    records = table.all()

    existing_members = {}
    for record in records:
        existing_members[record['fields']['Username']] = record

    records_to_create = []
    records_to_patch  = []
    for member_username in members:
        member = members[member_username]

        record_fields = {
                          'Username'            : member.username,
                          'Nickname'            : member.nickname,
                          'Committees (Link)'   : member.committees,
                          'Organizations (Link)': member.organizations,
                          'Roles (Link)'        : member.roles,
                          'Avatar'              : member.avatar
                          }

        if member.relative_activity_level is not None:
            record_fields['Relative Activity'] = member.relative_activity_level
            record_fields['Activity'         ] = member.activity_level
            record_fields['Monthly Messages' ] = member.message_count

        if member_username in existing_members:

            record_id = existing_members[member_username]['id']
            record    = { 'id': record_id, 'fields': record_fields }

            records_to_patch.append(record)

        else:
            record = record_fields

            records_to_create.append(record)

    table.batch_create(records_to_create, typecast=True)
    table.batch_update(records_to_patch , typecast=True)

    return True

async def upload_record(table_id, record):
    table = api.table(AIRTABLE_BASE_ID, table_id)
    return table.create(record, typecast=True)

def upload_ticket(file_name, ticket_name, closer):
    table    = api.table(AIRTABLE_BASE_ID, AIRTABLE_TICKETS_TABLE_ID)
    response = table.create({ 'Name': ticket_name, 'Closer': closer }, typecast=True)

    with open(file_name, "rb") as f:
        file_bytes = f.read()

    table.upload_attachment(response['id'], 'File', file_name, content=file_bytes, content_type='text/plain')

async def get_quotes():

    try:
        quote_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_QUOTES_TABLE_ID)

        quote_records = quote_table.all()

        for record in quote_records:
            text        =     record['fields']['Quote'     ]
            number      =     record['fields']['Number'    ]
            user_id     = int(record['fields']['User ID'   ])
            message_id  = int(record['fields']['Message ID'])
            jump_url    =     record['fields']['Jump URL'  ]
            airtable_id =     record['id'    ]
            Mutables.quote_cache[number] = Quote(text, number, user_id, jump_url, airtable_id, message_id)

        print(f'Successfully retrieved {len(quote_records)} quotes!')

    except Exception as error:
        print(f'Failed to retrieve quotes: {error}')

def upload_quote(quote, user_id, message_id, jump_url):
    try:
        quote_table  = api.table(AIRTABLE_BASE_ID, AIRTABLE_QUOTES_TABLE_ID)
        quote_record = quote_table.create({ 'Quote': quote, 'User ID': str(user_id) , 'Message ID': str(message_id), 'Jump URL': jump_url, 'Variable': 'Quote'}, typecast=True)

        return quote_record

    except Exception as error:
        return {'error': error}

def delete_quote(quote):
    try:
        quote_table  = api.table(AIRTABLE_BASE_ID, AIRTABLE_QUOTES_TABLE_ID)
        response     = quote_table.delete(quote.airtable_id)

        del Mutables.quote_cache[quote.number]

    except Exception as error:
        return {'error': error}

async def get_calendar_tags():

    try:
        configuration_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_CONFIGURATION_TABLE_ID)

        configuration_record = configuration_table.first(formula=match({"Key": "Tags"}))

        return configuration_record['fields']['Array Value']

    except Exception as error:
        print(f'Failed to retrieve tags: {error}')
        return None

async def get_nominee(position, username, election):

    try:
        nomination_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_NOMINATION_TABLE_ID)

        nominee_record = nomination_table.first(formula=match({"Position": position, "Username": username, "Election": election}))

        return nominee_record

    except Exception as error:
        print(f'Failed to retrieve tags: {error}')
        return None

async def upload_nominee(position, username, name, election):

    try:
        nomination_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_NOMINATION_TABLE_ID)
        record = nomination_table.create({'Position': position, 'Username': username, 'Member': name, 'Status': 'Pending', "Election": election}, typecast=True)

        return record

    except Exception as error:
        return {'error': error}

async def update_nominee(position, username, election, update):

    try:
        nomination_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_NOMINATION_TABLE_ID)
        nominee_record = nomination_table.first(formula=match({"Position": position, "Username": username, "Election": election}))

        record = nomination_table.update(nominee_record["id"], {"Status": update} , typecast=True)

    except Exception as error:
        return {'error': error}

async def get_appreciation_records():

    try:
        appreciation_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_APPRECIATION_TABLE_ID)

        appreciation_records = appreciation_table.all(formula=match({"Processed": False}))

        return appreciation_records

    except Exception as error:
        print(f'Failed to retrieve tags: {error}')
        return None


async def retire_appreciation_records(records):
    try:
        appreciation_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_APPRECIATION_TABLE_ID)

        records_to_patch = []
        for record in records:
            fields = {'Processed': True}

            if record.get('error'):
                fields['Status'] = "Errored"
                fields['Note'  ] = record['error']
            else:
                fields['Status'] = "Posted"

            record_to_patch = {'id': record['id'], 'fields': fields}
            records_to_patch.append(record_to_patch)

            print(records_to_patch)

        return appreciation_table.batch_update(records_to_patch, typecast=True)

    except Exception as error:
        print(f'Failed to retire appreciation records: {error}')
        return None

async def get_filtered_records(table_id, query):

    try:
        table = api.table(AIRTABLE_BASE_ID, table_id)
        records = table.all(formula=match(query))

        return records

    except Exception as error:
        print(f'Failed to retrieve quotes: {error}')
        return None

async def get_banned_scope_ids():

    try:
        configuration_table = api.table(AIRTABLE_BASE_ID, AIRTABLE_CONFIGURATION_TABLE_ID)

        configuration_record = configuration_table.first(formula=match({"Key": "Banned Scope IDs"}))

        return configuration_record['fields']['Array Value']

    except Exception as error:
        print(f'Failed to retrieve tags: {error}')
        return None