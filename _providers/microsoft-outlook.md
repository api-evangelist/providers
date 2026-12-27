---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 862
  human_in_the_loop: 0
  name: Microsoft Outlook Agentic Access
  operation_count: 1507
  slug: microsoft-outlook-agentic-access
  summary_line: 1507 operations · 862 acting
api_count: 1
apis:
- description: JavaScript API for building Outlook add-ins that extend Outlook functionality with custom features, using the Office.js library and the Mailbox requirement set.
  name: Outlook Add-ins API
  slug: outlook-add-ins-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The admin.serviceAnnouncement API from Microsoft Outlook — 14 operation(s) for admin.serviceannouncement.
  name: Microsoft Outlook Admin.service Announcement API
  phrasing_intents:
  - id: admin.serviceAnnouncement.ListMessages
    intent: List service health messages
    question: What service health messages have been posted for my tenant?
  - id: admin.serviceAnnouncement.CreateMessages
    intent: Post a service health message
    question: How do I post a service health message to my tenant?
  - id: admin.serviceAnnouncement.GetMessages
    intent: Get a service health message
    question: What severity and category does a specific service message have?
  - id: admin.serviceAnnouncement.UpdateMessages
    intent: Update a service health message
    question: Can I change the severity of a service health message?
  - id: admin.serviceAnnouncement.DeleteMessages
    intent: Delete a service health message
    question: How do I remove a service health message from my tenant?
  - id: admin.serviceAnnouncement.messages.ListAttachments
    intent: List attachments on a service message
    question: Which attachments are attached to a service health message?
  - id: admin.serviceAnnouncement.messages.CreateAttachments
    intent: Add an attachment to a service message
    question: How do I attach a file to a service health message?
  - id: admin.serviceAnnouncement.messages.GetAttachments
    intent: Get an attachment on a service message
    question: What is the size and content type of one attachment on a service message?
  phrasing_ops: 24
  slug: microsoft-outlook-admin-serviceannouncement-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.chatMessage API from Microsoft Outlook — 26 operation(s) for chats.chatmessage.
  name: Microsoft Outlook Chats.chat Message API
  phrasing_intents:
  - id: chats.ListMessages
    intent: List messages in a chat
    question: What messages have been sent in a chat?
  - id: chats.CreateMessages
    intent: Send a message in a chat
    question: How do I post a message in a Teams chat?
  - id: chats.GetMessages
    intent: Get a chat message
    question: What does a specific chat message say?
  - id: chats.UpdateMessages
    intent: Edit a chat message
    question: Can I edit the text of a message I sent in a chat?
  - id: chats.DeleteMessages
    intent: Delete a chat message
    question: How do I delete a message from a chat?
  - id: chats.messages.ListHostedContents
    intent: List hosted content in a chat message
    question: Which files are hosted inside a chat message?
  - id: chats.messages.CreateHostedContents
    intent: Host a file in a chat message
    question: How do I attach a file to a chat message?
  - id: chats.messages.GetHostedContents
    intent: Get hosted content in a chat message
    question: What are the properties of a hosted content item in a chat message?
  phrasing_ops: 42
  slug: microsoft-outlook-chats-chatmessage-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The communications.onlineMeetingEngagementConversation API from Microsoft Outlook — 16 operation(s) for communications.onlinemeetingengagementconversation.
  name: Microsoft Outlook Communications.online Meeting Engagement Conversation API
  phrasing_intents:
  - id: communications.onlineMeetingConversations.ListMessages
    intent: List messages in a Viva Engage meeting conversation
    question: What has been said in a Viva Engage conversation about a meeting?
  - id: communications.onlineMeetingConversations.CreateMessages
    intent: Post a message in a meeting conversation
    question: How do I post a message in a Viva Engage conversation about a meeting?
  - id: communications.onlineMeetingConversations.GetMessages
    intent: Get a message in a meeting conversation
    question: Who wrote a particular message in a meeting conversation?
  - id: communications.onlineMeetingConversations.UpdateMessages
    intent: Edit a message in a meeting conversation
    question: How do I edit a message someone already posted in a meeting conversation?
  - id: communications.onlineMeetingConversations.DeleteMessages
    intent: Delete a message from a meeting conversation
    question: How do I delete a message from a Viva Engage conversation?
  - id: communications.onlineMeetingConversations.messages.GetConversation
    intent: Get the conversation a message belongs to
    question: Which Viva Engage conversation does a message belong to?
  - id: communications.onlineMeetingConversations.messages.ListReactions
    intent: List reactions on a meeting message
    question: Who reacted to a message in a meeting conversation?
  - id: communications.onlineMeetingConversations.messages.CreateReactions
    intent: React to a meeting message
    question: How do I like a message in a Viva Engage conversation?
  phrasing_ops: 28
  slug: microsoft-outlook-communications-onlinemeetingengagementconversation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The contacts.directoryObject API from Microsoft Outlook — 28 operation(s) for contacts.directoryobject.
  name: Microsoft Outlook Contacts.directory Object API
  phrasing_intents:
  - id: contacts.ListDirectReports
    intent: List the direct reports of an organizational contact
    question: Who reports directly to a given organizational contact?
  - id: contacts.GetDirectReports
    intent: Get one direct report of an organizational contact
    question: How do I fetch a single direct report of an org contact by its object id?
  - id: contacts.GetDirectReports.AsOrgContact
    intent: Get a direct report as an organizational contact
    question: Can I read a direct report of an org contact as an org contact?
  - id: contacts.GetDirectReports.AsUser
    intent: Get a direct report's user profile
    question: Which user reports directly to a given contact?
  - id: contacts.directReports.GetCount-94c4
    intent: Count the direct reports of an organizational contact
    question: How many direct reports does an organizational contact have?
  - id: contacts.ListDirectReports.AsOrgContact
    intent: List direct reports as organizational contacts
    question: Can I list an org contact's direct reports as organizational contacts?
  - id: contacts.DirectReports.GetCount.AsOrgContact-315a
    intent: Count direct reports as organizational contacts
    question: How many of an org contact's direct reports are organizational contacts?
  - id: contacts.ListDirectReports.AsUser
    intent: List direct reports as users
    question: Can I list an org contact's direct reports as users?
  phrasing_ops: 28
  slug: microsoft-outlook-contacts-directoryobject-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The contacts.onPremisesSyncBehavior API from Microsoft Outlook — 1 operation(s) for contacts.onpremisessyncbehavior.
  name: Microsoft Outlook Contacts.on Premises Sync Behavior API
  phrasing_intents:
  - id: contacts.GetOnPremisesSyncBehavior
    intent: Get on-premises sync behavior for a contact
    question: Is a given on-premises contact synced to the cloud?
  - id: contacts.UpdateOnPremisesSyncBehavior
    intent: Set on-premises sync behavior for a contact
    question: How do I make an on-premises contact cloud managed?
  - id: contacts.DeleteOnPremisesSyncBehavior
    intent: Remove on-premises sync behavior from a contact
    question: Can I clear the on-premises sync behavior on a contact?
  phrasing_ops: 3
  slug: microsoft-outlook-contacts-onpremisessyncbehavior-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The contacts.orgContact.Actions API from Microsoft Outlook — 9 operation(s) for contacts.orgcontact.actions.
  name: Microsoft Outlook Contacts.org Contact.Actions API
  phrasing_intents:
  - id: contacts.orgContact.checkMemberGroups
    intent: Check which groups an organizational contact belongs to
    question: Is a given organizational contact a member of any of these group IDs?
  - id: contacts.orgContact.checkMemberObjects
    intent: Check which directory objects a contact is a member of
    question: Is an organization contact a member of a given group or role?
  - id: contacts.orgContact.getMemberGroups
    intent: List all groups an org contact belongs to
    question: Which security groups is an organizational contact a member of?
  - id: contacts.orgContact.getMemberObjects
    intent: List groups, units and roles an org contact belongs to
    question: What groups, administrative units and directory roles does an org contact belong to?
  - id: contacts.orgContact.restore
    intent: Restore a deleted organizational contact
    question: Can I undo the deletion of an organizational contact?
  - id: contacts.orgContact.retryServiceProvisioning
    intent: Retry provisioning for an org contact
    question: Can I retry the provisioning of an organizational contact?
  - id: contacts.getAvailableExtensionProperties
    intent: List registered directory extension properties
    question: Which directory extension properties are registered in my tenant?
  - id: contacts.getByIds
    intent: Get directory objects by ID
    question: Can I fetch several directory objects by their IDs at once?
  phrasing_ops: 9
  slug: microsoft-outlook-contacts-orgcontact-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The contacts.orgContact API from Microsoft Outlook — 3 operation(s) for contacts.orgcontact.
  name: Microsoft Outlook Contacts.org Contact API
  phrasing_intents:
  - id: contacts.orgContact.ListOrgContact
    intent: List organizational contacts
    question: Who are the organizational contacts in my directory?
  - id: contacts.orgContact.GetOrgContact
    intent: Get an organizational contact
    question: What department and job title does a particular org contact hold?
  - id: contacts.orgContact.UpdateOrgContact
    intent: Update an organizational contact
    question: Can I change the job title or department of an org contact?
  - id: contacts.orgContact.DeleteOrgContact
    intent: Delete an organizational contact
    question: How do I remove an organizational contact from the directory?
  - id: contacts.GetCount-60f9
    intent: Count organizational contacts
    question: How many organizational contacts are in my directory?
  phrasing_ops: 5
  slug: microsoft-outlook-contacts-orgcontact-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The contacts.orgContact.Functions API from Microsoft Outlook — 1 operation(s) for contacts.orgcontact.functions.
  name: Microsoft Outlook Contacts.org Contact.Functions API
  phrasing_intents:
  - id: contacts.delta
    intent: Track changes to organizational contacts
    question: How do I get only the organizational contacts that were created, updated or deleted since my last sync?
  phrasing_ops: 1
  slug: microsoft-outlook-contacts-orgcontact-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The contacts.serviceProvisioningError API from Microsoft Outlook — 2 operation(s) for contacts.serviceprovisioningerror.
  name: Microsoft Outlook Contacts.service Provisioning Error API
  phrasing_intents:
  - id: contacts.ListServiceProvisioningErrors
    intent: List provisioning errors on an org contact
    question: Why can't a user be provisioned to an organizational contact?
  - id: contacts.ServiceProvisioningErrors.GetCount-33c2
    intent: Count provisioning errors on an org contact
    question: How many provisioning errors does an org contact have?
  phrasing_ops: 2
  slug: microsoft-outlook-contacts-serviceprovisioningerror-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.calendar API from Microsoft Outlook — 31 operation(s) for groups.calendar.
  name: Microsoft Outlook Groups.calendar API
  phrasing_intents:
  - id: groups.GetCalendar
    intent: Get a group's shared calendar
    question: What calendar does a shared group have?
  - id: groups.calendar.ListCalendarPermissions
    intent: List who has access to a group calendar
    question: Who has been given access to a group's calendar?
  - id: groups.calendar.CreateCalendarPermissions
    intent: Share a group calendar with someone
    question: How do I give a colleague access to a group calendar?
  - id: groups.calendar.GetCalendarPermissions
    intent: Get one calendar permission
    question: What role does a specific recipient have on a group calendar?
  - id: groups.calendar.UpdateCalendarPermissions
    intent: Change a calendar permission
    question: Can I change a recipient's role on a group calendar?
  - id: groups.calendar.DeleteCalendarPermissions
    intent: Remove a calendar permission
    question: How do I revoke someone's access to a group calendar?
  - id: groups.calendar.calendarPermissions.GetCount-b54a
    intent: Count calendar permissions
    question: How many people have access to a group calendar?
  - id: groups.calendar.ListCalendarView
    intent: List events in a date range
    question: What events are on a group calendar between two dates?
  phrasing_ops: 42
  slug: microsoft-outlook-groups-calendar-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.event API from Microsoft Outlook — 24 operation(s) for groups.event.
  name: Microsoft Outlook Groups.event API
  phrasing_intents:
  - id: groups.ListCalendarView
    intent: List events in a group calendar view
    question: What events fall within a date range in a group calendar?
  - id: groups.group.calendarView.delta
    intent: Synchronize a group calendar view
    question: How do I sync a group calendar view incrementally?
  - id: groups.ListEvents
    intent: List events in a group calendar
    question: Which events are scheduled in a group calendar?
  - id: groups.CreateEvents
    intent: Create an event in a group calendar
    question: How do I schedule a meeting in a group calendar?
  - id: groups.GetEvents
    intent: Get an event in a group calendar
    question: What are the details of one event in a group calendar?
  - id: groups.UpdateEvents
    intent: Update an event in a group calendar
    question: How do I change the time of a meeting in a group calendar?
  - id: groups.DeleteEvents
    intent: Delete an event from a group calendar
    question: How do I remove a meeting from a group calendar?
  - id: groups.events.ListAttachments
    intent: List attachments on a group event
    question: Which files are attached to a meeting in a group calendar?
  phrasing_ops: 32
  slug: microsoft-outlook-groups-event-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.team API from Microsoft Outlook — 52 operation(s) for groups.team.
  name: Microsoft Outlook Groups.team API
  phrasing_intents:
  - id: groups.team.channels.ListMessages
    intent: List messages in a team channel
    question: What messages have been posted in a Teams channel?
  - id: groups.team.channels.CreateMessages
    intent: Post a message in a team channel
    question: How do I post a message in a Teams channel?
  - id: groups.team.channels.GetMessages
    intent: Get a message in a team channel
    question: How do I read one message from a Teams channel?
  - id: groups.team.channels.UpdateMessages
    intent: Edit a message in a team channel
    question: How do I edit a message I posted in a Teams channel?
  - id: groups.team.channels.DeleteMessages
    intent: Delete a message from a team channel
    question: How do I delete a message from a Teams channel?
  - id: groups.team.channels.messages.ListHostedContents
    intent: List hosted content in a message
    question: What images or code snippets are hosted inside a Teams message?
  - id: groups.team.channels.messages.CreateHostedContents
    intent: Host content inside a message
    question: How do I upload an image into a Teams message?
  - id: groups.team.channels.messages.GetHostedContents
    intent: Get hosted content in a message
    question: How do I fetch one hosted attachment from a Teams message?
  phrasing_ops: 84
  slug: microsoft-outlook-groups-team-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.calendar API from Microsoft Outlook — 65 operation(s) for me.calendar.
  name: Microsoft Outlook Me.calendar API
  phrasing_intents:
  - id: me.GetCalendar
    intent: Get my default calendar
    question: What color is my default calendar?
  - id: me.UpdateCalendar
    intent: Update my default calendar
    question: How do I change the default calendar's color?
  - id: me.calendar.ListCalendarPermissions
    intent: List who my calendar is shared with
    question: Who has been given access to my calendar?
  - id: me.calendar.CreateCalendarPermissions
    intent: Share my calendar with someone
    question: How do I share my calendar with a colleague?
  - id: me.calendar.GetCalendarPermissions
    intent: Get one calendar permission
    question: What role does a specific calendar share recipient have?
  - id: me.calendar.UpdateCalendarPermissions
    intent: Change a calendar share's role
    question: How do I change someone's role on my shared calendar?
  - id: me.calendar.DeleteCalendarPermissions
    intent: Revoke a calendar share
    question: How do I stop sharing my calendar with someone?
  - id: me.calendar.calendarPermissions.GetCount-7010
    intent: Count calendar permissions
    question: How many people have access to my calendar?
  phrasing_ops: 91
  slug: microsoft-outlook-me-calendar-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.calendarGroup API from Microsoft Outlook — 37 operation(s) for me.calendargroup.
  name: Microsoft Outlook Me.calendar Group API
  phrasing_intents:
  - id: me.ListCalendarGroups
    intent: List my calendar groups
    question: What calendar groups exist in my Outlook account?
  - id: me.CreateCalendarGroups
    intent: Create a calendar group
    question: How do I group calendars into a calendar group?
  - id: me.GetCalendarGroups
    intent: Get a calendar group
    question: What calendars belong to a particular calendar group?
  - id: me.UpdateCalendarGroups
    intent: Rename a calendar group
    question: How do I rename an existing calendar group?
  - id: me.DeleteCalendarGroups
    intent: Delete a calendar group
    question: Can I delete a custom calendar group I no longer use?
  - id: me.calendarGroups.ListCalendars
    intent: List calendars in a calendar group
    question: Which calendars are in a given calendar group?
  - id: me.calendarGroups.CreateCalendars
    intent: Create a calendar in a calendar group
    question: How do I add a new calendar to an existing calendar group?
  - id: me.calendarGroups.GetCalendars
    intent: Get a calendar in a calendar group
    question: What are the details of one calendar inside a calendar group?
  phrasing_ops: 54
  slug: microsoft-outlook-me-calendargroup-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.chat API from Microsoft Outlook — 26 operation(s) for me.chat.
  name: Microsoft Outlook Me.chat API
  phrasing_intents:
  - id: me.chats.ListMessages
    intent: List messages in a chat
    question: What messages have been sent in a Teams chat?
  - id: me.chats.CreateMessages
    intent: Send a message to a chat
    question: How do I post a message in a Teams chat?
  - id: me.chats.GetMessages
    intent: Get one message from a chat
    question: What does a specific chat message say?
  - id: me.chats.UpdateMessages
    intent: Edit a chat message
    question: Can I edit a message I already sent in a chat?
  - id: me.chats.DeleteMessages
    intent: Delete a chat message
    question: How do I delete a message from a chat?
  - id: me.chats.messages.ListHostedContents
    intent: List hosted content in a chat message
    question: What images or code snippets are hosted inside a chat message?
  - id: me.chats.messages.CreateHostedContents
    intent: Add hosted content to a chat message
    question: How do I upload an image into a chat message?
  - id: me.chats.messages.GetHostedContents
    intent: Get hosted content in a chat message
    question: What is the hosted content at a specific hostedContent ID?
  phrasing_ops: 42
  slug: microsoft-outlook-me-chat-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.contact API from Microsoft Outlook — 10 operation(s) for me.contact.
  name: Microsoft Outlook Me.contact API
  phrasing_intents:
  - id: me.ListContacts
    intent: List my contacts
    question: How do I list all the contacts in my Outlook address book?
  - id: me.CreateContacts
    intent: Add a contact
    question: How do I add a new person to my contacts?
  - id: me.GetContacts
    intent: Get a contact
    question: What are the details of one specific contact?
  - id: me.UpdateContacts
    intent: Update a contact
    question: How do I change a contact's phone number or email?
  - id: me.DeleteContacts
    intent: Delete a contact
    question: How do I remove a contact from my address book?
  - id: me.contacts.ListExtensions
    intent: List a contact's extensions
    question: What open extensions are stored on a contact?
  - id: me.contacts.CreateExtensions
    intent: Add an extension to a contact
    question: How do I attach a custom property to a contact?
  - id: me.contacts.GetExtensions
    intent: Get a contact extension
    question: What value does one extension on a contact hold?
  phrasing_ops: 19
  slug: microsoft-outlook-me-contact-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.contactFolder API from Microsoft Outlook — 30 operation(s) for me.contactfolder.
  name: Microsoft Outlook Me.contact Folder API
  phrasing_intents:
  - id: me.ListContactFolders
    intent: List contact folders in the default contacts folder
    question: What contact folders are in my default contacts folder?
  - id: me.CreateContactFolders
    intent: Create a contact folder under the default contacts folder
    question: How do I create a new contact folder in my default contacts folder?
  - id: me.GetContactFolders
    intent: Get a contact folder
    question: How do I look up one contact folder by its ID?
  - id: me.UpdateContactFolders
    intent: Rename or move a contact folder
    question: How do I rename a contact folder?
  - id: me.DeleteContactFolders
    intent: Delete a contact folder
    question: How do I delete a contact folder I no longer need?
  - id: me.contactFolders.ListChildFolders
    intent: List child folders of a contact folder
    question: What child folders sit under a given contact folder?
  - id: me.contactFolders.CreateChildFolders
    intent: Create a child contact folder
    question: How do I create a subfolder inside an existing contact folder?
  - id: me.contactFolders.GetChildFolders
    intent: Get a child folder of a contact folder
    question: How do I look up one subfolder inside a contact folder?
  phrasing_ops: 54
  slug: microsoft-outlook-me-contactfolder-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.event API from Microsoft Outlook — 24 operation(s) for me.event.
  name: Microsoft Outlook Me.event API
  phrasing_intents:
  - id: me.ListCalendarView
    intent: List events in a date range
    question: How do I see all my meetings scheduled between two dates?
  - id: me.calendarView.delta
    intent: Sync a calendar view incrementally
    question: How do I sync only the events that changed in a date range?
  - id: me.ListEvents
    intent: List my events
    question: What meetings do I have scheduled in my mailbox?
  - id: me.CreateEvents
    intent: Create an event
    question: How do I schedule a new meeting in Outlook?
  - id: me.GetEvents
    intent: Get an event
    question: What are the details of a specific event?
  - id: me.UpdateEvents
    intent: Update an event
    question: How do I reschedule an existing meeting?
  - id: me.DeleteEvents
    intent: Delete an event
    question: How do I cancel a meeting and remove it from my calendar?
  - id: me.events.ListAttachments
    intent: List attachments on an event
    question: Which files are attached to a meeting?
  phrasing_ops: 32
  slug: microsoft-outlook-me-event-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.mailFolder API from Microsoft Outlook — 64 operation(s) for me.mailfolder.
  name: Microsoft Outlook Me.mail Folder API
  phrasing_intents:
  - id: me.ListMailFolders
    intent: List the top-level mail folders
    question: What folders sit under my mailbox root?
  - id: me.CreateMailFolders
    intent: Create a top-level mail folder
    question: How do I create a new folder at the root of my mailbox?
  - id: me.GetMailFolders
    intent: Get a top-level mail folder
    question: What are the properties of one of my top-level mail folders?
  - id: me.UpdateMailFolders
    intent: Update a top-level mail folder
    question: Can I rename a folder at the root of my mailbox?
  - id: me.DeleteMailFolders
    intent: Delete a top-level mail folder
    question: How do I delete a folder from my mailbox root?
  - id: me.mailFolders.ListChildFolders
    intent: List the child folders of a mail folder
    question: What subfolders are inside a particular mail folder?
  - id: me.mailFolders.CreateChildFolders
    intent: Create a child folder inside a mail folder
    question: How do I create a subfolder inside an existing mail folder?
  - id: me.mailFolders.GetChildFolders
    intent: Get a child folder of a mail folder
    question: What are the properties of one subfolder inside a mail folder?
  phrasing_ops: 96
  slug: microsoft-outlook-me-mailfolder-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.message API from Microsoft Outlook — 22 operation(s) for me.message.
  name: Microsoft Outlook Me.message API
  phrasing_intents:
  - id: me.ListMessages
    intent: List my messages
    question: How do I list all the messages in my mailbox?
  - id: me.CreateMessages
    intent: Send a new email
    question: How do I send a new email from my account?
  - id: me.GetMessages
    intent: Get a message
    question: How do I read the full details of one email?
  - id: me.UpdateMessages
    intent: Update a message
    question: How do I change the subject of an existing email?
  - id: me.DeleteMessages
    intent: Delete a message
    question: How do I delete an email from my mailbox?
  - id: me.GetMessagesContent
    intent: Download a message's raw content
    question: How do I download the raw content of an email?
  - id: me.UpdateMessagesContent
    intent: Replace a message's raw content
    question: How do I overwrite the raw content of an email?
  - id: me.DeleteMessagesContent
    intent: Delete a message's raw content
    question: How do I remove the raw content of an email?
  phrasing_ops: 32
  slug: microsoft-outlook-me-message-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.team API from Microsoft Outlook — 52 operation(s) for me.team.
  name: Microsoft Outlook Me.team API
  phrasing_intents:
  - id: me.joinedTeams.channels.ListMessages
    intent: List messages in a joined team channel
    question: What messages have been posted in a channel I'm in?
  - id: me.joinedTeams.channels.CreateMessages
    intent: Post a message in a joined team channel
    question: How do I post a message in a channel I belong to?
  - id: me.joinedTeams.channels.GetMessages
    intent: Get one message in a joined team channel
    question: How do I read a specific message in a channel I'm in?
  - id: me.joinedTeams.channels.UpdateMessages
    intent: Edit a message in a joined team channel
    question: How do I edit a message I posted in a channel I belong to?
  - id: me.joinedTeams.channels.DeleteMessages
    intent: Delete a message in a joined team channel
    question: How do I delete a message I posted in a channel I belong to?
  - id: me.joinedTeams.channels.messages.ListHostedContents
    intent: List hosted content in a joined team channel message
    question: What images or code snippets are hosted in a message in a channel I'm in?
  - id: me.joinedTeams.channels.messages.CreateHostedContents
    intent: Add hosted content to a joined team channel message
    question: How do I attach an image or code snippet to a message in a channel I'm in?
  - id: me.joinedTeams.channels.messages.GetHostedContents
    intent: Get hosted content in a joined team channel message
    question: How do I fetch one hosted attachment from a message in a channel I'm in?
  phrasing_ops: 84
  slug: microsoft-outlook-me-team-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The solutions.bookingBusiness API from Microsoft Outlook — 4 operation(s) for solutions.bookingbusiness.
  name: Microsoft Outlook Solutions.booking Business API
  phrasing_intents:
  - id: solutions.bookingBusinesses.ListCalendarView
    intent: List appointments in a booking business
    question: How do I see all appointments booked through my booking business?
  - id: solutions.bookingBusinesses.CreateCalendarView
    intent: Book an appointment through a booking business
    question: How do I book a customer appointment through my booking business?
  - id: solutions.bookingBusinesses.GetCalendarView
    intent: Get an appointment from a booking business
    question: How do I look up one appointment in my booking business?
  - id: solutions.bookingBusinesses.UpdateCalendarView
    intent: Update an appointment in a booking business
    question: How do I change the time of an appointment booked through my booking business?
  - id: solutions.bookingBusinesses.DeleteCalendarView
    intent: Delete an appointment from a booking business
    question: How do I delete a customer appointment from my booking business?
  - id: solutions.bookingBusinesses.bookingBusiness.calendarView.bookingAppointment.cancel
    intent: Cancel an appointment in a booking business
    question: How do I cancel a customer appointment and notify everyone?
  - id: solutions.bookingBusinesses.calendarView.GetCount-f3a3
    intent: Count appointments in a booking business
    question: How many appointments are booked through my booking business?
  phrasing_ops: 7
  slug: microsoft-outlook-solutions-bookingbusiness-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The solutions.virtualEventsRoot API from Microsoft Outlook — 18 operation(s) for solutions.virtualeventsroot.
  name: Microsoft Outlook Solutions.virtual Events Root API
  phrasing_intents:
  - id: solutions.virtualEvents.ListEvents
    intent: List virtual events
    question: Which virtual events have I created in Microsoft Teams?
  - id: solutions.virtualEvents.CreateEvents
    intent: Create a virtual event
    question: How do I create a virtual event for a webinar?
  - id: solutions.virtualEvents.GetEvents
    intent: Get a virtual event
    question: What are the details of one virtual event?
  - id: solutions.virtualEvents.UpdateEvents
    intent: Update a virtual event
    question: Can I change the start time of an existing virtual event?
  - id: solutions.virtualEvents.DeleteEvents
    intent: Delete a virtual event
    question: How do I delete a virtual event I no longer need?
  - id: solutions.virtualEvents.events.virtualEvent.cancel
    intent: Cancel a virtual event
    question: How do I cancel a virtual event that hasn't started yet?
  - id: solutions.virtualEvents.events.virtualEvent.publish
    intent: Publish a virtual event
    question: How do I publish a virtual event so attendees can register?
  - id: solutions.virtualEvents.events.virtualEvent.setExternalEventInformation
    intent: Link a virtual event to an external event
    question: How do I connect a Teams virtual event to an external event like Eventbrite?
  phrasing_ops: 33
  slug: microsoft-outlook-solutions-virtualeventsroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.channel API from Microsoft Outlook — 52 operation(s) for teams.channel.
  name: Microsoft Outlook Teams.channel API
  phrasing_intents:
  - id: teams.channels.ListMessages
    intent: List messages in a channel
    question: What messages have been posted in a Teams channel?
  - id: teams.channels.CreateMessages
    intent: Send a message to a channel
    question: How do I post a message in a Teams channel?
  - id: teams.channels.GetMessages
    intent: Get a message in a channel
    question: How do I read a single message from a Teams channel?
  - id: teams.channels.UpdateMessages
    intent: Edit a message in a channel
    question: How do I edit a message I already posted in a Teams channel?
  - id: teams.channels.DeleteMessages
    intent: Delete a message from a channel
    question: How do I delete a message from a Teams channel?
  - id: teams.channels.messages.ListHostedContents
    intent: List hosted content in a message
    question: What files or images are hosted inside a channel message?
  - id: teams.channels.messages.CreateHostedContents
    intent: Host a file in a message
    question: How do I attach a file to a message in a Teams channel?
  - id: teams.channels.messages.GetHostedContents
    intent: Get hosted content from a message
    question: How do I retrieve a hosted file from a Teams message?
  phrasing_ops: 84
  slug: microsoft-outlook-teams-channel-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.deletedTeam API from Microsoft Outlook — 26 operation(s) for teamwork.deletedteam.
  name: Microsoft Outlook Teamwork.deleted Team API
  phrasing_intents:
  - id: teamwork.deletedTeams.channels.ListMessages
    intent: List messages in a deleted team's channel
    question: What messages were posted in a deleted team's channel?
  - id: teamwork.deletedTeams.channels.CreateMessages
    intent: Post a message in a deleted team's channel
    question: How do I post a message in a channel of a deleted team?
  - id: teamwork.deletedTeams.channels.GetMessages
    intent: Get a message in a deleted team's channel
    question: What does one message in a deleted team's channel say?
  - id: teamwork.deletedTeams.channels.UpdateMessages
    intent: Edit a message in a deleted team's channel
    question: Can I edit a message that was posted in a deleted team's channel?
  - id: teamwork.deletedTeams.channels.DeleteMessages
    intent: Delete a message in a deleted team's channel
    question: How do I delete a message from a channel of a deleted team?
  - id: teamwork.deletedTeams.channels.messages.ListHostedContents
    intent: List hosted content in a deleted team's channel message
    question: What images or code snippets are hosted in a message of a deleted team's channel?
  - id: teamwork.deletedTeams.channels.messages.CreateHostedContents
    intent: Host content in a deleted team's channel message
    question: How do I attach an image to a message in a deleted team's channel?
  - id: teamwork.deletedTeams.channels.messages.GetHostedContents
    intent: Get hosted content in a deleted team's channel message
    question: What are the details of one hosted file in a message of a deleted team's channel?
  phrasing_ops: 42
  slug: microsoft-outlook-teamwork-deletedteam-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.calendar API from Microsoft Outlook — 65 operation(s) for users.calendar.
  name: Microsoft Outlook Users.calendar API
  phrasing_intents:
  - id: users.GetCalendar
    intent: Get a user's primary calendar
    question: What are the settings of a user's primary calendar?
  - id: users.UpdateCalendar
    intent: Update a user's primary calendar
    question: How do I change the default online meeting provider on a user's calendar?
  - id: users.calendar.ListCalendarPermissions
    intent: List who a user's calendar is shared with
    question: Who has been given access to a user's calendar?
  - id: users.calendar.CreateCalendarPermissions
    intent: Share a user's calendar with someone
    question: How do I share a user's calendar with a colleague?
  - id: users.calendar.GetCalendarPermissions
    intent: Get one calendar permission
    question: What role does a specific person have on a user's calendar?
  - id: users.calendar.UpdateCalendarPermissions
    intent: Change a calendar permission
    question: How do I change someone's role on a user's calendar?
  - id: users.calendar.DeleteCalendarPermissions
    intent: Remove a calendar permission
    question: How do I stop sharing a user's calendar with someone?
  - id: users.calendar.calendarPermissions.GetCount-b877
    intent: Count calendar permissions
    question: How many permissions does a user's calendar have?
  phrasing_ops: 91
  slug: microsoft-outlook-users-calendar-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.calendarGroup API from Microsoft Outlook — 37 operation(s) for users.calendargroup.
  name: Microsoft Outlook Users.calendar Group API
  phrasing_intents:
  - id: users.ListCalendarGroups
    intent: List a user's calendar groups
    question: What calendar groups does a user have?
  - id: users.CreateCalendarGroups
    intent: Create a calendar group
    question: How do I create a new calendar group for a user?
  - id: users.GetCalendarGroups
    intent: Get a calendar group
    question: What calendars are in a particular calendar group?
  - id: users.UpdateCalendarGroups
    intent: Rename a calendar group
    question: Can I rename an existing calendar group?
  - id: users.DeleteCalendarGroups
    intent: Delete a calendar group
    question: How do I delete a calendar group?
  - id: users.calendarGroups.ListCalendars
    intent: List calendars in a calendar group
    question: Which calendars are in a calendar group?
  - id: users.calendarGroups.CreateCalendars
    intent: Create a calendar in a calendar group
    question: How do I add a new calendar inside an existing calendar group?
  - id: users.calendarGroups.GetCalendars
    intent: Get a calendar in a calendar group
    question: What are the settings of one calendar in a group?
  phrasing_ops: 54
  slug: microsoft-outlook-users-calendargroup-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.chat API from Microsoft Outlook — 26 operation(s) for users.chat.
  name: Microsoft Outlook Users.chat API
  phrasing_intents:
  - id: users.chats.ListMessages
    intent: List messages in a chat
    question: What messages have been sent in a Teams chat?
  - id: users.chats.CreateMessages
    intent: Send a message in a chat
    question: How do I post a new message in a Teams chat?
  - id: users.chats.GetMessages
    intent: Get one chat message
    question: What does a specific message in a chat say?
  - id: users.chats.UpdateMessages
    intent: Edit a chat message
    question: Can I edit a message I already sent in a chat?
  - id: users.chats.DeleteMessages
    intent: Delete a chat message
    question: How do I delete a message from a Teams chat?
  - id: users.chats.messages.ListHostedContents
    intent: List hosted content in a message
    question: What images or code snippets are hosted inside a chat message?
  - id: users.chats.messages.CreateHostedContents
    intent: Host a file in a chat message
    question: How do I upload an image into a Teams chat message?
  - id: users.chats.messages.GetHostedContents
    intent: Get hosted content in a message
    question: What is the content of one hosted file inside a chat message?
  phrasing_ops: 42
  slug: microsoft-outlook-users-chat-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.contact API from Microsoft Outlook — 10 operation(s) for users.contact.
  name: Microsoft Outlook Users.contact API
  phrasing_intents:
  - id: users.ListContacts
    intent: List a user's contacts
    question: How do I list all the contacts in a user's Outlook address book?
  - id: users.CreateContacts
    intent: Add a contact to a user's address book
    question: How do I add a new person to a user's contacts?
  - id: users.GetContacts
    intent: Get one contact from a user's address book
    question: How do I look up a single contact by ID?
  - id: users.UpdateContacts
    intent: Update a contact in a user's address book
    question: How do I change an existing contact's phone number?
  - id: users.DeleteContacts
    intent: Delete a contact from a user's address book
    question: How do I remove a contact from a user's address book?
  - id: users.contacts.ListExtensions
    intent: List a contact's open extensions
    question: How do I see the custom open extensions on a contact?
  - id: users.contacts.CreateExtensions
    intent: Add an open extension to a contact
    question: How do I attach custom data to a contact with an open extension?
  - id: users.contacts.GetExtensions
    intent: Get one open extension on a contact
    question: How do I read a single custom extension on a contact?
  phrasing_ops: 19
  slug: microsoft-outlook-users-contact-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.contactFolder API from Microsoft Outlook — 30 operation(s) for users.contactfolder.
  name: Microsoft Outlook Users.contact Folder API
  phrasing_intents:
  - id: users.ListContactFolders
    intent: List a user's contact folders
    question: What contact folders does a user have in Outlook?
  - id: users.CreateContactFolders
    intent: Create a contact folder
    question: How do I create a new folder to organize contacts?
  - id: users.GetContactFolders
    intent: Get a contact folder
    question: What are the details of one contact folder?
  - id: users.UpdateContactFolders
    intent: Rename or move a contact folder
    question: Can I rename a contact folder?
  - id: users.DeleteContactFolders
    intent: Delete a contact folder
    question: How do I delete a contact folder?
  - id: users.contactFolders.ListChildFolders
    intent: List the child folders of a contact folder
    question: What folders sit inside a contact folder?
  - id: users.contactFolders.CreateChildFolders
    intent: Create a subfolder inside a contact folder
    question: How do I create a subfolder inside an existing contact folder?
  - id: users.contactFolders.GetChildFolders
    intent: Get a child folder of a contact folder
    question: What are the details of one subfolder inside a contact folder?
  phrasing_ops: 54
  slug: microsoft-outlook-users-contactfolder-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.event API from Microsoft Outlook — 24 operation(s) for users.event.
  name: Microsoft Outlook Users.event API
  phrasing_intents:
  - id: users.ListCalendarView
    intent: List a user's calendar view
    question: What events fall between two dates in a user's calendar view?
  - id: users.user.calendarView.delta
    intent: Sync a user's calendar view changes
    question: How do I sync only the events that were added, changed or deleted in a date range?
  - id: users.ListEvents
    intent: List a user's events
    question: What events are on a user's calendar?
  - id: users.CreateEvents
    intent: Create an event for a user
    question: How do I add a new meeting to a user's calendar?
  - id: users.GetEvents
    intent: Get one event for a user
    question: What are the details of a specific event on a user's calendar?
  - id: users.UpdateEvents
    intent: Update an event for a user
    question: How do I change the time or attendees of an existing event?
  - id: users.DeleteEvents
    intent: Delete an event for a user
    question: How do I remove an event from a user's calendar?
  - id: users.events.ListAttachments
    intent: List attachments on an event
    question: What attachments are attached to an event?
  phrasing_ops: 32
  slug: microsoft-outlook-users-event-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.mailFolder API from Microsoft Outlook — 64 operation(s) for users.mailfolder.
  name: Microsoft Outlook Users.mail Folder API
  phrasing_intents:
  - id: users.ListMailFolders
    intent: List a user's mail folders
    question: What mail folders does a user have in Outlook?
  - id: users.CreateMailFolders
    intent: Create a mail folder
    question: How do I create a new folder inside a user's mailbox?
  - id: users.GetMailFolders
    intent: Get a mail folder
    question: What are the details of one mail folder in a user's mailbox?
  - id: users.UpdateMailFolders
    intent: Rename or reposition a mail folder
    question: How do I rename a folder in a user's mailbox?
  - id: users.DeleteMailFolders
    intent: Delete a mail folder
    question: How do I delete a folder from a user's mailbox?
  - id: users.mailFolders.ListChildFolders
    intent: List the child folders of a mail folder
    question: What folders sit inside a given mail folder?
  - id: users.mailFolders.CreateChildFolders
    intent: Create a child folder inside a mail folder
    question: How do I create a subfolder inside an existing mail folder?
  - id: users.mailFolders.GetChildFolders
    intent: Get a child folder of a mail folder
    question: What are the details of one child folder inside a mail folder?
  phrasing_ops: 96
  slug: microsoft-outlook-users-mailfolder-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.message API from Microsoft Outlook — 22 operation(s) for users.message.
  name: Microsoft Outlook Users.message API
  phrasing_intents:
  - id: users.ListMessages
    intent: List a user's messages
    question: What emails are in a user's mailbox?
  - id: users.CreateMessages
    intent: Send an email
    question: How do I send an email from a user's mailbox?
  - id: users.GetMessages
    intent: Get a message
    question: What are the details of one email in a user's mailbox?
  - id: users.UpdateMessages
    intent: Update a message
    question: How do I change the subject of an existing email?
  - id: users.DeleteMessages
    intent: Delete a message
    question: How do I delete an email from a user's mailbox?
  - id: users.GetMessagesContent
    intent: Download a message's content
    question: How do I download the raw content of an email?
  - id: users.UpdateMessagesContent
    intent: Replace a message's content
    question: How do I overwrite the content of an existing email?
  - id: users.DeleteMessagesContent
    intent: Delete a message's content
    question: How do I clear the content of an email?
  phrasing_ops: 32
  slug: microsoft-outlook-users-message-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.team API from Microsoft Outlook — 52 operation(s) for users.team.
  name: Microsoft Outlook Users.team API
  slug: microsoft-outlook-users-team-api
arazzos:
- description: Create an archive folder, copy a message into it, and read the copy back.
  name: Microsoft Outlook Archive Copy of a Message
  slug: microsoft-outlook-archive-copy-message-workflow
- description: Create a parent folder, a child subfolder, and a seed draft inside the child.
  name: Microsoft Outlook Build Folder Tree and Seed Draft
  slug: microsoft-outlook-build-folder-tree-and-seed-draft-workflow
- description: Create a draft message, attach a file to it, and send the finished draft.
  name: Microsoft Outlook Compose, Attach, and Send
  slug: microsoft-outlook-compose-attach-send-workflow
- description: Create a draft, refine its body and importance, then send the polished draft.
  name: Microsoft Outlook Draft, Refine, and Send
  slug: microsoft-outlook-draft-refine-send-workflow
- description: Create a mail folder, find a matching message, and move it into the folder.
  name: Microsoft Outlook File Message into New Folder
  slug: microsoft-outlook-file-message-into-new-folder-workflow
- description: Find a message by subject, read it, then forward it to a new recipient.
  name: Microsoft Outlook Find and Forward
  slug: microsoft-outlook-find-and-forward-workflow
- description: Find a message with attachments, inspect the first one, and delete it.
  name: Microsoft Outlook Inspect and Remove Attachment
  slug: microsoft-outlook-inspect-and-remove-attachment-workflow
- description: Draft a message and open an upload session for a large (3-150 MB) attachment.
  name: Microsoft Outlook Large Attachment Upload Session
  slug: microsoft-outlook-large-attachment-upload-session-workflow
- description: Create a destination folder, find a source folder by name, and move it under the destination.
  name: Microsoft Outlook Reorganize Folder
  slug: microsoft-outlook-reorganize-folder-workflow
- description: Create a reply draft for a message, attach a file, and send the reply.
  name: Microsoft Outlook Reply Draft with Attachment
  slug: microsoft-outlook-reply-draft-with-attachment-workflow
- description: Open a mail folder, list its unread messages, and mark the top one as read.
  name: Microsoft Outlook Review Folder and Mark Read
  slug: microsoft-outlook-review-folder-and-mark-read-workflow
- description: List the newest messages, read the top one in full, and reply to its sender.
  name: Microsoft Outlook Triage and Reply
  slug: microsoft-outlook-triage-and-reply-workflow
artifact_total: 175
asyncapis:
- description: 'AsyncAPI specification for Microsoft Graph change notifications (webhooks) for Outlook mail resources. Enables real-time event-driven architecture by subscribing to changes in messages, mail folders, '
  name: Microsoft Outlook Change Notifications
  slug: microsoft-outlook-change-notifications-asyncapi
collections:
- collection_type: postman
  name: Microsoft Outlook Microsoft Graph Mail API
  slug: postman-microsoft-graph-mail-api
- collection_type: open
  name: Microsoft Outlook Microsoft Graph Mail API
  slug: open-microsoft-graph-mail-api
- collection_type: open
  name: Microsoft Outlook Microsoft Graph Mail Attachments API
  slug: open-microsoft-outlook-attachments-api
- collection_type: open
  name: Microsoft Outlook Microsoft Graph Mail Attachments Mail Folders API
  slug: open-microsoft-outlook-mail-folders-api
- collection_type: open
  name: Microsoft Outlook Microsoft Graph Mail Attachments Messages API
  slug: open-microsoft-outlook-messages-api
common:
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/capabilities/microsoft-outlook-capability-edges.yml
  title: Microsoft Outlook Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-outlook-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/rules/microsoft-outlook-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-outlook-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/rules/microsoft-outlook-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-outlook-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/rules/microsoft-outlook-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-outlook-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/rules/microsoft-outlook-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-outlook-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/json-ld/microsoft-graph-mail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-graph-mail-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/vocabulary/microsoft-outlook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-outlook-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-outlook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-outlook/asyncapi/microsoft-outlook-change-notifications-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/microsoft-outlook-change-notifications-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support#deprecation
- group: build
  href: https://artifacts.apis.io/microsoft-outlook/mcp/microsoft-outlook-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-outlook-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/hosts/microsoft-outlook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-outlook-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-outlook/integrations/microsoft-outlook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-outlook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/vendors/microsoft-outlook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-outlook-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: commercial
  href: https://artifacts.apis.io/microsoft-outlook/plans/microsoft-outlook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-outlook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-outlook/rate-limits/microsoft-outlook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-outlook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-outlook/finops/microsoft-outlook-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-outlook-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-outlook/agentic-access/microsoft-outlook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-outlook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-outlook/security/microsoft-outlook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-outlook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-outlook/security/microsoft-outlook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-outlook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-outlook/authentication/microsoft-outlook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-outlook-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-outlook/scopes/microsoft-outlook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-outlook-scopes.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-outlook/security/microsoft-outlook-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-outlook-trust-center.yml
- group: build
  href: https://artifacts.apis.io/microsoft-outlook/packages/microsoft-outlook-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-outlook-packages.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-outlook/well-known/microsoft-outlook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-outlook-well-known.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-outlook/mcp/microsoft-outlook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-outlook-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-outlook/llms/microsoft-outlook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-outlook-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/overlays/microsoft-outlook-microsoft-graph-mail-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-outlook-microsoft-graph-mail-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/conformance/microsoft-outlook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-outlook-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/errors/microsoft-outlook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-outlook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/lifecycle/microsoft-outlook-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-outlook-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/conventions/microsoft-outlook-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-outlook-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/data-model/microsoft-outlook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-outlook-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-outlook/changelog/microsoft-outlook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-outlook-changelog.yml
- group: build
  href: https://artifacts.apis.io/microsoft-outlook/cli/microsoft-outlook-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-outlook-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/components/microsoft-outlook-components.yml
  title: ''
  type: Components
  url: components/microsoft-outlook-components.yml
- group: start
  href: https://artifacts.apis.io/microsoft-outlook/sandbox/microsoft-outlook-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-outlook-sandbox.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-outlook/overview
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-archive-copy-message-workflow.yml
  title: Microsoft Outlook Archive Copy of a Message
  type: Arazzo
  url: arazzo/microsoft-outlook-archive-copy-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-build-folder-tree-and-seed-draft-workflow.yml
  title: Microsoft Outlook Build Folder Tree and Seed Draft
  type: Arazzo
  url: arazzo/microsoft-outlook-build-folder-tree-and-seed-draft-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-compose-attach-send-workflow.yml
  title: Microsoft Outlook Compose, Attach, and Send
  type: Arazzo
  url: arazzo/microsoft-outlook-compose-attach-send-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-draft-refine-send-workflow.yml
  title: Microsoft Outlook Draft, Refine, and Send
  type: Arazzo
  url: arazzo/microsoft-outlook-draft-refine-send-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-file-message-into-new-folder-workflow.yml
  title: Microsoft Outlook File Message into New Folder
  type: Arazzo
  url: arazzo/microsoft-outlook-file-message-into-new-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-find-and-forward-workflow.yml
  title: Microsoft Outlook Find and Forward
  type: Arazzo
  url: arazzo/microsoft-outlook-find-and-forward-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-inspect-and-remove-attachment-workflow.yml
  title: Microsoft Outlook Inspect and Remove Attachment
  type: Arazzo
  url: arazzo/microsoft-outlook-inspect-and-remove-attachment-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-large-attachment-upload-session-workflow.yml
  title: Microsoft Outlook Large Attachment Upload Session
  type: Arazzo
  url: arazzo/microsoft-outlook-large-attachment-upload-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-reorganize-folder-workflow.yml
  title: Microsoft Outlook Reorganize Folder
  type: Arazzo
  url: arazzo/microsoft-outlook-reorganize-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-reply-draft-with-attachment-workflow.yml
  title: Microsoft Outlook Reply Draft with Attachment
  type: Arazzo
  url: arazzo/microsoft-outlook-reply-draft-with-attachment-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-review-folder-and-mark-read-workflow.yml
  title: Microsoft Outlook Review Folder and Mark Read
  type: Arazzo
  url: arazzo/microsoft-outlook-review-folder-and-mark-read-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-outlook/arazzo/microsoft-outlook-triage-and-reply-workflow.yml
  title: Microsoft Outlook Triage and Reply
  type: Arazzo
  url: arazzo/microsoft-outlook-triage-and-reply-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/graph
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/graph/overview
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/outlook/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/graph/api/overview?view=graph-rest-1.0
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/microsoft365dev/tag/outlook/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: start
  title: ''
  type: Signup
  url: https://developer.microsoft.com/en-us/microsoft-365/dev-program
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://learn.microsoft.com/en-us/legal/microsoft-apis/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://developer.microsoft.com/en-us/graph/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.microsoft/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/microsoft-graph
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.microsoft.com/en-us/graph/quick-start
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/paths/m365-msgraph-fundamentals/
- group: commercial
  href: https://artifacts.apis.io/microsoft-outlook/terms/microsoft-outlook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-outlook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/privacy/microsoft-outlook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-outlook-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-outlook/deprecation/microsoft-outlook-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-outlook-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/compliance/microsoft-outlook-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-outlook-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-outlook/eligibility/microsoft-outlook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-outlook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-outlook/ai-preferences/microsoft-outlook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-outlook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-outlook/data-license/microsoft-outlook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-outlook-data-license.yml
created: '2024'
description: Microsoft Outlook is a personal information manager and email client that is part of the Microsoft Office suite. It provides email, calendar, contact management, task management, and other productivity features.
examples:
- key_count: 2
  name: Microsoft Graph Mail Attachment Collection Response Example
  slug: microsoft-graph-mail-attachment-collection-response-example
- key_count: 10
  name: Microsoft Graph Mail Attachment Example
  slug: microsoft-graph-mail-attachment-example
- key_count: 2
  name: Microsoft Graph Mail Date Time Time Zone Example
  slug: microsoft-graph-mail-date-time-time-zone-example
- key_count: 2
  name: Microsoft Graph Mail Email Address Example
  slug: microsoft-graph-mail-email-address-example
- key_count: 1
  name: Microsoft Graph Mail Followup Flag Example
  slug: microsoft-graph-mail-followup-flag-example
- key_count: 2
  name: Microsoft Graph Mail Internet Message Header Example
  slug: microsoft-graph-mail-internet-message-header-example
- key_count: 2
  name: Microsoft Graph Mail Item Body Example
  slug: microsoft-graph-mail-item-body-example
- key_count: 3
  name: Microsoft Graph Mail Mail Folder Collection Response Example
  slug: microsoft-graph-mail-mail-folder-collection-response-example
- key_count: 7
  name: Microsoft Graph Mail Mail Folder Example
  slug: microsoft-graph-mail-mail-folder-example
- key_count: 4
  name: Microsoft Graph Mail Message Collection Response Example
  slug: microsoft-graph-mail-message-collection-response-example
- key_count: 27
  name: Microsoft Graph Mail Message Example
  slug: microsoft-graph-mail-message-example
- key_count: 1
  name: Microsoft Graph Mail O Data Error Example
  slug: microsoft-graph-mail-o-data-error-example
- key_count: 0
  name: Microsoft Graph Mail Recipient Example
  slug: microsoft-graph-mail-recipient-example
- key_count: 3
  name: Microsoft Graph Mail Upload Session Example
  slug: microsoft-graph-mail-upload-session-example
features:
- Email management with full CRUD operations on messages
- Calendar scheduling with meeting invitations and RSVPs
- Contact management across personal and organizational directories
- Task and to-do list management
- Focused Inbox classification and mail rules
- Real-time change notifications via webhooks
- Rich attachment handling with large file support
- Categories for organizing messages, events, and contacts
- People insights aggregated across multiple sources
- Outlook add-in extensibility via Office.js
finops:
- has_sources: true
  method: generated
  name: Microsoft Outlook Finops
  primary_unit: ''
  service_category: Email and Calendar
  slug: microsoft-outlook-finops
  template: false
image: https://www.microsoft.com/en-us/microsoft-365/blog/wp-content/uploads/sites/2/2019/11/Outlook-logo.png
integrations:
- Microsoft Teams
- Microsoft Power Automate
- Microsoft Power Apps
- SharePoint
- OneDrive
- Azure Active Directory
- Microsoft To Do
json_schemas:
- name: AttachmentCollectionResponse
  property_count: 2
  slug: microsoft-graph-mail-attachment-collection-response
- name: Attachment
  property_count: 10
  slug: microsoft-graph-mail-attachment
- name: DateTimeTimeZone
  property_count: 2
  slug: microsoft-graph-mail-date-time-time-zone
- name: EmailAddress
  property_count: 2
  slug: microsoft-graph-mail-email-address
- name: FollowupFlag
  property_count: 1
  slug: microsoft-graph-mail-followup-flag
- name: InternetMessageHeader
  property_count: 2
  slug: microsoft-graph-mail-internet-message-header
- name: ItemBody
  property_count: 2
  slug: microsoft-graph-mail-item-body
- name: MailFolderCollectionResponse
  property_count: 3
  slug: microsoft-graph-mail-mail-folder-collection-response
- name: MailFolder
  property_count: 7
  slug: microsoft-graph-mail-mail-folder
- name: MessageCollectionResponse
  property_count: 4
  slug: microsoft-graph-mail-message-collection-response
- name: Message
  property_count: 27
  slug: microsoft-graph-mail-message
- name: ODataError
  property_count: 1
  slug: microsoft-graph-mail-o-data-error
- name: Recipient
  property_count: 0
  slug: microsoft-graph-mail-recipient
- name: UploadSession
  property_count: 3
  slug: microsoft-graph-mail-upload-session
- name: Base collection pagination and count responses
  property_count: 2
  slug: microsoft-outlook-base-collection-pagination-count-response
- name: Base delta function response
  property_count: 2
  slug: microsoft-outlook-base-delta-function-response
- name: Microsoft Outlook Message
  property_count: 32
  slug: microsoft-outlook-message
- name: microsoft.graph.administrativeUnit
  property_count: 13
  slug: microsoft-outlook-microsoft-graph-administrative-unit
- name: attachmentItem
  property_count: 7
  slug: microsoft-outlook-microsoft-graph-attachment-item
- name: microsoft.graph.attachment
  property_count: 7
  slug: microsoft-outlook-microsoft-graph-attachment
- name: microsoft.graph.attendanceRecord
  property_count: 10
  slug: microsoft-outlook-microsoft-graph-attendance-record
- name: microsoft.graph.bookingAppointment
  property_count: 34
  slug: microsoft-outlook-microsoft-graph-booking-appointment
- name: microsoft.graph.calendarPermission
  property_count: 7
  slug: microsoft-outlook-microsoft-graph-calendar-permission
- name: microsoft.graph.calendar
  property_count: 21
  slug: microsoft-outlook-microsoft-graph-calendar
- name: microsoft.graph.chatMessageHostedContent
  property_count: 4
  slug: microsoft-outlook-microsoft-graph-chat-message-hosted-content
- name: microsoft.graph.chatMessage
  property_count: 26
  slug: microsoft-outlook-microsoft-graph-chat-message
- name: microsoft.graph.contactFolder
  property_count: 8
  slug: microsoft-outlook-microsoft-graph-contact-folder
- name: microsoft.graph.contact
  property_count: 46
  slug: microsoft-outlook-microsoft-graph-contact
- name: microsoft.graph.directoryObject
  property_count: 3
  slug: microsoft-outlook-microsoft-graph-directory-object
- name: microsoft.graph.engagementConversationMessageReaction
  property_count: 5
  slug: microsoft-outlook-microsoft-graph-engagement-conversation-message-reaction
- name: microsoft.graph.engagementConversationMessage
  property_count: 12
  slug: microsoft-outlook-microsoft-graph-engagement-conversation-message
- name: microsoft.graph.engagementConversation
  property_count: 6
  slug: microsoft-outlook-microsoft-graph-engagement-conversation
- name: microsoft.graph.event
  property_count: 50
  slug: microsoft-outlook-microsoft-graph-event
- name: microsoft.graph.extensionProperty
  property_count: 9
  slug: microsoft-outlook-microsoft-graph-extension-property
- name: microsoft.graph.extension
  property_count: 2
  slug: microsoft-outlook-microsoft-graph-extension
- name: microsoft.graph.group
  property_count: 82
  slug: microsoft-outlook-microsoft-graph-group
- name: microsoft.graph.mailFolder
  property_count: 13
  slug: microsoft-outlook-microsoft-graph-mail-folder
- name: microsoft.graph.meetingAttendanceReport
  property_count: 7
  slug: microsoft-outlook-microsoft-graph-meeting-attendance-report
- name: microsoft.graph.messageRule
  property_count: 10
  slug: microsoft-outlook-microsoft-graph-message-rule
- name: microsoft.graph.message
  property_count: 36
  slug: microsoft-outlook-microsoft-graph-message
- name: microsoft.graph.onPremisesSyncBehavior
  property_count: 3
  slug: microsoft-outlook-microsoft-graph-on-premises-sync-behavior
- name: microsoft.graph.orgContact
  property_count: 23
  slug: microsoft-outlook-microsoft-graph-org-contact
- name: microsoft.graph.profilePhoto
  property_count: 4
  slug: microsoft-outlook-microsoft-graph-profile-photo
- name: recipient
  property_count: 2
  slug: microsoft-outlook-microsoft-graph-recipient
- name: scheduleInformation
  property_count: 6
  slug: microsoft-outlook-microsoft-graph-schedule-information
- name: microsoft.graph.serviceAnnouncementAttachment
  property_count: 7
  slug: microsoft-outlook-microsoft-graph-service-announcement-attachment
- name: microsoft.graph.serviceUpdateMessage
  property_count: 18
  slug: microsoft-outlook-microsoft-graph-service-update-message
- name: uploadSession
  property_count: 4
  slug: microsoft-outlook-microsoft-graph-upload-session
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-outlook-microsoft-graph-user
- name: microsoft.graph.virtualEventPresenter
  property_count: 5
  slug: microsoft-outlook-microsoft-graph-virtual-event-presenter
- name: microsoft.graph.virtualEvent
  property_count: 13
  slug: microsoft-outlook-microsoft-graph-virtual-event
- name: microsoft.graph.virtualEventSession
  property_count: 41
  slug: microsoft-outlook-microsoft-graph-virtual-event-session
json_structures:
- name: Microsoft Graph Mail Attachment Collection Response Structure
  property_count: 2
  slug: microsoft-graph-mail-attachment-collection-response-structure
- name: Microsoft Graph Mail Attachment Structure
  property_count: 10
  slug: microsoft-graph-mail-attachment-structure
- name: Microsoft Graph Mail Date Time Time Zone Structure
  property_count: 2
  slug: microsoft-graph-mail-date-time-time-zone-structure
- name: Microsoft Graph Mail Email Address Structure
  property_count: 2
  slug: microsoft-graph-mail-email-address-structure
- name: Microsoft Graph Mail Followup Flag Structure
  property_count: 1
  slug: microsoft-graph-mail-followup-flag-structure
- name: Microsoft Graph Mail Internet Message Header Structure
  property_count: 2
  slug: microsoft-graph-mail-internet-message-header-structure
- name: Microsoft Graph Mail Item Body Structure
  property_count: 2
  slug: microsoft-graph-mail-item-body-structure
- name: Microsoft Graph Mail Mail Folder Collection Response Structure
  property_count: 3
  slug: microsoft-graph-mail-mail-folder-collection-response-structure
- name: Microsoft Graph Mail Mail Folder Structure
  property_count: 7
  slug: microsoft-graph-mail-mail-folder-structure
- name: Microsoft Graph Mail Message Collection Response Structure
  property_count: 4
  slug: microsoft-graph-mail-message-collection-response-structure
- name: Microsoft Graph Mail Message Structure
  property_count: 27
  slug: microsoft-graph-mail-message-structure
- name: Microsoft Graph Mail O Data Error Structure
  property_count: 1
  slug: microsoft-graph-mail-o-data-error-structure
- name: Microsoft Graph Mail Recipient Structure
  property_count: 0
  slug: microsoft-graph-mail-recipient-structure
- name: Microsoft Graph Mail Upload Session Structure
  property_count: 3
  slug: microsoft-graph-mail-upload-session-structure
jsonld:
- class_count: 0
  name: Microsoft Graph Mail Context
  property_count: 0
  slug: microsoft-graph-mail-context
- class_count: 0
  name: Microsoft Outlook Context
  property_count: 13
  slug: microsoft-outlook-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.svc.cloud.microsoft over HTTP; 3 tools listed.
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-06-20'
name: Microsoft Outlook
nav: Providers
network: true
overview: 'Microsoft Outlook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Admin.service Announcement API, Chats.chat Message API, Communications.online Meeting Engagement Conversation API, and 32 more. Tagged areas include Calendar, Contacts, Email, Enterprise, and Microsoft.


  The Microsoft Outlook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 4 Spectral governance rulesets.


  Microsoft Outlook''s developer surface includes authentication, changelog, CLI, sandbox, developer portal, getting-started guide, documentation, and 72 more developer resources.'
plans:
- name: Microsoft Outlook Plans Pricing
  plan_count: 5
  slug: microsoft-outlook-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 7
  name: Microsoft Outlook Rate Limits
  slug: microsoft-outlook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Microsoft Outlook — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: microsoft-outlook-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft Outlook — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-outlook-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Microsoft Outlook API Rules
  rule_count: 41
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 5
  slug: microsoft-outlook-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Microsoft Outlook API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: microsoft-outlook-spectral-rules
scopes:
- name: Microsoft Outlook Scopes
  scope_count: 20
  slug: microsoft-outlook-scopes
  summary_line: 20 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.25
  coverage:
    artifact_dirs: 54
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 70.1
    developer_ergonomics: 85.0
    discoverability: 76.7
    operational_transparency: 54.8
  previous_composite: 70.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-outlook/microsoft-outlook-2026-06-20T185517.png
security:
- kind: authentication
  name: Microsoft Outlook Authentication
  slug: microsoft-outlook-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Outlook Domain Security
  slug: microsoft-outlook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Outlook Vulnerability Disclosure
  slug: microsoft-outlook-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Outlook Trust Center
  slug: microsoft-outlook-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: microsoft-outlook-compose-attach-send
  slug: microsoft-outlook-compose-attach-send
  url: https://artifacts.apis.io/microsoft-outlook/skills/microsoft-outlook-compose-attach-send.md
- name: microsoft-outlook-file-into-folder
  slug: microsoft-outlook-file-into-folder
  url: https://artifacts.apis.io/microsoft-outlook/skills/microsoft-outlook-file-into-folder.md
- name: microsoft-outlook-triage-and-reply
  slug: microsoft-outlook-triage-and-reply
  url: https://artifacts.apis.io/microsoft-outlook/skills/microsoft-outlook-triage-and-reply.md
slug: microsoft-outlook
tags:
- Calendar
- Contacts
- Email
- Enterprise
- Microsoft
- Office 365
- Productivity
use_cases:
- Building email client integrations and automation workflows
- Scheduling meetings and managing calendars programmatically
- Syncing contacts between systems
- Creating automated email processing pipelines
- Building productivity dashboards with mail and calendar data
- Extending Outlook with custom add-ins
website: https://www.microsoft.com/
---
