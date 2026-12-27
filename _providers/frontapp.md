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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 132
  human_in_the_loop: 0
  name: FrontApp Agentic Access
  operation_count: 257
  slug: frontapp-agentic-access
  summary_line: 257 operations · 132 acting
api_count: 2
apis:
- description: The Front Core API is a REST API over Front's shared-inbox platform. It exposes conversations, messages, drafts, comments, contacts, accounts, inboxes, channels, tags, teammates, teams, knowledge base
  name: Front Core API
  slug: frontapp-core-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Accounts API from FrontApp — 3 operation(s) for accounts.
  name: FrontApp Accounts API
  phrasing_intents:
  - id: list-accounts
    intent: List company accounts
    question: Which company accounts exist in our Front account?
  - id: create-account
    intent: Create a company account
    question: How do I create a new account for a customer?
  - id: fetch-an-account
    intent: Get a company account
    question: What are the details of one company account?
  - id: update-account
    intent: Update a company account
    question: Can I rename an existing account?
  - id: delete-an-account
    intent: Delete a company account
    question: How do I delete a customer account?
  - id: list-account-contacts
    intent: List contacts on an account
    question: Which contacts are linked to a given account?
  - id: add-contact-to-account
    intent: Add contacts to an account
    question: How do I link existing contacts to an account?
  - id: remove-contact-from-account
    intent: Remove contacts from an account
    question: How do I unlink contacts from an account?
  phrasing_ops: 8
  slug: frontapp-accounts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Analytics API from FrontApp — 4 operation(s) for analytics.
  name: FrontApp Analytics API
  phrasing_intents:
  - id: create-analytics-export
    intent: Export messages or activities for analytics
    question: How do I export my messages or activities for analytics over a date range?
  - id: get-analytics-export
    intent: Check an analytics export
    question: Has my analytics export finished?
  - id: create-analytics-report
    intent: Create an analytics report
    question: How do I build a report of metrics over a time period?
  - id: get-analytics-report
    intent: Check an analytics report
    question: Is my analytics report ready?
  phrasing_ops: 4
  slug: frontapp-analytics-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Application Message Templates API from FrontApp — 2 operation(s) for application message templates.
  name: FrontApp Application Message Templates API
  phrasing_intents:
  - id: sync-application-message-template
    intent: Import an external message template into a channel
    question: How do I import a WhatsApp or Facebook message template into a channel?
  - id: update-application-message-template
    intent: Update an existing application message template
    question: How do I change the status or blurb of a message template already in Front?
  - id: delete-application-message-template
    intent: Delete an external message template from a channel
    question: How do I remove a message template from a channel after it was deleted externally?
  phrasing_ops: 3
  slug: frontapp-application-message-templates-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Applications API from FrontApp — 1 operation(s) for applications.
  name: FrontApp Applications API
  phrasing_intents:
  - id: trigger-app-event
    intent: Trigger an event on an application
    question: How do I fire an event from my app so it triggers Front workflows?
  phrasing_ops: 1
  slug: frontapp-applications-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Attachments API from FrontApp — 4 operation(s) for attachments.
  name: FrontApp Attachments API
  phrasing_intents:
  - id: download-attachment-for-a-comment
    intent: Download an attachment from a comment
    question: How do I download an attachment that was attached to a comment?
  - id: download-attachment
    intent: Download an attachment by link ID
    question: How do I download an attachment file when I only have its link ID?
  - id: download-attachment-for-a-message-template
    intent: Download an attachment from a message template
    question: How do I download an attachment that was attached to a message template?
  - id: download-attachment-for-a-message
    intent: Download an attachment from a message
    question: How do I fetch an attachment file from a message for a channel?
  phrasing_ops: 4
  slug: frontapp-attachments-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Calls API from FrontApp — 5 operation(s) for calls.
  name: FrontApp Calls API
  phrasing_intents:
  - id: create-call
    intent: Start a call in a channel
    question: How do I create a call in a Front channel?
  - id: update-call
    intent: Update a call's status
    question: How do I mark a call as ended or in progress?
  - id: add-call-recording
    intent: Attach a call recording
    question: How do I attach a voicemail recording to a call?
  - id: add-call-summary
    intent: Add a call summary
    question: How do I write a summary of what happened in a call?
  - id: add-call-transcript
    intent: Add a call transcript
    question: How do I upload a line-by-line transcript of a call?
  phrasing_ops: 5
  slug: frontapp-calls-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Channels API from FrontApp — 6 operation(s) for channels.
  name: FrontApp Channels API
  phrasing_intents:
  - id: update-channel
    intent: Update a channel
    question: How do I turn a channel on or off?
  - id: get-channel
    intent: Get a channel
    question: What are the settings of one channel?
  - id: list-channels
    intent: List company channels
    question: Which channels does my company have?
  - id: validate-channel
    intent: Validate an SMTP channel
    question: How do I check that an SMTP channel's settings are correct?
  - id: create-a-channel
    intent: Create a channel in an inbox
    question: How do I add a new email channel to an inbox?
  - id: list-teammate-channels
    intent: List a teammate's channels
    question: Which channels does a teammate have access to?
  - id: list-team-channels
    intent: List a team's channels
    question: What channels belong to a team?
  phrasing_ops: 7
  slug: frontapp-channels-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Comments API from FrontApp — 4 operation(s) for comments.
  name: FrontApp Comments API
  phrasing_intents:
  - id: get-comment
    intent: Get a comment
    question: How do I read the text of a comment in a conversation?
  - id: update-comment
    intent: Edit a comment
    question: Can I edit the text of a comment I already posted?
  - id: list-comment-mentions
    intent: List teammates mentioned in a comment
    question: Who was mentioned in a particular comment?
  - id: add-comment-reply
    intent: Reply to a comment
    question: How do I reply to a comment in a conversation?
  - id: list-conversation-comments
    intent: List comments in a conversation
    question: What comments have been posted in a conversation?
  - id: add-comment
    intent: Comment on a conversation
    question: How do I post a comment on a conversation?
  phrasing_ops: 6
  slug: frontapp-comments-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Contact Groups API from FrontApp — 5 operation(s) for contact groups.
  name: FrontApp Contact Groups API
  phrasing_intents:
  - id: list-groups
    intent: List contact groups
    question: Which contact groups exist in my workspace?
  - id: create-group
    intent: Create a contact group
    question: How do I create a new contact group?
  - id: delete-group
    intent: Delete a contact group
    question: How do I delete a contact group?
  - id: list-contacts-in-group
    intent: List contacts in a contact group
    question: Who belongs to a particular contact group?
  - id: add-contacts-to-group
    intent: Add contacts to a contact group
    question: How do I add contacts to an existing contact group?
  - id: remove-contacts-from-group
    intent: Remove contacts from a contact group
    question: How do I take contacts out of a contact group?
  - id: list-teammate-groups
    intent: List a teammate's contact groups
    question: Which contact groups does a teammate have?
  - id: create-teammate-group
    intent: Create a contact group for a teammate
    question: How do I create a contact group that belongs to a teammate?
  phrasing_ops: 10
  slug: frontapp-contact-groups-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Contact Handles API from FrontApp — 1 operation(s) for contact handles.
  name: FrontApp Contact Handles API
  phrasing_intents:
  - id: add-contact-handle
    intent: Add a handle to a contact
    question: How do I add a phone number to a customer's profile?
  - id: delete-contact-handle
    intent: Remove a handle from a contact
    question: How do I remove a phone number from a contact?
  phrasing_ops: 2
  slug: frontapp-contact-handles-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Contact Lists API from FrontApp — 5 operation(s) for contact lists.
  name: FrontApp Contact Lists API
  phrasing_intents:
  - id: list-contact-lists
    intent: List contact lists
    question: Which contact lists exist in my workspace?
  - id: create-contact-list
    intent: Create a contact list
    question: How do I create a new contact list for my team?
  - id: delete-contact-list
    intent: Delete a contact list
    question: How do I delete a contact list I no longer use?
  - id: list-contacts-in-contact-list
    intent: List contacts in a contact list
    question: Who is on a particular contact list?
  - id: add-contacts-to-contact-list
    intent: Add contacts to a contact list
    question: How do I add existing contacts to a contact list?
  - id: remove-contacts-from-contact-list
    intent: Remove contacts from a contact list
    question: How do I take contacts off a contact list?
  - id: list-teammate-contact-lists
    intent: List a teammate's contact lists
    question: Which contact lists belong to a teammate?
  - id: create-teammate-contact-list
    intent: Create a contact list for a teammate
    question: How do I create a contact list for a teammate?
  phrasing_ops: 10
  slug: frontapp-contact-lists-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Contact Notes API from FrontApp — 1 operation(s) for contact notes.
  name: FrontApp Contact Notes API
  phrasing_intents:
  - id: list-notes
    intent: List notes on a contact
    question: What notes have been added to a contact?
  - id: add-note
    intent: Add a note to a contact
    question: How do I add a note to a contact?
  phrasing_ops: 2
  slug: frontapp-contact-notes-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Contacts API from FrontApp — 6 operation(s) for contacts.
  name: FrontApp Contacts API
  phrasing_intents:
  - id: list-contacts
    intent: List company contacts
    question: Who are all the contacts in my company?
  - id: create-contact
    intent: Create a company contact
    question: How do I add a new person to the company contacts?
  - id: merge-contacts
    intent: Merge several contacts into one
    question: How do I combine duplicate contacts into a single contact?
  - id: get-contact
    intent: Get a company contact
    question: What details are stored for a company contact?
  - id: update-a-contact
    intent: Update a company contact
    question: How do I change a company contact's name or description?
  - id: delete-a-contact
    intent: Delete a company contact
    question: How do I remove a contact from the company contacts?
  - id: list-contact-conversations
    intent: List a contact's conversations
    question: Which conversations has a particular contact had?
  - id: list-teammate-contacts
    intent: List a teammate's contacts
    question: What contacts does a teammate have?
  phrasing_ops: 11
  slug: frontapp-contacts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Conversations API from FrontApp — 12 operation(s) for conversations.
  name: FrontApp Conversations API
  phrasing_intents:
  - id: list-conversations
    intent: List conversations
    question: How do I see all conversations in my company?
  - id: create-conversation
    intent: Create a discussion or task conversation
    question: How do I start a discussion or task conversation?
  - id: search-conversations
    intent: Search conversations
    question: How do I find conversations by keyword?
  - id: get-conversation-by-id
    intent: Get a conversation
    question: How do I read one conversation?
  - id: update-conversation
    intent: Update a conversation's assignee, status or tags
    question: How do I assign a conversation to a teammate?
  - id: delete-conversation
    intent: Permanently delete a conversation
    question: How do I permanently delete a conversation?
  - id: update-conversation-assignee
    intent: Assign or unassign a conversation's owner
    question: Can I unassign a conversation by setting the assignee to null?
  - id: list-conversation-events
    intent: List events for a conversation
    question: What events happened on a conversation?
  phrasing_ops: 20
  slug: frontapp-conversations-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Custom Fields API from FrontApp — 7 operation(s) for custom fields.
  name: FrontApp Custom Fields API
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
  slug: frontapp-custom-fields-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Drafts API from FrontApp — 4 operation(s) for drafts.
  name: FrontApp Drafts API
  phrasing_intents:
  - id: create-draft
    intent: Start a new conversation draft
    question: How do I start a new conversation from a teammate's inbox?
  - id: list-conversation-drafts
    intent: List drafts in a conversation
    question: What drafts are waiting in a conversation?
  - id: create-draft-reply
    intent: Reply to a conversation with a draft
    question: How do I reply to a conversation with a draft?
  - id: delete-draft
    intent: Delete a draft
    question: How do I delete a draft I no longer need?
  - id: edit-draft
    intent: Edit a draft message
    question: How do I edit a draft message I created?
  phrasing_ops: 5
  slug: frontapp-drafts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Events API from FrontApp — 2 operation(s) for events.
  name: FrontApp Events API
  phrasing_intents:
  - id: list-events
    intent: List events across inboxes
    question: What happened in our inboxes today?
  - id: get-event
    intent: Get one event
    question: What details does a single event record contain?
  phrasing_ops: 2
  slug: frontapp-events-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Inboxes API from FrontApp — 7 operation(s) for inboxes.
  name: FrontApp Inboxes API
  phrasing_intents:
  - id: list-inboxes
    intent: List company inboxes
    question: Which inboxes does our company have set up?
  - id: create-inbox
    intent: Create an inbox in the active workspace
    question: How do I create a new inbox in the oldest active workspace?
  - id: get-inbox
    intent: Get an inbox
    question: What are the details of a specific inbox?
  - id: list-inbox-channels
    intent: List the channels in an inbox
    question: Which email and chat channels are in an inbox?
  - id: list-inbox-conversations
    intent: List conversations in an inbox
    question: What conversations are in a given inbox?
  - id: list-inbox-access
    intent: List teammates with access to an inbox
    question: Who has access to a particular inbox?
  - id: add-inbox-access
    intent: Give teammates access to an inbox
    question: How do I let teammates read an existing inbox?
  - id: removes-inbox-access
    intent: Remove teammates from an inbox
    question: How do I stop teammates from reading an inbox?
  phrasing_ops: 12
  slug: frontapp-inboxes-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Knowledge Base Articles API from FrontApp — 6 operation(s) for knowledge base articles.
  name: FrontApp Knowledge Base Articles API
  phrasing_intents:
  - id: get-a-knowledge-base-article
    intent: Get a knowledge base article
    question: How do I fetch a single knowledge base article by ID?
  - id: delete-an-article
    intent: Delete a knowledge base article
    question: How do I delete a knowledge base article and all its translations?
  - id: get-knowledge-base-article-with-content-in-default-locale
    intent: Get a knowledge base article's default-locale content
    question: How do I read the default-locale content of a knowledge base article?
  - id: update-article-content-in-default-locale
    intent: Update a knowledge base article's default-locale content
    question: Can I edit an article's default language HTML content?
  - id: download-attachment-from-an-article
    intent: Download an attachment from a knowledge base article
    question: How do I download an attachment that's attached to a knowledge base article?
  - id: get-knowledge-base-article-with-content-in-specified-locale
    intent: Get a knowledge base article in a locale
    question: How do I read a knowledge base article in a specific language?
  - id: update-article-content-in-specified-locale
    intent: Update a knowledge base article in a locale
    question: How do I edit a knowledge base article's content for a specific locale?
  - id: list-articles-in-a-category
    intent: List articles in a knowledge base category
    question: Which articles are in a particular knowledge base category?
  phrasing_ops: 9
  slug: frontapp-knowledge-base-articles-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Knowledge Base Categories API from FrontApp — 4 operation(s) for knowledge base categories.
  name: FrontApp Knowledge Base Categories API
  phrasing_intents:
  - id: get-a-knowledge-base-category
    intent: Get a knowledge base category
    question: How do I fetch a knowledge base category by ID?
  - id: delete-a-knowledge-base-category
    intent: Delete a knowledge base category
    question: What happens to articles when I delete a knowledge base category?
  - id: get-knowledge-base-category-content-in-default-locale
    intent: Get a category's content in the default locale
    question: How do I read a knowledge base category's content in the default language?
  - id: update-knowledge-base-category-in-default-locale
    intent: Update a category's content in the default locale
    question: How do I change a knowledge base category's description in the default locale?
  - id: get-knowledge-base-category-with-content-in-specified-locale
    intent: Get a category's content in a locale
    question: How do I read a knowledge base category's content in a specific language?
  - id: update-knowledge-base-category-in-specified-locale
    intent: Update a category's content in a locale
    question: How do I edit a knowledge base category's description in a specific language?
  - id: list-categories-in-a-knowledge-base
    intent: List categories in a knowledge base
    question: What categories are in my knowledge base?
  phrasing_ops: 7
  slug: frontapp-knowledge-base-categories-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Knowledge Bases API from FrontApp — 8 operation(s) for knowledge bases.
  name: FrontApp Knowledge Bases API
  phrasing_intents:
  - id: list-knowledge-bases
    intent: List knowledge bases
    question: Which knowledge bases exist in our company?
  - id: create-a-knowledge-base
    intent: Create a knowledge base
    question: How do I create a new help center?
  - id: get-a-knowledge-base
    intent: Get a knowledge base
    question: What are the details of one knowledge base?
  - id: create-article-in-a-knowledge-base-in-default-locale
    intent: Create an article in a knowledge base (default locale)
    question: How do I add an article to a help center in the default language?
  - id: create-knowledge-base-category-in-default-locale
    intent: Create a category in a knowledge base (default locale)
    question: How do I create a category inside a help center in the default language?
  - id: get-a-knowledge-base-with-content-in-default-locale
    intent: Get a knowledge base's content (default locale)
    question: What articles and categories are in a help center in the default language?
  - id: update-knowledge-base-in-default-locale
    intent: Update a knowledge base (default locale)
    question: How do I rename a help center in the default language?
  - id: create-article-in-a-knowledge-base-in-specified-locale
    intent: Create an article in a knowledge base (specified locale)
    question: How do I add an article to a help center in a specific language?
  phrasing_ops: 11
  slug: frontapp-knowledge-bases-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Links API from FrontApp — 3 operation(s) for links.
  name: FrontApp Links API
  phrasing_intents:
  - id: list-links
    intent: List company links by type
    question: What application links exist across my whole company?
  - id: create-link
    intent: Create a link object
    question: How do I create a link object for an application?
  - id: get-link
    intent: Get a link object
    question: What URL does a given link object point to?
  - id: update-a-link
    intent: Update a link object
    question: Can I rename an existing link object?
  - id: list-link-conversations
    intent: List conversations attached to a link
    question: Which conversations are attached to a given link?
  phrasing_ops: 5
  slug: frontapp-links-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Message Template Folders API from FrontApp — 5 operation(s) for message template folders.
  name: FrontApp Message Template Folders API
  phrasing_intents:
  - id: list-folders
    intent: List message template folders
    question: Which message template folders exist in my workspace?
  - id: create-folder
    intent: Create a message template folder
    question: How do I create a new folder for my message templates?
  - id: get-folder
    intent: Get a message template folder
    question: What are the details of one message template folder?
  - id: update-folder
    intent: Rename or re-parent a message template folder
    question: Can I rename an existing message template folder?
  - id: delete-folder
    intent: Delete a message template folder
    question: How do I delete a message template folder and everything in it?
  - id: get-child-folders
    intent: List child folders of a template folder
    question: What folders are inside a given message template folder?
  - id: create-child-folder
    intent: Create a child folder inside a template folder
    question: How do I create a folder nested under an existing message template folder?
  - id: list-teammate-folders
    intent: List a teammate's message template folders
    question: Which message template folders belong to a teammate?
  phrasing_ops: 11
  slug: frontapp-message-template-folders-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Message Templates API from FrontApp — 5 operation(s) for message templates.
  name: FrontApp Message Templates API
  phrasing_intents:
  - id: get-child-templates
    intent: List message templates in a folder
    question: Which message templates live inside a particular folder?
  - id: create-child-template
    intent: Create a message template inside a folder
    question: How do I add a new message template to an existing folder?
  - id: list-message-templates
    intent: List all message templates
    question: What message templates exist across my whole workspace?
  - id: create-message-template
    intent: Create a message template in the active workspace
    question: How do I create a new message template in the workspace my token can access?
  - id: get-message-template
    intent: Get a message template
    question: What subject and body does a specific message template have?
  - id: update-message-template
    intent: Update a message template
    question: How do I change the subject or body of an existing message template?
  - id: delete-message-template
    intent: Delete a message template
    question: How do I permanently remove a message template?
  - id: list-teammate-message-templates
    intent: List a teammate's message templates
    question: What message templates does a teammate have?
  phrasing_ops: 11
  slug: frontapp-message-templates-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Messages API from FrontApp — 9 operation(s) for messages.
  name: FrontApp Messages API
  phrasing_intents:
  - id: update-external-message-status
    intent: Report an outbound message's delivery status
    question: How does a custom channel tell Front a sent message failed?
  - id: sync-inbound-message
    intent: Import an inbound message from a channel
    question: How do I bring an email or SMS that came into my channel into Front?
  - id: sync-outbound-message
    intent: Import an outbound message from a channel
    question: How do I record a message sent from my own system into Front?
  - id: receive-custom-messages
    intent: Receive a custom message in Front
    question: How does a custom channel send a message into Front?
  - id: create-message
    intent: Send a new message from a channel
    question: How do I send a new email reply from a channel?
  - id: create-message-reply
    intent: Reply to a conversation
    question: How do I reply to an existing conversation?
  - id: import-inbox-message
    intent: Import a message into an inbox
    question: How do I import a historical email conversation into Front?
  - id: get-message
    intent: Get a message
    question: How do I fetch a message by its ID?
  phrasing_ops: 10
  slug: frontapp-messages-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Rules API from FrontApp — 5 operation(s) for rules.
  name: FrontApp Rules API
  phrasing_intents:
  - id: list-all-company-rules
    intent: List all company rules
    question: What rules are configured for my whole company?
  - id: list-rules
    intent: List company message rules
    question: Which message handling rules apply across my whole company?
  - id: get-rule
    intent: Get a rule
    question: What does a specific rule do?
  - id: list-teammate-rules
    intent: List a teammate's message rules
    question: What rules does a specific teammate have for handling their messages?
  - id: list-team-rules
    intent: List a team's rules
    question: What rules apply to a team?
  phrasing_ops: 5
  slug: frontapp-rules-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Shifts API from FrontApp — 5 operation(s) for shifts.
  name: FrontApp Shifts API
  phrasing_intents:
  - id: list-shifts
    intent: List shifts
    question: Which shifts are set up in my workspace?
  - id: create-shift
    intent: Create a shift in the active workspace
    question: How do I create a shift in the workspace my token has access to?
  - id: get-shift
    intent: Get a shift
    question: What times and teammates are on a particular shift?
  - id: update-shift
    intent: Update a shift
    question: Can I change the times or teammates on an existing shift?
  - id: list-shifts-teammates
    intent: List teammates on a shift
    question: Who is assigned to a given shift?
  - id: add-teammates-to-shift
    intent: Add teammates to a shift
    question: How do I add more teammates to an existing shift?
  - id: remove-teammates-from-shift
    intent: Remove teammates from a shift
    question: Can I take teammates off a shift?
  - id: list-teammate-shifts
    intent: List a teammate's shifts
    question: Which shifts is a particular teammate on?
  phrasing_ops: 10
  slug: frontapp-shifts-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Signatures API from FrontApp — 3 operation(s) for signatures.
  name: FrontApp Signatures API
  phrasing_intents:
  - id: get-signatures
    intent: Get a signature
    question: How do I read one signature's sender info and body?
  - id: update-signature
    intent: Update a signature
    question: Can I change the sender info on an existing signature?
  - id: delete-signature
    intent: Delete a signature
    question: How do I remove a signature I no longer use?
  - id: list-teammate-signatures
    intent: List a teammate's signatures
    question: Which signatures belong to a particular teammate?
  - id: create-teammate-signature
    intent: Create a teammate signature
    question: How do I add a new signature for a teammate?
  - id: list-team-signatures
    intent: List a team's signatures
    question: What signatures are available to the whole team?
  - id: create-team-signature
    intent: Create a team signature
    question: How do I create a shared signature for the whole team?
  phrasing_ops: 7
  slug: frontapp-signatures-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Statuses API from FrontApp — 2 operation(s) for statuses.
  name: FrontApp Statuses API
  phrasing_intents:
  - id: list-company-ticket-statuses
    intent: List ticket statuses
    question: What ticket statuses are available for my company?
  - id: get-ticket-status-by-id
    intent: Get a ticket status
    question: How do I look up one ticket status by its ID?
  phrasing_ops: 2
  slug: frontapp-statuses-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Tags API from FrontApp — 7 operation(s) for tags.
  name: FrontApp Tags API
  phrasing_intents:
  - id: list-company-tags
    intent: List company-wide tags
    question: What company tags are available across the whole account?
  - id: create-company-tag
    intent: Create a company tag
    question: How do I create a company-wide tag for organizing conversations?
  - id: list-tags
    intent: List all tags across teams and teammates
    question: Which tags exist across every team and teammate in the account?
  - id: create-tag
    intent: Create a tag in the oldest team (legacy)
    question: Is there still a legacy endpoint for creating a tag in the oldest team?
  - id: get-tag
    intent: Get a tag
    question: What are the details of one tag?
  - id: update-a-tag
    intent: Update a tag
    question: How do I rename or recolor an existing tag?
  - id: delete-tag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: list-tag-children
    intent: List a tag's child tags
    question: Which tags sit under a given parent tag?
  phrasing_ops: 14
  slug: frontapp-tags-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Teammate groups API from FrontApp — 5 operation(s) for teammate groups.
  name: FrontApp Teammate groups API
  phrasing_intents:
  - id: list-company-teammate-groups
    intent: List teammate groups
    question: Which teammate groups exist in my company?
  - id: create-company-teammate-group
    intent: Create a teammate group
    question: How do I create a new teammate group?
  - id: get-company-teammate-group
    intent: Get a teammate group
    question: What permissions does a teammate group have?
  - id: update-a-company-teammate-group
    intent: Update a teammate group
    question: How do I rename an existing teammate group?
  - id: delete-company-teammate-group
    intent: Delete a teammate group
    question: Can I delete a teammate group?
  - id: list-company-teammate-group-team-inboxes
    intent: List inboxes a teammate group has via its teams
    question: Which inboxes does a teammate group have access to through its teams?
  - id: add-company-teammate-group-team-inboxes
    intent: Link non-public inboxes to a teammate group
    question: How do I give a teammate group access to inboxes that aren't public?
  - id: remove-company-teammate-group-team-inboxes
    intent: Unlink non-public inboxes from a teammate group
    question: How do I stop a teammate group from accessing certain inboxes?
  phrasing_ops: 14
  slug: frontapp-teammate-groups-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Teammates API from FrontApp — 4 operation(s) for teammates.
  name: FrontApp Teammates API
  phrasing_intents:
  - id: list-teammates
    intent: List teammates in the company
    question: Who are the teammates in my company?
  - id: get-teammate
    intent: Get a teammate's profile
    question: What are the details of a specific teammate?
  - id: update-teammate
    intent: Update a teammate's details
    question: How do I change a teammate's name or availability?
  - id: list-assigned-conversations
    intent: List conversations assigned to a teammate
    question: Which conversations are assigned to a teammate?
  - id: list-teammate-inboxes
    intent: List inboxes a teammate has access to
    question: Which inboxes can a teammate access?
  phrasing_ops: 5
  slug: frontapp-teammates-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Teams API from FrontApp — 3 operation(s) for teams.
  name: FrontApp Teams API
  phrasing_intents:
  - id: list-teams
    intent: List teams (workspaces)
    question: Which teams exist in our company?
  - id: get-team
    intent: Get a team (workspace)
    question: How do I look up one team by its ID?
  - id: add-teammates-to-team
    intent: Add teammates to a team
    question: How do I add several teammates to a workspace at once?
  - id: remove-teammates-from-team
    intent: Remove teammates from a team
    question: How do I take people off a team?
  phrasing_ops: 4
  slug: frontapp-teams-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Time Off API from FrontApp — 3 operation(s) for time off.
  name: FrontApp Time Off API
  phrasing_intents:
  - id: list-teammate-time-offs
    intent: List one teammate's time off
    question: What time off has a teammate taken?
  - id: create-time-off
    intent: Book time off for a teammate
    question: How do I record a teammate's vacation?
  - id: list-team-time-offs
    intent: List time off across a team
    question: What leave is scheduled across my whole team?
  - id: get-time-off
    intent: Get one time off entry
    question: What are the dates of a specific time off entry?
  - id: update-time-off
    intent: Update a time off entry
    question: Can I change the dates of an existing time off?
  - id: delete-time-off
    intent: Delete a time off entry
    question: How do I remove a teammate's leave record?
  phrasing_ops: 6
  slug: frontapp-time-off-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Token Identity API from FrontApp — 1 operation(s) for token identity.
  name: FrontApp Token Identity API
  phrasing_intents:
  - id: api-token-details
    intent: Get the API token I'm using
    question: Which API token is my current session authenticated with?
  phrasing_ops: 1
  slug: frontapp-token-identity-api
- baseURL: https://api2.frontapp.com
  baseurl_source: declared
  description: The Views API from FrontApp — 4 operation(s) for views.
  name: FrontApp Views API
  phrasing_intents:
  - id: list-team-views
    intent: List a team's views
    question: What views and filters does my team have set up?
  - id: create-team-view
    intent: Create a team view
    question: How do I create a view for a team?
  - id: list-views
    intent: List my accessible views
    question: Which views can my token see?
  - id: get-view
    intent: Get a view
    question: How do I fetch one view's settings?
  - id: update-view
    intent: Update a view
    question: Can I change an existing view's filters?
  - id: add-view-teammates
    intent: Add a view to teammates' sidebars
    question: How do I make a view appear in teammates' sidebars?
  phrasing_ops: 6
  slug: frontapp-views-api
artifact_total: 115
asyncapis:
- description: ''
  name: Frontapp Webhooks
  slug: frontapp-webhooks
common:
- group: other
  href: https://artifacts.apis.io/frontapp/capabilities/frontapp-capability-edges.yml
  title: FrontApp Business Capability Map
  type: CapabilityMap
  url: capabilities/frontapp-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/frontapp/plans/frontapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontapp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/frontapp/agentic-access/frontapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontapp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/frontapp/rules/frontapp-rules.yml
  title: ''
  type: Spectral
  url: rules/frontapp-rules.yml
- group: design
  href: https://artifacts.apis.io/frontapp/json-ld/frontapp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frontapp-context.jsonld
- group: design
  href: https://artifacts.apis.io/frontapp/vocabulary/frontapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frontapp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frontapp/data-model/frontapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frontapp-data-model.yml
- group: design
  href: https://artifacts.apis.io/frontapp/errors/frontapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frontapp-problem-types.yml
- group: other
  href: https://artifacts.apis.io/frontapp/hosts/frontapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontapp-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontapp/vendors/frontapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontapp-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://frontapp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.frontapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.frontapp.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://dev.frontapp.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.frontapp.com/docs/core-api-getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.front.com
- group: operate
  title: ''
  type: Support
  url: https://community.front.com
- group: company
  title: ''
  type: Blog
  url: https://front.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/frontapp
- group: commercial
  title: ''
  type: Pricing
  url: https://front.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.frontapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://front.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://front.com/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/frontapp
- group: operate
  title: ''
  type: StatusPage
  url: https://status.frontapp.com
- group: agent
  href: https://artifacts.apis.io/frontapp/llms/frontapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontapp-llms.txt
- group: agent
  href: https://artifacts.apis.io/frontapp/well-known/frontapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frontapp-well-known.yml
- group: auth
  href: https://artifacts.apis.io/frontapp/well-known/frontapp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frontapp-security.txt
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.frontapp.com/mcp
- group: auth
  href: https://artifacts.apis.io/frontapp/authentication/frontapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frontapp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/frontapp/scopes/frontapp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/frontapp-scopes.yml
- group: design
  href: https://artifacts.apis.io/frontapp/conventions/frontapp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frontapp-conventions.yml
- group: design
  href: https://artifacts.apis.io/frontapp/lifecycle/frontapp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/frontapp-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/frontapp/changelog/frontapp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/frontapp-changelog.yml
- group: operate
  href: https://artifacts.apis.io/frontapp/rate-limits/frontapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frontapp-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/frontapp/asyncapi/frontapp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/frontapp-webhooks.yml
- group: build
  href: https://artifacts.apis.io/frontapp/packages/frontapp-packages.yml
  title: ''
  type: Packages
  url: packages/frontapp-packages.yml
- group: build
  href: https://artifacts.apis.io/frontapp/packages/frontapp-packages.yml
  title: ''
  type: SDKs
  url: packages/frontapp-packages.yml
- group: design
  href: https://artifacts.apis.io/frontapp/components/frontapp-components.yml
  title: ''
  type: Components
  url: components/frontapp-components.yml
- group: design
  href: https://artifacts.apis.io/frontapp/conformance/frontapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontapp-conformance.yml
- group: auth
  href: https://artifacts.apis.io/frontapp/security/frontapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontapp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/frontapp/security/frontapp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/frontapp-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://front.com/security
- group: auth
  href: https://artifacts.apis.io/frontapp/security/frontapp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frontapp-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.front.com/
- group: commercial
  href: https://artifacts.apis.io/frontapp/terms/frontapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frontapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frontapp/privacy/frontapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/frontapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/frontapp/compliance/frontapp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/frontapp-compliance.yml
- group: other
  href: https://artifacts.apis.io/frontapp/eligibility/frontapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/frontapp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/frontapp/ai-preferences/frontapp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/frontapp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/frontapp/data-license/frontapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frontapp-data-license.yml
created: '2026-07-17'
description: Front is a customer service and communication platform that combines the efficiency of a help desk with the familiarity of email, giving teams a shared inbox across email, SMS, chat, and social channels. The Front Core API is a REST API (base https://api2.frontapp.com) exposing 340+ endpoints across conversations, messages, drafts, comments, contacts, accounts, inboxes, channels, tags, teammates, teams, knowledge bases, shifts, analytics, links, message templates, and signatures. It supports API-token and OAuth 2.0 authentication with 50+ granular scopes, cursor pagination, per-company rate limiting with standard headers, webhooks and application triggers for events, and an official hosted MCP server for AI agents. Front is a portfolio company of Battery Ventures.
finops:
- has_sources: true
  method: derived
  name: FrontApp Finops
  primary_unit: seat
  service_category: ''
  slug: frontapp-finops
  template: false
image: https://avatars.githubusercontent.com/frontapp
json_schemas:
- name: AccountPatch
  property_count: 4
  slug: frontapp-account-patch
- name: Account
  property_count: 5
  slug: frontapp-account
- name: AddContactsToList
  property_count: 1
  slug: frontapp-add-contacts-to-list
- name: AnalyticsExportRequest
  property_count: 5
  slug: frontapp-analytics-export-request
- name: AnalyticsExportResponse
  property_count: 9
  slug: frontapp-analytics-export-response
- name: AnalyticsReportRequest
  property_count: 5
  slug: frontapp-analytics-report-request
- name: AnalyticsReportResponse
  property_count: 5
  slug: frontapp-analytics-report-response
- name: AppEvent
  property_count: 2
  slug: frontapp-app-event
- name: ApplicationMessageTemplateEditBlob
  property_count: 6
  slug: frontapp-application-message-template-edit-blob
- name: ApplicationMessageTemplate
  property_count: 7
  slug: frontapp-application-message-template
- name: ContactHandle
  property_count: 2
  slug: frontapp-contact-handle
- name: ContactIds
  property_count: 1
  slug: frontapp-contact-ids
- name: Contact
  property_count: 7
  slug: frontapp-contact
- name: CreateCall
  property_count: 1
  slug: frontapp-create-call
- name: CreateChannel
  property_count: 6
  slug: frontapp-create-channel
- name: CreateComment
  property_count: 4
  slug: frontapp-create-comment
- name: CreateContactList
  property_count: 1
  slug: frontapp-create-contact-list
- name: CreateContactNote
  property_count: 2
  slug: frontapp-create-contact-note
- name: CreateContact
  property_count: 8
  slug: frontapp-create-contact
- name: CreateDraft
  property_count: 11
  slug: frontapp-create-draft
- name: CreateInbox
  property_count: 4
  slug: frontapp-create-inbox
- name: CreateLink
  property_count: 3
  slug: frontapp-create-link
- name: CreateMessageTemplateAsChild
  property_count: 4
  slug: frontapp-create-message-template-as-child
- name: CreateMessageTemplateFolderAsChild
  property_count: 1
  slug: frontapp-create-message-template-folder-as-child
- name: CreateMessageTemplateFolder
  property_count: 2
  slug: frontapp-create-message-template-folder
- name: CreatePrivateInbox
  property_count: 2
  slug: frontapp-create-private-inbox
- name: CreatePrivateMessageTemplate
  property_count: 4
  slug: frontapp-create-private-message-template
- name: CreatePrivateSignature
  property_count: 5
  slug: frontapp-create-private-signature
- name: CreateSharedMessageTemplate
  property_count: 6
  slug: frontapp-create-shared-message-template
- name: CreateSharedSignature
  property_count: 6
  slug: frontapp-create-shared-signature
- name: CreateShift
  property_count: 5
  slug: frontapp-create-shift
- name: CreateTag
  property_count: 4
  slug: frontapp-create-tag
- name: CreateTeamInbox
  property_count: 4
  slug: frontapp-create-team-inbox
- name: CreateTeammateGroup
  property_count: 3
  slug: frontapp-create-teammate-group
- name: CreateTimeOff
  property_count: 4
  slug: frontapp-create-time-off
- name: CreateView
  property_count: 8
  slug: frontapp-create-view
- name: DeleteContactHandle
  property_count: 3
  slug: frontapp-delete-contact-handle
- name: ImportMessage
  property_count: 15
  slug: frontapp-import-message
- name: InboundMessage
  property_count: 6
  slug: frontapp-inbound-message
- name: InboxIds
  property_count: 1
  slug: frontapp-inbox-ids
- name: KnowledgeBaseArticleCreate
  property_count: 5
  slug: frontapp-knowledge-base-article-create
- name: KnowledgeBaseArticlePatch
  property_count: 4
  slug: frontapp-knowledge-base-article-patch
- name: KnowledgeBaseCategoryCreate
  property_count: 3
  slug: frontapp-knowledge-base-category-create
- name: KnowledgeBaseCategoryPatch
  property_count: 2
  slug: frontapp-knowledge-base-category-patch
- name: KnowledgeBaseCreate
  property_count: 2
  slug: frontapp-knowledge-base-create
- name: KnowledgeBasePatch
  property_count: 1
  slug: frontapp-knowledge-base-patch
- name: MergeContacts
  property_count: 2
  slug: frontapp-merge-contacts
- name: OutboundMessage
  property_count: 8
  slug: frontapp-outbound-message
- name: OutboundReplyMessage
  property_count: 14
  slug: frontapp-outbound-reply-message
- name: RemoveContactsFromList
  property_count: 1
  slug: frontapp-remove-contacts-from-list
- name: TeamIds
  property_count: 1
  slug: frontapp-team-ids
- name: TeammateIds
  property_count: 1
  slug: frontapp-teammate-ids
- name: UpdateCall
  property_count: 3
  slug: frontapp-update-call
- name: UpdateComment
  property_count: 2
  slug: frontapp-update-comment
- name: UpdateConversation
  property_count: 8
  slug: frontapp-update-conversation
- name: UpdateLink
  property_count: 1
  slug: frontapp-update-link
- name: UpdateMessageTemplateFolder
  property_count: 2
  slug: frontapp-update-message-template-folder
- name: UpdateShift
  property_count: 5
  slug: frontapp-update-shift
- name: UpdateSignature
  property_count: 6
  slug: frontapp-update-signature
- name: UpdateTag
  property_count: 5
  slug: frontapp-update-tag
- name: UpdateTeammateGroup
  property_count: 3
  slug: frontapp-update-teammate-group
- name: UpdateTeammate
  property_count: 5
  slug: frontapp-update-teammate
- name: UpdateTimeOff
  property_count: 4
  slug: frontapp-update-time-off
- name: UpdateView
  property_count: 8
  slug: frontapp-update-view
jsonld:
- class_count: 120
  name: Frontapp Context
  property_count: 166
  slug: frontapp-context
layout: provider
mcp_servers:
- description: Front's official hosted MCP server (open beta) exposes conversations, messages, comments, tags, contacts, accounts, and organization tools to MCP clients over Streamable HTTP with OAuth 2.1 + PKCE; ag
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: FrontApp
nav: Providers
network: true
overview: 'FrontApp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Accounts API, Analytics API, Application Message Templates API, and 34 more. Tagged areas include Company, Communications, Customer Service, Shared Inbox, and Email.


  The FrontApp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FrontApp''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 44 more developer resources.'
plans:
- name: FrontApp Plans Pricing
  plan_count: 7
  slug: frontapp-plans-pricing
- name: FrontApp Price Estimates
  plan_count: 0
  slug: frontapp-price-estimates
random_paper: 34
rate_limits:
- limit_count: 0
  name: FrontApp Rate Limits
  slug: frontapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: FrontApp API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: frontapp-rules
scopes:
- name: FrontApp Scopes
  scope_count: 57
  slug: frontapp-scopes
  summary_line: 57 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 66.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.51
  coverage:
    artifact_dirs: 44
    catalog_earned: 77.0
    catalog_earned_first_party: 12.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 33.3
    contract_quality: 78.0
    developer_ergonomics: 52.3
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 72.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 36
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/frontapp/frontapp-2026-07-25T215228.png
security:
- kind: authentication
  name: FrontApp Authentication
  slug: frontapp-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: FrontApp Domain Security
  slug: frontapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FrontApp Vulnerability Disclosure
  slug: frontapp-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: FrontApp Trust Center
  slug: frontapp-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: frontapp
tags:
- Company
- Communications
- Customer Service
- Shared Inbox
- Email
- Messaging
- Collaboration
- Help Desk
website: https://frontapp.com
---
