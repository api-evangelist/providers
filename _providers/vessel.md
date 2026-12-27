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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 0
  name: Vessel Agentic Access
  operation_count: 367
  slug: vessel-agentic-access
  summary_line: 367 operations · 143 acting
api_count: 20
apis:
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The accounts API from Vessel — 7 operation(s) for accounts.
  name: Vessel Accounts API
  phrasing_intents:
  - id: update-account
    intent: Update an account via CRM unification
    question: How do I update an account through the CRM unification endpoint?
  - id: get-all-crm-accounts
    intent: List CRM accounts
    question: How do I list all the accounts in a connected CRM?
  - id: search-crm-accounts
    intent: Search CRM accounts
    question: How do I find accounts matching certain filters?
  - id: get-one-crm-account
    intent: Get one CRM account
    question: How do I fetch a single account by id?
  - id: post-crm-account
    intent: Create a CRM account
    question: How do I create a new account in the CRM?
  - id: put-crm-account
    intent: Update a CRM account
    question: How do I update an existing account in the CRM?
  - id: get-details-crm-account
    intent: Get field metadata for CRM accounts
    question: What field types and values are defined in the CRM?
  - id: get-batch-crm-account
    intent: Get several accounts by id
    question: How do I fetch multiple accounts at once by id?
  phrasing_ops: 9
  slug: vessel-accounts-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The Actions API from Vessel — 115 operation(s) for actions.
  name: Vessel Actions API
  slug: vessel-actions-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The attendees API from Vessel — 5 operation(s) for attendees.
  name: Vessel Attendees API
  phrasing_intents:
  - id: get-all-crm-event-attendees
    intent: List all event attendees across events
    question: How do I pull every attendee from every event in the CRM?
  - id: search-crm-event-attendees
    intent: Search event attendees by filter
    question: How do I find event attendees matching certain filters?
  - id: get-one-crm-event-attendee
    intent: Get one event attendee
    question: How do I look up a single event attendee by ID?
  - id: post-crm-event-attendee
    intent: Add an attendee to an event
    question: How do I add a new attendee to an event?
  - id: put-crm-event-attendee
    intent: Update an event attendee's status
    question: How do I mark an attendee as attended or cancelled?
  - id: get-details-crm-event-attendee
    intent: Get field details for event attendees
    question: What field types and possible values exist for event attendees?
  - id: get-batch-crm-event-attendee
    intent: Get several event attendees by ID
    question: How do I fetch multiple event attendees at once by their IDs?
  phrasing_ops: 7
  slug: vessel-attendees-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The Auth API from Vessel — 6 operation(s) for auth.
  name: Vessel Auth API
  phrasing_intents:
  - id: get-one-access-token
    intent: Exchange a session token for an access token
    question: How do I get an access token to call the Vessel API for a connected integration?
  - id: get-one-session-token
    intent: Start an authentication session
    question: How do I begin the authentication flow for a user's integration?
  - id: get-all-oauth-apps
    intent: List OAuth apps
    question: Which OAuth apps have I registered?
  - id: get-one-oauth-app
    intent: Find an OAuth app
    question: How do I look up one OAuth app by id?
  - id: post-oauth-app
    intent: Create an OAuth app
    question: How do I register a new OAuth app for an integration?
  - id: delete-oauth-app
    intent: Delete an OAuth app
    question: How do I revoke an OAuth app I no longer use?
  phrasing_ops: 6
  slug: vessel-auth-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The Connection API from Vessel — 1 operation(s) for connection.
  name: Vessel Connection API
  phrasing_intents:
  - id: get-all-engagement-integrations
    intent: List supported engagement platform integrations
    question: Which engagement platforms can I connect to?
  phrasing_ops: 1
  slug: vessel-connection-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The connections API from Vessel — 5 operation(s) for connections.
  name: Vessel Connections API
  phrasing_intents:
  - id: get-one-connection
    intent: Get a CRM connection
    question: How do I look up one connection by its ID?
  - id: delete-connection
    intent: Disconnect a CRM connection
    question: How do I disconnect a user's CRM account?
  - id: get-all-crm-connections
    intent: List all CRM connections
    question: Which CRM connections exist across the platform?
  - id: get-all-connections
    intent: List connections for an API token
    question: Which connections belong to my API token?
  - id: postApiConnectionsFind
    intent: Find a connection by ID
    question: How do I find a connection when I only have its ID?
  - id: delete-one-connection
    intent: Permanently delete a connection by its ID
    question: How do I permanently erase a connection record using its ID?
  phrasing_ops: 6
  slug: vessel-connections-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The contacts API from Vessel — 5 operation(s) for contacts.
  name: Vessel Contacts API
  phrasing_intents:
  - id: get-all-crm-contacts
    intent: List all CRM contacts
    question: How do I pull every contact from a customer's CRM account?
  - id: search-crm-contacts
    intent: Search CRM contacts
    question: How do I find CRM contacts matching certain filters?
  - id: get-one-crm-contact
    intent: Retrieve a single CRM contact by its id
    question: How do I look up one specific contact in a customer's CRM when I have its id?
  - id: post-crm-contact
    intent: Create a CRM contact
    question: How do I add a new person to a customer's CRM?
  - id: put-crm-contact
    intent: Update a CRM contact
    question: How do I change an existing contact's details?
  - id: get-details-crm-contact
    intent: Get CRM contact field details
    question: What field types and possible values exist for CRM contacts?
  - id: get-batch-crm-contact
    intent: Fetch several CRM contacts by id
    question: How do I fetch a batch of contacts from the CRM by their ids?
  phrasing_ops: 7
  slug: vessel-contacts-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The Crm API from Vessel — 9 operation(s) for crm.
  name: Vessel CRM API
  phrasing_intents:
  - id: get-all-crm-users-associations
    intent: Get associations for CRM users
    question: Which contacts and accounts are associated with a list of Vessel users?
  - id: patch-contact-custom-field
    intent: Update a contact custom field
    question: How do I set a custom field on a contact in a connected CRM?
  - id: patch-account-custom-field
    intent: Update an account custom field
    question: Can I change a custom field on an account record?
  - id: patch-lead-custom-field
    intent: Update a lead custom field
    question: How do I set a custom field on a lead?
  - id: get-all-crm-calls
    intent: List all calls in the CRM
    question: What calls have been logged in the connected CRM?
  - id: search-crm-calls
    intent: Search calls in the CRM
    question: How do I find calls that match certain filters?
  - id: get-one-crm-call
    intent: Get one call by id
    question: Can I fetch a single call record by its id?
  - id: post-crm-call
    intent: Create a call
    question: How do I log a new call in the CRM?
  phrasing_ops: 11
  slug: vessel-crm-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The deals API from Vessel — 5 operation(s) for deals.
  name: Vessel Deals API
  phrasing_intents:
  - id: get-all-crm-deals
    intent: List customer deals
    question: What deals has my customer closed or is still working on?
  - id: search-crm-deals
    intent: Search deals with filters
    question: How do I find deals that match certain criteria?
  - id: get-one-crm-deal
    intent: Get one deal
    question: How do I look up a single deal by ID?
  - id: post-crm-deal
    intent: Create a deal
    question: How do I create a new deal in my CRM?
  - id: put-crm-deal
    intent: Update a deal
    question: How do I update an existing deal?
  - id: get-details-crm-deal
    intent: Get deal field details
    question: What field types and possible values do deals have?
  - id: get-batch-crm-deal
    intent: Retrieve several deals by ID
    question: How do I fetch multiple deals at once by their IDs?
  phrasing_ops: 7
  slug: vessel-deals-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The emails API from Vessel — 5 operation(s) for emails.
  name: Vessel Emails API
  phrasing_intents:
  - id: get-all-crm-emails
    intent: List all emails in the CRM
    question: How do I pull every email from the CRM?
  - id: search-crm-emails
    intent: Search emails with filters
    question: How do I find emails that match certain filters?
  - id: get-one-crm-email
    intent: Get one CRM email
    question: How do I retrieve a single Task email from a connected CRM account?
  - id: post-crm-email
    intent: Create an email
    question: How do I create a new email in the CRM?
  - id: put-crm-email
    intent: Update an email
    question: How do I update an existing email?
  - id: get-details-crm-email
    intent: Get email field details
    question: What field types and values exist for emails?
  - id: get-batch-crm-email
    intent: Get several emails by id
    question: How do I fetch multiple emails at once by id?
  phrasing_ops: 7
  slug: vessel-emails-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engAccounts API from Vessel — 2 operation(s) for engaccounts.
  name: Vessel Eng Accounts API
  phrasing_intents:
  - id: get-all-engagement-accounts
    intent: List engagement accounts
    question: Which engagement accounts exist for a connection?
  - id: get-one-engagement-account
    intent: Get one engagement account
    question: Can I fetch a single engagement account by id?
  - id: post-engagement-account
    intent: Create an engagement account
    question: How do I create a new engagement account?
  - id: put-engagement-account
    intent: Update an engagement account
    question: Can I update an existing engagement account?
  phrasing_ops: 4
  slug: vessel-engaccounts-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engAccountss API from Vessel — 1 operation(s) for engaccountss.
  name: Vessel Eng Accountss API
  phrasing_intents:
  - id: search-engagement-account
    intent: Search engagement accounts
    question: How do I find engagement accounts matching certain filters?
  phrasing_ops: 1
  slug: vessel-engaccountss-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engActions API from Vessel — 3 operation(s) for engactions.
  name: Vessel Eng Actions API
  phrasing_intents:
  - id: get-all-engagement-actions
    intent: List a connection's engagement actions
    question: What actions has a connected account taken in a sequence?
  - id: get-one-engagement-action
    intent: Get one engagement action
    question: Can I fetch a single engagement action by id?
  - id: post-complete-engagement-action
    intent: Complete an engagement action
    question: How do I mark a call or other action as completed in a sequence?
  phrasing_ops: 3
  slug: vessel-engactions-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engCalls API from Vessel — 2 operation(s) for engcalls.
  name: Vessel Eng Calls API
  phrasing_intents:
  - id: get-all-engagement-calls
    intent: List engagement calls
    question: How do I pull all the calls a customer has had?
  - id: get-one-engagement-call
    intent: Get one engagement call
    question: Can I fetch a single call by its ID?
  phrasing_ops: 2
  slug: vessel-engcalls-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engContacts API from Vessel — 3 operation(s) for engcontacts.
  name: Vessel Eng Contacts API
  phrasing_intents:
  - id: get-all-engagement-contacts
    intent: List all engagement contacts
    question: How do I get every contact from a customer's engagement account?
  - id: get-one-engagement-contact
    intent: Get one engagement contact
    question: How do I fetch a single contact by id?
  - id: post-engagement-contact
    intent: Create an engagement contact
    question: How do I add a new contact to a customer's engagement account?
  - id: put-engagement-contact
    intent: Update an engagement contact
    question: How do I update an existing contact?
  - id: search-engagement-contact
    intent: Search engagement contacts
    question: How do I find engagement contacts matching a filter?
  phrasing_ops: 5
  slug: vessel-engcontacts-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engCustomFields API from Vessel — 2 operation(s) for engcustomfields.
  name: Vessel Eng Custom Fields API
  phrasing_intents:
  - id: get-all-engagement-customFields
    intent: List engagement contact custom fields
    question: What custom fields are defined for engagement contacts?
  - id: post-engagement-customFields
    intent: Create an engagement contact custom field
    question: How do I add a custom field to engagement contacts?
  phrasing_ops: 2
  slug: vessel-engcustomfields-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engDispositions API from Vessel — 1 operation(s) for engdispositions.
  name: Vessel Eng Dispositions API
  phrasing_intents:
  - id: get-all-engagement-callDispositions
    intent: List call dispositions
    question: What call dispositions have been recorded for a customer?
  phrasing_ops: 1
  slug: vessel-engdispositions-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engEmails API from Vessel — 3 operation(s) for engemails.
  name: Vessel Eng Emails API
  phrasing_intents:
  - id: get-all-engagement-emails
    intent: List a customer's engagement emails
    question: How do I pull every engagement email a customer has sent?
  - id: get-one-engagement-email
    intent: Get one engagement email
    question: Can I fetch a single engagement email by its id?
  - id: search-engagement-email
    intent: Search engagement emails
    question: How do I find engagement emails that match certain filters?
  phrasing_ops: 3
  slug: vessel-engemails-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engMailboxes API from Vessel — 1 operation(s) for engmailboxes.
  name: Vessel Eng Mailboxes API
  phrasing_intents:
  - id: get-all-engagement-mailboxes
    intent: List engagement mailboxes
    question: Which engagement mailboxes are available for a connection?
  phrasing_ops: 1
  slug: vessel-engmailboxes-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engPassthrough API from Vessel — 1 operation(s) for engpassthrough.
  name: Vessel Eng Passthrough API
  phrasing_intents:
  - id: post-engagement-passthrough
    intent: Send an authenticated passthrough request
    question: How do I call a Sales Engagement Platform endpoint that Vessel doesn't support yet?
  phrasing_ops: 1
  slug: vessel-engpassthrough-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engSequences API from Vessel — 4 operation(s) for engsequences.
  name: Vessel Eng Sequences API
  phrasing_intents:
  - id: get-all-engagement-sequences
    intent: List engagement sequences
    question: What engagement sequences exist for a customer?
  - id: post-start-engagement-sequence
    intent: Move a prospect to the next sequence step
    question: How do I advance a prospect to the next step of a sequence?
  - id: post-engagement-sequences
    intent: Create an empty engagement sequence
    question: How do I create a new empty sequence?
  - id: post-engagement-sequences-steps
    intent: Add steps to an engagement sequence
    question: How do I add steps to an existing sequence?
  phrasing_ops: 4
  slug: vessel-engsequences-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engTasks API from Vessel — 3 operation(s) for engtasks.
  name: Vessel Eng Tasks API
  phrasing_intents:
  - id: get-all-engagement-tasks
    intent: List engagement tasks
    question: What tasks have been created for a customer's engagement?
  - id: get-one-engagement-task
    intent: Get one engagement task
    question: How do I look up a single engagement task by id?
  - id: post-engagement-task
    intent: Create an engagement task
    question: How do I create a new task for a customer's engagement?
  - id: put-engagement-task
    intent: Update an engagement task
    question: How do I update an existing engagement task?
  - id: post-complete-engagement-task
    intent: Complete an engagement task
    question: How do I mark an engagement task as completed?
  phrasing_ops: 5
  slug: vessel-engtasks-api
- baseURL: https://api.vessel.land
  baseurl_source: contract
  description: The engUsers API from Vessel — 2 operation(s) for engusers.
  name: Vessel Eng Users API
  phrasing_intents:
  - id: get-all-engagement-users
    intent: List engagement users
    question: Which engagement users have connected to my app?
  - id: get-one-engagement-user
    intent: Get one engagement user
    question: How do I look up a single engagement user by id?
  phrasing_ops: 2
  slug: vessel-engusers-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The events API from Vessel — 5 operation(s) for events.
  name: Vessel Events API
  phrasing_intents:
  - id: get-all-crm-events
    intent: List all CRM events
    question: What events have been recorded in my CRM?
  - id: search-crm-events
    intent: Search CRM events
    question: Can I find CRM events that match certain filters?
  - id: get-one-crm-event
    intent: Get one CRM event
    question: Can I fetch a single event by its ID?
  - id: post-crm-event
    intent: Create a CRM event
    question: How do I add a new event to my CRM?
  - id: put-crm-event
    intent: Update a CRM event
    question: Can I change an existing CRM event?
  - id: get-details-crm-event
    intent: Get CRM event field details
    question: What field types and values are available for CRM events?
  - id: get-batch-crm-event
    intent: Get several CRM events by ID
    question: Can I fetch multiple events at once by their IDs?
  phrasing_ops: 7
  slug: vessel-events-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The integrations API from Vessel — 2 operation(s) for integrations.
  name: Vessel Integrations API
  phrasing_intents:
  - id: get-all-crm-integrations
    intent: List CRM integrations
    question: Which customer relationship management integrations does Vessel support?
  - id: get-all-integrations
    intent: List all integrations
    question: What integrations are available for my account?
  phrasing_ops: 2
  slug: vessel-integrations-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The leadCustomFields API from Vessel — 1 operation(s) for leadcustomfields.
  name: Vessel Lead Custom Fields API
  phrasing_intents:
  - id: post-lead-custom-field
    intent: Create a lead custom field
    question: How do I add a custom field to leads in a connected CRM?
  phrasing_ops: 1
  slug: vessel-leadcustomfields-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The leads API from Vessel — 5 operation(s) for leads.
  name: Vessel Leads API
  phrasing_intents:
  - id: get-all-crm-leads
    intent: List all CRM leads
    question: How do I pull every lead from a customer's CRM account?
  - id: search-crm-leads
    intent: Search CRM leads
    question: Can I find leads matching a job title or company?
  - id: get-one-crm-lead
    intent: Get one CRM lead
    question: How do I fetch a single lead by its ID?
  - id: post-crm-lead
    intent: Create a CRM lead
    question: How do I add a new lead to a customer's CRM?
  - id: put-crm-lead
    intent: Update a CRM lead
    question: How do I update an existing lead in a CRM?
  - id: get-details-crm-lead
    intent: Get CRM lead field details
    question: What field types and possible values exist for leads?
  - id: get-batch-crm-lead
    intent: Get several CRM leads by ID
    question: How do I fetch a batch of leads from a CRM by their IDs?
  phrasing_ops: 7
  slug: vessel-leads-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The links API from Vessel — 1 operation(s) for links.
  name: Vessel Links API
  phrasing_intents:
  - id: post-link-exchange
    intent: Exchange a public link token for an access token
    question: How do I turn a public token into an access token for an account?
  phrasing_ops: 1
  slug: vessel-links-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The lists API from Vessel — 2 operation(s) for lists.
  name: Vessel Lists API
  phrasing_intents:
  - id: get-all-crm-lists
    intent: List all CRM lists
    question: Which lists exist in my CRM?
  - id: get-one-crm-list
    intent: Get one CRM list
    question: How do I fetch a single list by id?
  phrasing_ops: 2
  slug: vessel-lists-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The notes API from Vessel — 5 operation(s) for notes.
  name: Vessel Notes API
  phrasing_intents:
  - id: get-all-crm-notes
    intent: List all CRM notes
    question: How do I pull every note from a customer's CRM account?
  - id: search-crm-notes
    intent: Search CRM notes
    question: How do I find CRM notes that match certain filters?
  - id: get-one-crm-note
    intent: Get one CRM note
    question: How do I fetch a single note by its ID?
  - id: post-crm-note
    intent: Create a CRM note
    question: How do I add a note to a customer's CRM?
  - id: put-crm-note
    intent: Update a CRM note
    question: How do I edit an existing note?
  - id: get-details-crm-note
    intent: Get CRM note field details
    question: What field types and values are available for CRM notes?
  - id: get-batch-crm-note
    intent: Retrieve several CRM notes by ID
    question: How do I fetch a batch of notes from a CRM by their IDs?
  phrasing_ops: 7
  slug: vessel-notes-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The passthrough API from Vessel — 2 operation(s) for passthrough.
  name: Vessel Passthrough API
  phrasing_intents:
  - id: post-crm-passthrough
    intent: Send a passthrough request to the CRM
    question: How do I call a Salesforce endpoint that Vessel doesn't support yet?
  - id: passthrough
    intent: Send a passthrough request to the platform
    question: Can I send a raw request to the platform integration provider?
  phrasing_ops: 2
  slug: vessel-passthrough-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The tasks API from Vessel — 5 operation(s) for tasks.
  name: Vessel Tasks API
  phrasing_intents:
  - id: get-all-crm-tasks
    intent: List all CRM tasks
    question: What tasks exist in a customer's CRM?
  - id: search-crm-tasks
    intent: Search CRM tasks
    question: How do I find tasks matching certain filters?
  - id: get-one-crm-task
    intent: Get one CRM task
    question: How do I fetch a single task by its ID?
  - id: post-crm-task
    intent: Create a CRM task
    question: How do I add a new task to a CRM?
  - id: put-crm-task
    intent: Update a CRM task
    question: How do I edit an existing task?
  - id: get-details-crm-task
    intent: Get task field details
    question: What field types and values are available for tasks?
  - id: get-batch-crm-task
    intent: Get several CRM tasks by ID
    question: How do I fetch multiple tasks at once by their IDs?
  phrasing_ops: 7
  slug: vessel-tasks-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The tokens API from Vessel — 1 operation(s) for tokens.
  name: Vessel Tokens API
  phrasing_intents:
  - id: post-link-token
    intent: Create a Link token for authentication
    question: How do I get a link token for the Vessel Link authentication flow?
  phrasing_ops: 1
  slug: vessel-tokens-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The Unifications API from Vessel — 107 operation(s) for unifications.
  name: Vessel Unifications API
  slug: vessel-unifications-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The users API from Vessel — 5 operation(s) for users.
  name: Vessel Users API
  phrasing_intents:
  - id: get-all-crm-users
    intent: List all CRM users
    question: How do I pull every user from a connected CRM?
  - id: search-crm-users
    intent: Search CRM users with filters
    question: How do I find CRM users matching certain filters?
  - id: get-one-crm-user
    intent: Get one CRM user
    question: How do I fetch a single user from the CRM by id?
  - id: get-details-crm-user
    intent: Get field details for CRM users
    question: What field types and possible values exist for CRM users?
  - id: get-batch-crm-user
    intent: Get several CRM users by id
    question: How do I fetch multiple users at once by their ids?
  phrasing_ops: 5
  slug: vessel-users-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The webhooks API from Vessel — 5 operation(s) for webhooks.
  name: Vessel Webhooks API
  phrasing_intents:
  - id: get-one-webhook
    intent: Get one webhook for a connection
    question: How do I look up a single webhook on a connection?
  - id: post-webhook
    intent: Create a webhook for a connection
    question: How do I add a webhook to a connection?
  - id: delete-webhook
    intent: Remove a webhook from a connection
    question: How do I delete a webhook from a connection?
  - id: list-webhooks
    intent: List webhooks across connections
    question: Which webhooks exist across all my connections?
  - id: find-webhook
    intent: Find a webhook by id
    question: How do I find a webhook by its id?
  - id: create-webhook
    intent: Create a webhook at a URL
    question: How do I create a webhook that posts to a URL?
  - id: postWebhooksDelete
    intent: Delete a webhook by id
    question: How do I delete a webhook by its id?
  phrasing_ops: 7
  slug: vessel-webhooks-api
- baseURL: https://api.vessel.dev
  baseurl_source: declared
  description: The Contact Custom Fields API from Vessel — 1 operation(s) for contact custom fields.
  name: Vessel Contact Custom Fields API
  phrasing_intents:
  - id: post-contact-custom-field
    intent: Create a contact custom field
    question: How do I add a custom field to contacts in a connected CRM?
  phrasing_ops: 1
  slug: vessel-contact-custom-fields-api
artifact_total: 59
asyncapis:
- description: ''
  name: Vessel Webhooks
  slug: vessel-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vessel/capabilities/vessel-capability-edges.yml
  title: Vessel Business Capability Map
  type: CapabilityMap
  url: capabilities/vessel-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/vesselapi/all-api-docs/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/vesselapi/integrations/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/vessel/agentic-access/vessel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vessel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vessel/security/vessel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vessel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vessel/authentication/vessel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vessel-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vesselapi
- group: company
  title: Vessel - Embedded Integrations Platform
  type: Website
  url: https://www.vessel.dev/
- group: build
  title: Vessel Integrations
  type: Integrations
  url: https://www.vessel.dev/integrations
- group: build
  title: Vessel GitHub Organization
  type: GitHubOrganization
  url: https://github.com/vesselapi
- group: build
  title: Vessel Integrations Library
  type: GitHubRepository
  url: https://github.com/vesselapi/integrations
- group: build
  title: Vessel Client SDK
  type: SDKs
  url: https://github.com/vesselapi/client-sdk
- group: build
  title: Vessel Node.js SDK (npm)
  type: SDKs
  url: https://www.npmjs.com/package/@vesselapi/sdk
- group: build
  title: Vessel React Link Component (npm)
  type: SDKs
  url: https://www.npmjs.com/package/@vesselapi/react-vessel-link
- group: company
  title: Vessel Blog
  type: Blog
  url: https://www.vessel.dev/blog
- group: docs
  title: Vessel API Documentation (source)
  type: Documentation
  url: https://github.com/vesselapi/all-api-docs
- group: docs
  title: Vessel API Reference (OpenAPI sources)
  type: APIReference
  url: https://github.com/vesselapi/all-api-docs/tree/main/docs/pages
- group: start
  title: Vessel Getting Started
  type: GettingStarted
  url: https://github.com/vesselapi/all-api-docs/blob/main/docs/pages/home/getting-started.mdx
- group: commercial
  title: Vessel Pricing
  type: Pricing
  url: https://www.vessel.dev/pricing
- group: commercial
  title: Vessel Privacy Policy
  type: PrivacyPolicy
  url: https://www.vessel.dev/privacy
- group: commercial
  title: Vessel Terms of Service
  type: TermsOfService
  url: https://drive.google.com/file/d/1MAhix9lfQdMW7B600vYeMNtdY3vnQzIQ/view
- group: operate
  title: Vessel Support
  type: Support
  url: https://www.vessel.dev/contact
- group: operate
  title: Vessel Feature Requests
  type: Roadmap
  url: https://vesselapi.canny.io/
- group: build
  href: https://artifacts.apis.io/vessel/packages/vessel-packages.yml
  title: ''
  type: Packages
  url: packages/vessel-packages.yml
- group: agent
  href: https://artifacts.apis.io/vessel/llms/vessel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vessel-llms.txt
- group: other
  href: https://artifacts.apis.io/vessel/overlays/vessel-crm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vessel-crm-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vessel/conformance/vessel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vessel-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vessel/conformance/vessel-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vessel-conformance.yml
- group: design
  href: https://artifacts.apis.io/vessel/errors/vessel-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vessel-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vessel/lifecycle/vessel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vessel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vessel/conventions/vessel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vessel-conventions.yml
- group: design
  href: https://artifacts.apis.io/vessel/data-model/vessel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vessel-data-model.yml
- group: design
  href: https://artifacts.apis.io/vessel/components/vessel-components.yml
  title: ''
  type: Components
  url: components/vessel-components.yml
- group: start
  href: https://artifacts.apis.io/vessel/sandbox/vessel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vessel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vessel/asyncapi/vessel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vessel-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vessel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/vessel/examples/vessel-list-crm-contacts-example.json
  title: ''
  type: Examples
  url: examples/vessel-list-crm-contacts-example.json
- group: operate
  href: https://artifacts.apis.io/vessel/rate-limits/vessel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vessel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vessel/plans/vessel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vessel-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/vessel/finops/vessel-finops.yml
  title: ''
  type: FinOps
  url: finops/vessel-finops.yml
- group: design
  href: https://artifacts.apis.io/vessel/vocabulary/vessel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vessel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vessel/rules/vessel-api-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/vessel-api-rules.yml
- group: docs
  href: https://artifacts.apis.io/vessel/json-schema/vessel-contact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vessel-contact-schema.json
- group: docs
  href: https://artifacts.apis.io/vessel/json-schema/vessel-deal-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vessel-deal-schema.json
- group: docs
  href: https://artifacts.apis.io/vessel/json-schema/vessel-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vessel-account-schema.json
- group: design
  href: https://artifacts.apis.io/vessel/json-structure/vessel-contact-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/vessel-contact-structure.json
- group: design
  href: https://artifacts.apis.io/vessel/json-ld/vessel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vessel-context.jsonld
- group: other
  href: https://artifacts.apis.io/vessel/overlays/vessel-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vessel-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vessel/rules/vessel-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/vessel-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/vessel/terms/vessel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vessel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vessel/privacy/vessel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vessel-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/vessel/ai-preferences/vessel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vessel-ai-preferences.yml
created: '2026-05-03'
description: 'Vessel (Kinit Inc.) is a developer-first embedded integrations platform for go-to-market software. It gives a product team one contract to read and write an end customer''s CRM, sales engagement, chat, dialer and marketing automation tools, plus a drop-in browser component — Vessel Link — that handles the end user''s authorization so the host application never touches downstream credentials. Three modules sit on an open-source integrations library: Unification (one normalized schema per vertical), Actions (typed, validated wrappers over a single provider''s native API), and Managed ETL. An /api/passthrough endpoint forwards arbitrary authenticated requests for anything the modules do not cover. Vessel publishes 20 OpenAPI 3.1.0 definitions covering 376 operations in its own documentation repository. As of 2026-08-13 those contracts are still public but the operational surface is not: api.vessel.dev does not answer, api.vessel.land has no DNS record, and both docs.vessel.dev
  and app.vessel.dev are unreachable.'
examples:
- key_count: 5
  name: Vessel Get Session Token Example
  slug: vessel-get-session-token-example
- key_count: 5
  name: Vessel List Connections Example
  slug: vessel-list-connections-example
- key_count: 5
  name: Vessel List Crm Contacts Example
  slug: vessel-list-crm-contacts-example
- key_count: 5
  name: Vessel List Integrations Example
  slug: vessel-list-integrations-example
finops:
- has_sources: true
  method: derived
  name: Vessel Finops
  primary_unit: ''
  service_category: ''
  slug: vessel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vessel.png
json_schemas:
- name: Account
  property_count: 13
  slug: vessel-account
- name: Contact
  property_count: 11
  slug: vessel-contact
- name: Deal
  property_count: 14
  slug: vessel-deal
json_structures:
- name: Vessel Contact Structure
  property_count: 0
  slug: vessel-contact-structure
jsonld:
- class_count: 9
  name: Vessel Context
  property_count: 20
  slug: vessel-context
layout: provider
modified: '2026-08-13'
name: Vessel
nav: Providers
network: true
overview: 'Vessel publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Accounts API, Actions API, Attendees API, and 34 more. Tagged areas include CRM, Chat, Sales Dialer, Embedded Integrations, and Go-To-Market.


  The Vessel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Vessel''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, support, and 45 more developer resources.'
plans:
- name: Vessel Plans Pricing
  plan_count: 3
  slug: vessel-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Vessel Rate Limits
  slug: vessel-rate-limits
rules:
- authorship: derived
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Vessel — api rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: vessel-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vessel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vessel-jsonschema-spectral-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: base
      contribution: -6.32
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.38
  coverage:
    artifact_dirs: 41
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 45.5
    contract_quality: 67.1
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 0.0
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 62.2
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vessel/vessel-2026-06-20T200959.png
security:
- kind: authentication
  name: Vessel Authentication
  slug: vessel-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Vessel Domain Security
  slug: vessel-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: vessel-connect-a-customer-account
  slug: vessel-connect-a-customer-account
  url: https://artifacts.apis.io/vessel/skills/vessel-connect-a-customer-account.md
- name: vessel-read-unified-crm-data
  slug: vessel-read-unified-crm-data
  url: https://artifacts.apis.io/vessel/skills/vessel-read-unified-crm-data.md
- name: vessel-subscribe-to-change-events
  slug: vessel-subscribe-to-change-events
  url: https://artifacts.apis.io/vessel/skills/vessel-subscribe-to-change-events.md
- name: vessel-write-to-a-customers-crm
  slug: vessel-write-to-a-customers-crm
  url: https://artifacts.apis.io/vessel/skills/vessel-write-to-a-customers-crm.md
slug: vessel
tags:
- CRM
- Chat
- Sales Dialer
- Embedded Integrations
- Go-To-Market
- Integration
- iPaaS
- Marketing Automation
- Sales Engagement
- Unified API
- Webhook
website: https://www.vessel.dev/
---
