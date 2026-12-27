---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 130
  human_in_the_loop: 0
  name: Front Agentic Access
  operation_count: 254
  slug: front-agentic-access
  summary_line: 254 operations · 130 acting
api_count: 2
apis:
- description: Build embedded UI applications that render inside the Front sidebar to surface third-party context alongside the conversation.
  name: Front Plugin SDK
  slug: front-plugin-sdk
- description: Embed Front's live chat widget on a website or web app to capture live conversations into shared inboxes.
  name: Front Chat Widget
  slug: front-chat-widget
- description: Low-code connector framework for invoking external HTTP APIs from within Front rules and workflows.
  name: Front Connectors
  slug: front-connectors-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Accounts API from Front — 3 operation(s) for accounts.
  name: Front Accounts API
  phrasing_intents:
  - id: list-accounts
    intent: List company accounts
    question: Which accounts belong to our company?
  - id: create-account
    intent: Create an account
    question: How do I create a new account for a customer?
  - id: fetch-an-account
    intent: Get an account
    question: What are the details of one account?
  - id: update-account
    intent: Update an account
    question: How do I rename an existing account?
  - id: delete-an-account
    intent: Delete an account
    question: How do I delete an account?
  - id: list-account-contacts
    intent: List contacts on an account
    question: Which contacts are attached to an account?
  - id: add-contact-to-account
    intent: Add contacts to an account
    question: How do I attach contacts to an account?
  - id: remove-contact-from-account
    intent: Remove contacts from an account
    question: How do I detach contacts from an account?
  phrasing_ops: 8
  slug: front-accounts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Analytics API from Front — 4 operation(s) for analytics.
  name: Front Analytics API
  phrasing_intents:
  - id: create-analytics-export
    intent: Export messages or activities for a period
    question: How do I export my messages or activity events for a date range?
  - id: get-analytics-export
    intent: Check an analytics export
    question: Has my analytics export finished?
  - id: create-analytics-report
    intent: Run an analytics report over a period
    question: How do I run a report on my metrics for a date range?
  - id: get-analytics-report
    intent: Check an analytics report
    question: Has my analytics report finished?
  phrasing_ops: 4
  slug: front-analytics-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Application Message Templates API from Front — 2 operation(s) for application message templates.
  name: Front Application Message Templates API
  phrasing_intents:
  - id: sync-application-message-template
    intent: Import an app message template from WhatsApp or Facebook
    question: How do I import a WhatsApp message template into Front?
  - id: update-application-message-template
    intent: Update an existing app message template
    question: How do I change the blurb of a template already in Front?
  phrasing_ops: 2
  slug: front-application-message-templates-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Applications API from Front — 1 operation(s) for applications.
  name: Front Applications API
  phrasing_intents:
  - id: trigger-app-event
    intent: Trigger an event on an application
    question: How do I fire an event from an application so its workflows run?
  phrasing_ops: 1
  slug: front-applications-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Attachments API from Front — 4 operation(s) for attachments.
  name: Front Attachments API
  phrasing_intents:
  - id: download-attachment-for-a-comment
    intent: Download an attachment attached to a comment
    question: How do I download an attachment that was attached to a comment?
  - id: download-attachment
    intent: Download an attachment by its link
    question: How do I download an attachment when I only have its link?
  - id: download-attachment-for-a-message-template
    intent: Download an attachment attached to a message template
    question: How do I download an attachment that was attached to a message template?
  - id: download-attachment-for-a-message
    intent: Download a message attachment (legacy)
    question: How do I download an attachment file for a message by its link ID?
  phrasing_ops: 4
  slug: front-attachments-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Calls API from Front — 5 operation(s) for calls.
  name: Front Calls API
  phrasing_intents:
  - id: create-call
    intent: Start a call in a channel
    question: How do I start a call in a Front channel?
  - id: update-call
    intent: Update a call's status
    question: How do I mark a call as answered or disconnected?
  - id: add-call-recording
    intent: Add a recording to a call
    question: How do I attach an audio recording to a call?
  - id: add-call-summary
    intent: Add a summary to a call
    question: How do I write a summary of what happened in a call?
  - id: add-call-transcript
    intent: Add a transcript to a call
    question: How do I add a line-by-line transcript to a call?
  phrasing_ops: 5
  slug: front-calls-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Channels API from Front — 6 operation(s) for channels.
  name: Front Channels API
  phrasing_intents:
  - id: update-channel
    intent: Turn a channel on or off
    question: How do I pause a channel without deleting it?
  - id: get-channel
    intent: Get a channel
    question: How do I look up one channel by its ID?
  - id: list-channels
    intent: List all company channels
    question: Which channels does our company have set up?
  - id: validate-channel
    intent: Validate an SMTP channel
    question: How do I check that my SMTP channel settings are correct?
  - id: create-a-channel
    intent: Create a channel in an inbox
    question: How do I add a new channel to an inbox?
  - id: list-teammate-channels
    intent: List a teammate's channels
    question: Which channels is a particular teammate subscribed to?
  - id: list-team-channels
    intent: List a team's channels
    question: Which channels belong to a team or workspace?
  phrasing_ops: 7
  slug: front-channels-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Comments API from Front — 5 operation(s) for comments.
  name: Front Comments API
  phrasing_intents:
  - id: get-comment
    intent: Get a comment
    question: How do I read the text of a single comment?
  - id: update-comment
    intent: Edit a comment
    question: Can I edit the text of a comment I already posted?
  - id: list-comment-mentions
    intent: List who a comment mentions
    question: Which teammates are mentioned in a comment?
  - id: add-comment-reply
    intent: Reply to a comment
    question: How do I reply to a comment in a conversation?
  - id: list-conversation-comments
    intent: List comments in a conversation
    question: What comments have been posted in a conversation?
  - id: add-comment
    intent: Add a comment to a conversation
    question: How do I post a comment in a conversation?
  phrasing_ops: 6
  slug: front-comments-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Contact Groups API from Front — 5 operation(s) for contact groups.
  name: Front Contact Groups API
  phrasing_intents:
  - id: list-groups
    intent: List contact groups
    question: Which contact groups exist in my workspace?
  - id: create-group
    intent: Create a contact group
    question: How do I create a new contact group for my team?
  - id: delete-group
    intent: Delete a contact group
    question: How do I delete a contact group?
  - id: list-contacts-in-group
    intent: List contacts in a contact group
    question: Who belongs to a particular contact group?
  - id: add-contacts-to-group
    intent: Add contacts to a contact group
    question: How do I add several contacts to a contact group at once?
  - id: remove-contacts-from-group
    intent: Remove contacts from a contact group
    question: How do I take contacts out of a contact group?
  - id: list-teammate-groups
    intent: List a teammate's contact groups
    question: Which contact groups belong to a teammate?
  - id: create-teammate-group
    intent: Create a contact group for a teammate
    question: How do I create a contact group owned by a teammate?
  phrasing_ops: 10
  slug: front-contact-groups-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Contact Handles API from Front — 1 operation(s) for contact handles.
  name: Front Contact Handles API
  phrasing_intents:
  - id: add-contact-handle
    intent: Add a handle to a contact
    question: How do I add a customer's phone number to their contact record?
  - id: delete-contact-handle
    intent: Remove a handle from a contact
    question: How do I remove a customer's email from their contact record?
  phrasing_ops: 2
  slug: front-contact-handles-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Contact Lists API from Front — 5 operation(s) for contact lists.
  name: Front Contact Lists API
  phrasing_intents:
  - id: list-contact-lists
    intent: List contact lists
    question: What contact lists exist in my workspace?
  - id: create-contact-list
    intent: Create a contact list
    question: How do I create a new contact list for my team?
  - id: delete-contact-list
    intent: Delete a contact list
    question: How do I delete a contact list I no longer need?
  - id: list-contacts-in-contact-list
    intent: List contacts in a contact list
    question: Which contacts are in a particular contact list?
  - id: add-contacts-to-contact-list
    intent: Add contacts to a contact list
    question: How do I add existing contacts to a contact list?
  - id: remove-contacts-from-contact-list
    intent: Remove contacts from a contact list
    question: How do I take contacts out of a contact list?
  - id: list-teammate-contact-lists
    intent: List a teammate's contact lists
    question: What contact lists does a teammate have?
  - id: create-teammate-contact-list
    intent: Create a contact list for a teammate
    question: How do I create a contact list for a teammate?
  phrasing_ops: 10
  slug: front-contact-lists-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Contact Notes API from Front — 1 operation(s) for contact notes.
  name: Front Contact Notes API
  phrasing_intents:
  - id: list-notes
    intent: List notes on a contact
    question: What notes have been added to a contact?
  - id: add-note
    intent: Add a note to a contact
    question: How do I add a note to a contact?
  phrasing_ops: 2
  slug: front-contact-notes-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Contacts API from Front — 6 operation(s) for contacts.
  name: Front Contacts API
  phrasing_intents:
  - id: list-contacts
    intent: List company contacts
    question: How do I list all the contacts in my company?
  - id: create-contact
    intent: Create a company contact
    question: How do I add a new contact at the company level?
  - id: merge-contacts
    intent: Merge several contacts into one
    question: How do I merge duplicate contacts into a single contact?
  - id: get-contact
    intent: Get a company contact
    question: How do I fetch one company contact by ID?
  - id: update-a-contact
    intent: Update a company contact
    question: How do I rename or update a company contact?
  - id: delete-a-contact
    intent: Delete a company contact
    question: How do I delete a company contact?
  - id: list-contact-conversations
    intent: List a contact's conversations
    question: How do I see all conversations with a particular contact?
  - id: list-teammate-contacts
    intent: List a teammate's contacts
    question: How do I see the contacts a teammate has created?
  phrasing_ops: 11
  slug: front-contacts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Conversations API from Front — 11 operation(s) for conversations.
  name: Front Conversations API
  phrasing_intents:
  - id: list-conversations
    intent: List conversations
    question: Which conversations have been updated most recently?
  - id: create-conversation
    intent: Create a discussion conversation
    question: How do I start a discussion thread that only supports comments?
  - id: search-conversations
    intent: Search conversations
    question: How do I find conversations by keyword?
  - id: get-conversation-by-id
    intent: Get a conversation
    question: What is the subject and status of a conversation?
  - id: update-conversation
    intent: Update a conversation's status, assignee or tags
    question: How do I reassign a conversation to a teammate?
  - id: delete-conversation
    intent: Permanently delete a conversation
    question: How do I permanently delete a conversation that is already in the trash?
  - id: update-conversation-assignee
    intent: Assign or unassign a conversation's owner
    question: How do I hand a conversation over to a different teammate?
  - id: list-conversation-events
    intent: List events for a conversation
    question: What events happened on a conversation, newest first?
  phrasing_ops: 18
  slug: front-conversations-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Custom Fields API from Front — 7 operation(s) for custom fields.
  name: Front Custom Fields API
  phrasing_intents:
  - id: list-account-custom-fields
    intent: List custom fields for accounts
    question: What custom fields can I attach to accounts?
  - id: list-contact-custom-fields
    intent: List custom fields for contacts
    question: What custom fields can I attach to contacts?
  - id: list-conversation-custom-fields
    intent: List custom fields for conversations
    question: What custom fields can I attach to conversations?
  - id: list-custom-fields
    intent: List contact custom fields (deprecated)
    question: Is the old /custom_fields endpoint still supported for contacts?
  - id: list-inbox-custom-fields
    intent: List custom fields for inboxes
    question: What custom fields can I attach to inboxes?
  - id: list-link-custom-fields
    intent: List custom fields for links
    question: What custom fields can I attach to links?
  - id: list-teammate-custom-fields
    intent: List custom fields for teammates
    question: What custom fields can I attach to teammates?
  phrasing_ops: 7
  slug: front-custom-fields-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Drafts API from Front — 4 operation(s) for drafts.
  name: Front Drafts API
  phrasing_intents:
  - id: create-draft
    intent: Start a new conversation draft
    question: How do I start a new conversation by drafting a message to a recipient?
  - id: list-conversation-drafts
    intent: List drafts in a conversation
    question: Which drafts are waiting in a conversation?
  - id: create-draft-reply
    intent: Reply to a conversation with a draft
    question: How do I reply to a conversation by saving a draft instead of sending?
  - id: delete-draft
    intent: Delete a draft
    question: How do I delete a draft I no longer need?
  - id: edit-draft
    intent: Edit a draft message
    question: How do I edit the body of a draft message?
  phrasing_ops: 5
  slug: front-drafts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Events API from Front — 2 operation(s) for events.
  name: Front Events API
  phrasing_intents:
  - id: list-events
    intent: List events across inboxes
    question: What happened in our inboxes recently?
  - id: get-event
    intent: Get one event
    question: What details are recorded for a single event?
  phrasing_ops: 2
  slug: front-events-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Inboxes API from Front — 7 operation(s) for inboxes.
  name: Front Inboxes API
  phrasing_intents:
  - id: list-inboxes
    intent: List the company's inboxes
    question: Which inboxes does my company have set up?
  - id: create-inbox
    intent: Create an inbox in the active workspace
    question: How do I create a new inbox in the oldest active workspace?
  - id: get-inbox
    intent: Get an inbox
    question: What are the details of a particular inbox?
  - id: list-inbox-channels
    intent: List the channels in an inbox
    question: Which channels are connected to an inbox?
  - id: list-inbox-conversations
    intent: List conversations in an inbox
    question: What conversations are in a given inbox?
  - id: list-inbox-access
    intent: List teammates with access to an inbox
    question: Who has access to a particular inbox?
  - id: add-inbox-access
    intent: Give teammates access to an inbox
    question: How do I add teammates to an existing inbox?
  - id: removes-inbox-access
    intent: Remove teammates from an inbox
    question: How do I revoke teammates' access to an inbox?
  phrasing_ops: 12
  slug: front-inboxes-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Knowledge Base Articles API from Front — 6 operation(s) for knowledge base articles.
  name: Front Knowledge Base Articles API
  phrasing_intents:
  - id: get-a-knowledge-base-article
    intent: Get a knowledge base article
    question: How do I read the title and status of a knowledge base article?
  - id: delete-an-article
    intent: Delete a knowledge base article
    question: How do I delete a knowledge base article and all its translations?
  - id: get-knowledge-base-article-with-content-in-default-locale
    intent: Get an article's content in the default locale
    question: How do I read the default-locale content of a knowledge base article?
  - id: update-article-content-in-default-locale
    intent: Update an article's default-locale content
    question: How do I edit the main English content of a knowledge base article?
  - id: download-attachment-from-an-article
    intent: Download an attachment from a knowledge base article
    question: How do I download a file attached to a knowledge base article?
  - id: get-knowledge-base-article-with-content-in-specified-locale
    intent: Get an article's content in a locale
    question: How do I read a knowledge base article in a specific language?
  - id: update-article-content-in-specified-locale
    intent: Update an article's content in a locale
    question: How do I edit a knowledge base article's content in a specific language?
  - id: list-articles-in-a-category
    intent: List articles in a knowledge base category
    question: Which articles are in a knowledge base category?
  phrasing_ops: 9
  slug: front-knowledge-base-articles-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Knowledge Base Categories API from Front — 4 operation(s) for knowledge base categories.
  name: Front Knowledge Base Categories API
  phrasing_intents:
  - id: get-a-knowledge-base-category
    intent: Get a knowledge base category
    question: How do I fetch a knowledge base category by ID?
  - id: delete-a-knowledge-base-category
    intent: Delete a knowledge base category
    question: What happens to articles when I delete a knowledge base category?
  - id: get-knowledge-base-category-content-in-default-locale
    intent: Get a category's content in the default locale
    question: How do I read a knowledge base category's content in the default locale?
  - id: update-knowledge-base-category-in-default-locale
    intent: Update a category's content in the default locale
    question: How do I rename a knowledge base category in the default locale?
  - id: get-knowledge-base-category-with-content-in-specified-locale
    intent: Get a category's content in a locale
    question: How do I fetch a knowledge base category's content in a specific locale?
  - id: update-knowledge-base-category-in-specified-locale
    intent: Update a category's content in a locale
    question: How do I change a knowledge base category's name in a specific locale?
  - id: list-categories-in-a-knowledge-base
    intent: List categories in a knowledge base
    question: Which categories are in my knowledge base?
  phrasing_ops: 7
  slug: front-knowledge-base-categories-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Knowledge Bases API from Front — 8 operation(s) for knowledge bases.
  name: Front Knowledge Bases API
  phrasing_intents:
  - id: list-knowledge-bases
    intent: List knowledge bases
    question: Which knowledge bases exist in my company?
  - id: create-a-knowledge-base
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  - id: get-a-knowledge-base
    intent: Get a knowledge base
    question: What are the details of one knowledge base?
  - id: create-article-in-a-knowledge-base-in-default-locale
    intent: Create an article in a knowledge base (default locale)
    question: How do I add an article to a knowledge base in the default locale?
  - id: create-knowledge-base-category-in-default-locale
    intent: Create a category in a knowledge base (default locale)
    question: How do I create a category inside a knowledge base in the default locale?
  - id: get-a-knowledge-base-with-content-in-default-locale
    intent: Get a knowledge base's content (default locale)
    question: How do I see the full content of a knowledge base in the default locale?
  - id: update-knowledge-base-in-default-locale
    intent: Update a knowledge base (default locale)
    question: How do I rename a knowledge base in the default locale?
  - id: create-article-in-a-knowledge-base-in-specified-locale
    intent: Create a knowledge base article
    question: How do I add an FAQ article to a knowledge base in a specific locale?
  phrasing_ops: 11
  slug: front-knowledge-bases-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Links API from Front — 3 operation(s) for links.
  name: Front Links API
  phrasing_intents:
  - id: list-links
    intent: List the company's links
    question: Which links are connected to my account?
  - id: create-link
    intent: Create a link
    question: How do I create a link that points to an external URL?
  - id: get-link
    intent: Get a link
    question: What URL does a given link point to?
  - id: update-a-link
    intent: Rename a link
    question: Can I rename an existing link?
  - id: list-link-conversations
    intent: List conversations on a link
    question: Which conversations are on a given link?
  phrasing_ops: 5
  slug: front-links-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Message Template Folders API from Front — 5 operation(s) for message template folders.
  name: Front Message Template Folders API
  phrasing_intents:
  - id: list-folders
    intent: List message template folders
    question: Which message template folders exist in my workspace?
  - id: create-folder
    intent: Create a message template folder
    question: How do I create a new folder for message templates?
  - id: get-folder
    intent: Get a message template folder
    question: What are the details of one message template folder?
  - id: update-folder
    intent: Rename or move a message template folder
    question: Can I rename an existing message template folder?
  - id: delete-folder
    intent: Delete a message template folder
    question: How do I delete a message template folder?
  - id: get-child-folders
    intent: List child folders of a folder
    question: What folders sit inside a given message template folder?
  - id: create-child-folder
    intent: Create a folder inside another folder
    question: How do I create a folder nested under an existing folder?
  - id: list-teammate-folders
    intent: List a teammate's message template folders
    question: Which message template folders belong to a teammate?
  phrasing_ops: 11
  slug: front-message-template-folders-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Message Templates API from Front — 5 operation(s) for message templates.
  name: Front Message Templates API
  phrasing_intents:
  - id: get-child-templates
    intent: List the child message templates of a folder
    question: Which message templates live inside a particular template folder?
  - id: create-child-template
    intent: Create a child template in a folder
    question: How do I add a new message template to an existing template folder?
  - id: list-message-templates
    intent: List my message templates
    question: What message templates do I have saved?
  - id: create-message-template
    intent: Create a message template in my workspace
    question: How do I save a reusable reply as a message template?
  - id: get-message-template
    intent: Get a message template
    question: What subject and body does a specific message template have?
  - id: update-message-template
    intent: Update a message template
    question: Can I change the subject or body of an existing message template?
  - id: delete-message-template
    intent: Delete a message template
    question: How do I remove a message template I no longer use?
  - id: list-teammate-message-templates
    intent: List a teammate's message templates
    question: What message templates does a teammate have saved?
  phrasing_ops: 11
  slug: front-message-templates-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Messages API from Front — 9 operation(s) for messages.
  name: Front Messages API
  phrasing_intents:
  - id: update-external-message-status
    intent: Report an outbound message's delivery status
    question: How does an SMS provider tell Front a sent message failed?
  - id: sync-inbound-message
    intent: Import an inbound message from a channel
    question: How do I import a message received by my SMS provider into Front?
  - id: sync-outbound-message
    intent: Import an outbound message from a channel
    question: How do I import a message sent from my own system into Front?
  - id: receive-custom-messages
    intent: Receive a custom message from a custom channel
    question: How do I receive a custom message in Front from a custom channel?
  - id: create-message
    intent: Send a new message from a channel
    question: How do I send a new message from a channel and start a conversation?
  - id: create-message-reply
    intent: Reply to a conversation
    question: How do I reply to an existing conversation?
  - id: import-inbox-message
    intent: Import a message into an inbox
    question: How do I import a historical conversation into an inbox?
  - id: get-message
    intent: Get a message
    question: How do I fetch a message by its ID?
  phrasing_ops: 10
  slug: front-messages-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Rules API from Front — 5 operation(s) for rules.
  name: Front Rules API
  phrasing_intents:
  - id: list-all-company-rules
    intent: List all company rules
    question: What rules apply across my whole company?
  - id: list-rules
    intent: List a teammate's rules
    question: Which rules apply to a teammate?
  - id: get-rule
    intent: Get a rule
    question: How do I fetch one rule by its ID?
  - id: list-teammate-rules
    intent: List a teammate's rules
    question: What rules does one teammate have set up?
  - id: list-team-rules
    intent: List a team's rules
    question: Which rules apply to a team?
  phrasing_ops: 5
  slug: front-rules-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Shifts API from Front — 5 operation(s) for shifts.
  name: Front Shifts API
  phrasing_intents:
  - id: list-shifts
    intent: List all shifts
    question: Which shifts are set up in my team?
  - id: create-shift
    intent: Create a shift in the active workspace
    question: How do I create a shift in the oldest active workspace my token can access?
  - id: get-shift
    intent: Get a shift
    question: What are the details of one shift?
  - id: update-shift
    intent: Update a shift
    question: Can I change the name or color of an existing shift?
  - id: list-shifts-teammates
    intent: List teammates on a shift
    question: Who is assigned to a particular shift?
  - id: add-teammates-to-shift
    intent: Add teammates to a shift
    question: How do I add more teammates to an existing shift?
  - id: remove-teammates-from-shift
    intent: Remove teammates from a shift
    question: Can I take teammates off a shift?
  - id: list-teammate-shifts
    intent: List shifts a teammate is on
    question: Which shifts is a particular teammate assigned to?
  phrasing_ops: 10
  slug: front-shifts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Signatures API from Front — 3 operation(s) for signatures.
  name: Front Signatures API
  phrasing_intents:
  - id: get-signatures
    intent: Get one signature
    question: How do I view a single signature by ID?
  - id: update-signature
    intent: Update a signature
    question: Can I change the sender info shown on emails a signature sends?
  - id: delete-signature
    intent: Delete a signature
    question: How do I remove a signature from a teammate?
  - id: list-teammate-signatures
    intent: List a teammate's signatures
    question: Which signatures does a teammate have?
  - id: create-teammate-signature
    intent: Create a teammate's signature
    question: How do I add a new signature for a teammate?
  - id: list-team-signatures
    intent: List a team's shared signatures
    question: What shared signatures exist for a team?
  - id: create-team-signature
    intent: Create a team's shared signature
    question: How do I create a shared signature for a team?
  phrasing_ops: 7
  slug: front-signatures-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Statuses API from Front — 2 operation(s) for statuses.
  name: Front Statuses API
  phrasing_intents:
  - id: list-company-ticket-statuses
    intent: List ticket statuses
    question: What ticket statuses are available for my company?
  - id: get-ticket-status-by-id
    intent: Get a ticket status
    question: How do I look up one ticket status by its ID?
  phrasing_ops: 2
  slug: front-statuses-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Tags API from Front — 7 operation(s) for tags.
  name: Front Tags API
  phrasing_intents:
  - id: list-company-tags
    intent: List company tags
    question: What company tags exist in my workspace?
  - id: create-company-tag
    intent: Create a company tag
    question: How do I create a company tag for my workspace?
  - id: list-tags
    intent: List all tags across the company
    question: Which tags does my API token have access to across the company?
  - id: create-tag
    intent: Create a tag in the oldest team (legacy)
    question: Can I still create a tag in the oldest team with the legacy endpoint?
  - id: get-tag
    intent: Get a tag
    question: What name and color does a particular tag have?
  - id: update-a-tag
    intent: Update a tag
    question: How do I rename a tag or change its highlight color?
  - id: delete-tag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: list-tag-children
    intent: List a tag's children
    question: Which tags are children of a given tag?
  phrasing_ops: 14
  slug: front-tags-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Teammate groups API from Front — 5 operation(s) for teammate groups.
  name: Front Teammate groups API
  phrasing_intents:
  - id: list-company-teammate-groups
    intent: List teammate groups
    question: Which teammate groups exist in my company?
  - id: create-company-teammate-group
    intent: Create a teammate group
    question: How do I create a new teammate group?
  - id: get-company-teammate-group
    intent: Get a teammate group
    question: What permissions does a particular teammate group have?
  - id: update-a-company-teammate-group
    intent: Update a teammate group
    question: Can I rename an existing teammate group?
  - id: delete-company-teammate-group
    intent: Delete a teammate group
    question: How do I delete a teammate group?
  - id: list-company-teammate-group-team-inboxes
    intent: List inboxes a teammate group can access
    question: Which inboxes can a teammate group access through its teams?
  - id: add-company-teammate-group-team-inboxes
    intent: Link non-public inboxes to a teammate group
    question: How do I give a teammate group access to non-public inboxes?
  - id: remove-company-teammate-group-team-inboxes
    intent: Unlink inboxes from a teammate group
    question: How do I revoke a teammate group's access to inboxes?
  phrasing_ops: 14
  slug: front-teammate-groups-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Teammates API from Front — 4 operation(s) for teammates.
  name: Front Teammates API
  phrasing_intents:
  - id: list-teammates
    intent: List the teammates in the company
    question: Who are the teammates in our company?
  - id: get-teammate
    intent: Get a teammate
    question: How do I look up one teammate by ID or email?
  - id: update-teammate
    intent: Update a teammate's details
    question: Can I change a teammate's name or availability?
  - id: list-assigned-conversations
    intent: List conversations assigned to a teammate
    question: Which conversations are assigned to a teammate?
  - id: list-teammate-inboxes
    intent: List inboxes a teammate has access to
    question: Which inboxes does a teammate have access to?
  phrasing_ops: 5
  slug: front-teammates-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Teams API from Front — 3 operation(s) for teams.
  name: Front Teams API
  phrasing_intents:
  - id: list-teams
    intent: List teams
    question: Which teams are set up in our company?
  - id: get-team
    intent: Get a team
    question: What are the details of one team?
  - id: add-teammates-to-team
    intent: Add teammates to a team
    question: How do I add new teammates to a team?
  - id: remove-teammates-from-team
    intent: Remove teammates from a team
    question: How do I take teammates off a team?
  phrasing_ops: 4
  slug: front-teams-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Time Off API from Front — 3 operation(s) for time off.
  name: Front Time Off API
  phrasing_intents:
  - id: list-teammate-time-offs
    intent: List one teammate's time off
    question: How do I see a teammate's vacation and leave time off?
  - id: create-time-off
    intent: Book time off for a teammate
    question: How do I book a vacation for a teammate?
  - id: list-team-time-offs
    intent: List time off for everyone on a team
    question: Which teammates are on leave across the whole team?
  - id: get-time-off
    intent: Get a time off record
    question: What are the start and end dates of a specific time off?
  - id: update-time-off
    intent: Change a time off record
    question: Can I extend a teammate's time off?
  - id: delete-time-off
    intent: Delete a time off record
    question: How do I remove a teammate's time off?
  phrasing_ops: 6
  slug: front-time-off-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Token Identity API from Front — 1 operation(s) for token identity.
  name: Front Token Identity API
  phrasing_intents:
  - id: api-token-details
    intent: Get the details of my API token
    question: Which API token am I using right now?
  phrasing_ops: 1
  slug: front-token-identity-api
- baseURL: https://api2.frontapp.com
  baseurl_source: spec
  description: The Views API from Front — 4 operation(s) for views.
  name: Front Views API
  phrasing_intents:
  - id: list-team-views
    intent: List a team's views
    question: What views are set up for a team?
  - id: create-team-view
    intent: Create a team view
    question: How do I create a view for a team?
  - id: list-views
    intent: List my views
    question: Which views can I see?
  - id: get-view
    intent: Get a view
    question: What filters does a particular view use?
  - id: update-view
    intent: Update a view
    question: Can I change the filters on an existing view?
  - id: add-view-teammates
    intent: Add a view to teammates' sidebars
    question: How do I make a view visible in teammates' sidebars?
  phrasing_ops: 6
  slug: front-views-api
artifact_total: 98
collections:
- collection_type: open
  name: Channel Accounts API
  slug: open-front-accounts-api
- collection_type: open
  name: Channel Accounts Analytics API
  slug: open-front-analytics-api
- collection_type: open
  name: Channel Accounts Application Message Templates API
  slug: open-front-application-message-templates-api
- collection_type: open
  name: Channel Accounts Applications API
  slug: open-front-applications-api
- collection_type: open
  name: Channel Accounts Attachments API
  slug: open-front-attachments-api
- collection_type: open
  name: Channel Accounts Calls API
  slug: open-front-calls-api
- collection_type: open
  name: Channel API
  slug: open-front-channel-api
- collection_type: open
  name: Channel Accounts Channels API
  slug: open-front-channels-api
- collection_type: open
  name: Channel Accounts Comments API
  slug: open-front-comments-api
- collection_type: open
  name: Channel Accounts Contact Groups API
  slug: open-front-contact-groups-api
- collection_type: open
  name: Channel Accounts Contact Handles API
  slug: open-front-contact-handles-api
- collection_type: open
  name: Channel Accounts Contact Lists API
  slug: open-front-contact-lists-api
- collection_type: open
  name: Channel Accounts Contact Notes API
  slug: open-front-contact-notes-api
- collection_type: open
  name: Channel Accounts Contacts API
  slug: open-front-contacts-api
- collection_type: open
  name: Channel Accounts Conversations API
  slug: open-front-conversations-api
- collection_type: open
  name: Core API
  slug: open-front-core-api
- collection_type: open
  name: Channel Accounts Custom Fields API
  slug: open-front-custom-fields-api
- collection_type: open
  name: Channel Accounts Drafts API
  slug: open-front-drafts-api
- collection_type: open
  name: Channel Accounts Events API
  slug: open-front-events-api
- collection_type: open
  name: Channel Accounts Inboxes API
  slug: open-front-inboxes-api
- collection_type: open
  name: Channel Accounts Knowledge Base Articles API
  slug: open-front-knowledge-base-articles-api
- collection_type: open
  name: Channel Accounts Knowledge Base Categories API
  slug: open-front-knowledge-base-categories-api
- collection_type: open
  name: Channel Accounts Knowledge Bases API
  slug: open-front-knowledge-bases-api
- collection_type: open
  name: Channel Accounts Links API
  slug: open-front-links-api
- collection_type: open
  name: Channel Accounts Message Template Folders API
  slug: open-front-message-template-folders-api
- collection_type: open
  name: Channel Accounts Message Templates API
  slug: open-front-message-templates-api
- collection_type: open
  name: Channel Accounts Messages API
  slug: open-front-messages-api
- collection_type: open
  name: Channel Accounts Rules API
  slug: open-front-rules-api
- collection_type: open
  name: Channel Accounts Shifts API
  slug: open-front-shifts-api
- collection_type: open
  name: Channel Accounts Signatures API
  slug: open-front-signatures-api
- collection_type: open
  name: Channel Accounts Statuses API
  slug: open-front-statuses-api
- collection_type: open
  name: Channel Accounts Tags API
  slug: open-front-tags-api
- collection_type: open
  name: Channel Accounts Teammate groups API
  slug: open-front-teammate-groups-api
- collection_type: open
  name: Channel Accounts Teammates API
  slug: open-front-teammates-api
- collection_type: open
  name: Channel Accounts Teams API
  slug: open-front-teams-api
- collection_type: open
  name: Channel Accounts Time Off API
  slug: open-front-time-off-api
- collection_type: open
  name: Channel Accounts Token Identity API
  slug: open-front-token-identity-api
- collection_type: open
  name: Channel Accounts Views API
  slug: open-front-views-api
common:
- group: other
  href: https://artifacts.apis.io/front/vendor-facets/front-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/front-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/front/capabilities/front-capability-edges.yml
  title: Front Business Capability Map
  type: CapabilityMap
  url: capabilities/front-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/front/agentic-access/front-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/front-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/front/security/front-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/front-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/front/security/front-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/front-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/front/security/front-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/front-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/front/authentication/front-authentication.yml
  title: ''
  type: Authentication
  url: authentication/front-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/frontapp
- group: company
  title: ''
  type: Website
  url: https://front.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.frontapp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.frontapp.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://front.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.frontapp.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.frontapp.com/
- group: company
  title: ''
  type: Blog
  url: https://front.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.frontapp.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/frontapp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://front.com/legal/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://front.com/legal/terms
- group: auth
  title: ''
  type: Authentication
  url: https://dev.frontapp.com/docs/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://dev.frontapp.com/docs/rate-limiting
- group: design
  title: ''
  type: Webhooks
  url: https://dev.frontapp.com/reference/webhooks
- group: commercial
  href: https://artifacts.apis.io/front/plans/front-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/front-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/front/rate-limits/front-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/front-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/front/finops/front-finops.yml
  title: ''
  type: FinOps
  url: finops/front-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://front.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://dev.frontapp.com/llms.txt
- group: other
  href: https://artifacts.apis.io/front/privacy/front-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/front-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/front/compliance/front-compliance.yml
  title: ''
  type: Attestations
  url: compliance/front-compliance.yml
created: '2026-05-08'
description: Front is a customer operations platform unifying shared inboxes, chat, SMS, social, and CRM workflows. Front exposes a Core API (conversations, messages, channels, contacts, teammates, analytics), a Channels API for custom messaging integrations, a Plugin SDK for embedded UI apps, a Chat Widget, and Connectors for low-code automations.
features:
- REST API at https://api2.frontapp.com/ (JSON)
- OAuth 2 and API token authentication
- Starter $25/seat/mo (up to 10 seats), Professional $65, Enterprise $105
- 24% off when billed annually
- AI add-ons - Copilot $20, Smart QA $20, Smart CSAT $10, bundle $25 per seat/mo
- API rate-limit increase add-on at $200 per +100 rpm/month
- Rate limits 50/100/200 rpm by plan, partner OAuth 120 rpm separate bucket
- Channels Platform API for custom messaging integrations
- Plugin SDK for embedded sidebar applications
- Connectors for low-code external HTTP integrations
- HMAC-signed webhook deliveries
finops:
- has_sources: true
  method: derived
  name: Front Finops
  primary_unit: seat
  service_category: ''
  slug: front-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/front.png
layout: provider
modified: '2026-05-30'
name: Front
nav: Providers
network: true
overview: 'Front publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Accounts API, Analytics API, Application Message Templates API, and 36 more. Tagged areas include Customer Service, Email, Inbox, Customer Operations, and Collaboration.


  The Front catalog on APIs.io includes 1 Spectral governance ruleset.


  Front''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 23 more developer resources.'
plans:
- name: Front Plans Pricing
  plan_count: 10
  slug: front-plans-pricing
- name: Front Price Estimates
  plan_count: 0
  slug: front-price-estimates
random_paper: 33
rate_limits:
- limit_count: 11
  name: Front Rate Limits
  slug: front-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Front API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 11
  slug: front-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 50.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 26
    catalog_earned: 58.5
    catalog_earned_first_party: 24.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 13.6
    contract_quality: 57.6
    developer_ergonomics: 29.1
    discoverability: 55.4
    operational_transparency: 60.7
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.6
      total: 37
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/front/front-2026-06-20T181553.png
security:
- kind: authentication
  name: Front Authentication
  slug: front-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Front Domain Security
  slug: front-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Front Vulnerability Disclosure
  slug: front-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Front Trust Center
  slug: front-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: front
tags:
- Customer Service
- Email
- Inbox
- Customer Operations
- Collaboration
- Omnichannel
website: https://front.com/
---
