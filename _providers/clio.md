---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 163
  human_in_the_loop: 0
  name: Clio Agentic Access
  operation_count: 318
  slug: clio-agentic-access
  summary_line: 318 operations · 163 acting
api_count: 2
apis:
- description: The Clio REST API provides access to Clio Manage data and functionality. Documentation is hosted at the developer portal.
  name: Clio API
  slug: api
- description: Clio Webhooks deliver near real-time notifications when matters, contacts, activities, tasks, calendar entries, bills, and other Clio resources are created, updated, or deleted. Subscriptions are mana
  name: Clio Webhooks
  slug: webhooks
- description: The Clio App Directory is the integration marketplace for certified third-party apps that connect to Clio Manage. Apps listed in the directory are reviewed by Clio's developer partnerships team and ma
  name: Clio App Directory
  slug: app-directory
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Activities (Time Entries and Expense Entries) track work done at a firm. Activities are recorded in Clio and then posted on bills to clients. Time Entries can be either be hourly-billable or flat-rate
  name: Clio Activities API
  phrasing_intents:
  - id: Activity#index
    intent: List time and expense activities
    question: How do I pull all time and expense entries from a matter?
  - id: Activity#create
    intent: Create a time or expense activity
    question: How do I record a time entry or expense against a matter?
  - id: Activity#show
    intent: Get one activity
    question: What are the details of a single activity?
  - id: Activity#update
    intent: Update an activity
    question: How do I edit an existing time or expense activity?
  - id: Activity#destroy
    intent: Delete an activity
    question: How do I delete an activity I recorded by mistake?
  phrasing_ops: 5
  slug: clio-activities-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Activity Descriptions are custom Time Entry templates. Activity Descriptions help firms expedite their process for recording Time Entries, and ensure that their Time Entry descriptions are consistent.
  name: Clio Activity Descriptions API
  phrasing_intents:
  - id: ActivityDescription#index
    intent: List activity descriptions
    question: Which activity descriptions are set up for billing?
  - id: ActivityDescription#create
    intent: Create an activity description
    question: How do I define a new activity type my law firm can bill for?
  - id: ActivityDescription#show
    intent: Get an activity description
    question: What are the details of one activity description?
  - id: ActivityDescription#update
    intent: Update an activity description
    question: How do I change an existing activity description?
  - id: ActivityDescription#destroy
    intent: Delete an activity description
    question: How do I remove an activity description?
  phrasing_ops: 5
  slug: clio-activity-descriptions-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Activity Rates API from Clio — 2 operation(s) for activity rates.
  name: Clio Activity Rates API
  phrasing_intents:
  - id: ActivityRate#index
    intent: List activity rates
    question: What hourly rates are set up for my firm?
  - id: ActivityRate#create
    intent: Create an activity rate
    question: How do I set an hourly rate for a contact?
  - id: ActivityRate#show
    intent: Get an activity rate
    question: What is the hourly rate for a specific activity rate?
  - id: ActivityRate#update
    intent: Update an activity rate
    question: How do I change an existing hourly rate?
  - id: ActivityRate#destroy
    intent: Delete an activity rate
    question: How do I remove an hourly rate?
  phrasing_ops: 5
  slug: clio-activity-rates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Once a [Payment](https://help.clio.com/hc/articles/9285641955355-Record-Edit-and-Delete-Payments) or [Credit Note](https://help.clio.com/hc/en-us/articles/9285299888539-Credit-Notes) has been recorded
  name: Clio Allocations API
  phrasing_intents:
  - id: Allocation#index
    intent: List allocations
    question: Which allocations have been made against a particular bill?
  - id: Allocation#show
    intent: Get an allocation
    question: What are the details of one allocation?
  phrasing_ops: 2
  slug: clio-allocations-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: These accounts are meant to mirror the firm’s accounts at their financial institution. Users can add a bank account to Clio to use with [Clio Payments](https://help.clio.com/hc/articles/9285631748507-
  name: Clio Bank Accounts API
  phrasing_intents:
  - id: BankAccount#index
    intent: List bank accounts
    question: Which bank accounts are linked to a user?
  - id: BankAccount#create
    intent: Add a bank account
    question: How do I connect a bank account to a contact so they can be paid by direct deposit?
  - id: BankAccount#show
    intent: Get a bank account
    question: What are the details of one bank account?
  - id: BankAccount#update
    intent: Update a bank account
    question: Can I update the details of an existing bank account?
  - id: BankAccount#destroy
    intent: Delete a bank account
    question: How do I unlink a bank account?
  phrasing_ops: 5
  slug: clio-bank-accounts-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Bank Transactions API from Clio — 2 operation(s) for bank transactions.
  name: Clio Bank Transactions API
  phrasing_intents:
  - id: BankTransaction#index
    intent: List bank transactions
    question: How do I pull all transactions from a bank account?
  - id: BankTransaction#create
    intent: Create a bank transaction
    question: Can I record a new bank transaction for a client?
  - id: BankTransaction#show
    intent: Get a bank transaction
    question: How do I look up one bank transaction?
  - id: BankTransaction#update
    intent: Update a bank transaction
    question: How do I correct a transaction I already recorded?
  - id: BankTransaction#destroy
    intent: Delete a bank transaction
    question: Can I remove a bank transaction?
  phrasing_ops: 5
  slug: clio-bank-transactions-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Bank Transfers API from Clio — 1 operation(s) for bank transfers.
  name: Clio Bank Transfers API
  phrasing_intents:
  - id: BankTransfer#show
    intent: Get a bank transfer
    question: How do I look up one bank transfer by ID?
  phrasing_ops: 1
  slug: clio-bank-transfers-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Bill Themes API from Clio — 2 operation(s) for bill themes.
  name: Clio Bill Themes API
  phrasing_intents:
  - id: BillTheme#index
    intent: List billing themes
    question: What billing themes are available for my firm?
  - id: BillTheme#update
    intent: Update a billing theme
    question: How do I change the settings of an existing bill theme?
  phrasing_ops: 2
  slug: clio-bill-themes-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Users can view all Billable Clients, or clients with outstanding [Bills](https://help.clio.com/hc/en-us/articles/9285169278747-Generate-Bills), on the Billable Clients page, located under the Bills ta
  name: Clio Billable Clients API
  phrasing_intents:
  - id: BillableClient#index
    intent: List billable clients
    question: Which clients are set up as billable?
  phrasing_ops: 1
  slug: clio-billable-clients-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Users can see all [Matters with outstanding bills](https://help.clio.com/hc/en-us/articles/9286116462747#filter-matters-clio-manage-0-0) attached to them by filtering out all non-billable Matters unde
  name: Clio Billable Matters API
  phrasing_intents:
  - id: BillableMatter#ids
    intent: Get IDs of billable matters
    question: Which billable matters have unbilled activity up to a certain date?
  - id: BillableMatter#index
    intent: List billable matters
    question: What billable matters are open for a particular attorney?
  phrasing_ops: 2
  slug: clio-billable-matters-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Billing Settings API from Clio — 1 operation(s) for billing settings.
  name: Clio Billing Settings API
  phrasing_intents:
  - id: BillingSetting#show
    intent: Get the account's billing settings
    question: What are my account's billing settings?
  phrasing_ops: 1
  slug: clio-billing-settings-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Bills are statements of what a user’s client owes for their services over a particular billing period, including legal fees, expenses, and taxes. Users customize, preview, edit, and approve bills befo
  name: Clio Bills API
  phrasing_intents:
  - id: Bill#preview
    intent: Preview a bill as HTML
    question: Can I render a bill as HTML to show a client before sending it?
  - id: Bill#mark_as_sent
    intent: Record that a bill was sent
    question: How do I record that a bill was sent to a client?
  - id: Bill#index
    intent: List bills
    question: Which bills are overdue or past due?
  - id: Bill#show
    intent: Get a single bill
    question: What are the details of one specific bill?
  - id: Bill#update
    intent: Update a bill
    question: How do I change a client's bill after it has been sent?
  - id: Bill#destroy
    intent: Delete or void a bill
    question: Can I delete a bill that hasn't been paid yet?
  phrasing_ops: 6
  slug: clio-bills-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Calendar Entries are used to track appointments or deadlines. Users can view Calendar Entries on any Calendar that they have “Viewer” or “Editor” permission for. Users can create Calendar Entries on a
  name: Clio Calendar Entries API
  phrasing_intents:
  - id: CalendarEntry#index
    intent: List calendar entries
    question: How do I pull all calendar entries for a matter?
  - id: CalendarEntry#create
    intent: Create a calendar entry
    question: How do I add a new calendar entry to a matter?
  - id: CalendarEntry#show
    intent: Get a calendar entry
    question: How do I look up one calendar entry by ID?
  - id: CalendarEntry#update
    intent: Update a calendar entry
    question: How do I change an existing calendar entry?
  - id: CalendarEntry#destroy
    intent: Delete a calendar entry
    question: How do I delete a calendar entry?
  phrasing_ops: 5
  slug: clio-calendar-entries-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Calendar Entry Event Types API from Clio — 2 operation(s) for calendar entry event types.
  name: Clio Calendar Entry Event Types API
  phrasing_intents:
  - id: CalendarEntryEventType#index
    intent: List calendar entry event types
    question: What types of calendar entries can I create in Clio?
  - id: CalendarEntryEventType#create
    intent: Create a calendar entry event type
    question: How do I add a new calendar entry type for appointments?
  - id: CalendarEntryEventType#show
    intent: Get a calendar entry event type
    question: What are the details of one calendar entry event type?
  - id: CalendarEntryEventType#update
    intent: Update a calendar entry event type
    question: How do I rename an existing calendar entry event type?
  - id: CalendarEntryEventType#destroy
    intent: Delete a calendar entry event type
    question: How do I remove a calendar entry event type?
  phrasing_ops: 5
  slug: clio-calendar-entry-event-types-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Calendar Visibilities API from Clio — 2 operation(s) for calendar visibilities.
  name: Clio Calendar Visibilities API
  phrasing_intents:
  - id: CalendarVisibility#index
    intent: List task calendar visibilities
    question: Which task calendars are visible to which users?
  - id: CalendarVisibility#show
    intent: Get a task calendar visibility
    question: What does one task calendar visibility record contain?
  - id: CalendarVisibility#update
    intent: Update a task calendar visibility
    question: How do I change who can see a task calendar?
  phrasing_ops: 3
  slug: clio-calendar-visibilities-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Calendars contain Calendar Entries. All Clio accounts contain one firm Calendar ("AccountCalendar"), personal Calendars for each user ("UserCalendar"), and any number of manually created Calendars ("A
  name: Clio Calendars API
  phrasing_intents:
  - id: Calendar#index
    intent: List calendars
    question: Which calendars are set up in Clio?
  - id: Calendar#create
    intent: Create a calendar
    question: How do I create a new calendar?
  - id: Calendar#show
    intent: Get a calendar
    question: What are the details of one calendar?
  - id: Calendar#update
    intent: Update a calendar
    question: How do I rename or change a calendar?
  - id: Calendar#destroy
    intent: Delete a calendar
    question: How do I delete a calendar?
  phrasing_ops: 5
  slug: clio-calendars-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: This endpoint provides the Legal Aid civil certificated rates, which are the prescribed reimbursement rates for legal services provided under the Legal Aid Scheme. [Support Link](https://help.clio.com
  name: Clio Civil Certificated Rates API
  phrasing_intents:
  - id: LaukCivilCertificatedRate#index
    intent: List certified civil rates
    question: What is the hourly rate for a solicitor conducting a civil hearing in a given region?
  phrasing_ops: 1
  slug: clio-civil-certificated-rates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: This endpoint provides the Legal Aid civil controlled rates, which are the prescribed reimbursement rates for legal services provided under the Legal Aid Scheme. [Support Link](https://help.clio.com/h
  name: Clio Civil Controlled Rates API
  phrasing_intents:
  - id: LaukCivilControlledRate#index
    intent: List civil controlled rates
    question: What are the civil controlled rates for a given region?
  phrasing_ops: 1
  slug: clio-civil-controlled-rates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Clients API from Clio — 1 operation(s) for clients.
  name: Clio Clients API
  phrasing_intents:
  - id: Client#show
    intent: Get the client on a matter
    question: Who is the client on a given matter?
  phrasing_ops: 1
  slug: clio-clients-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Clio Payments Links API from Clio — 2 operation(s) for clio payments links.
  name: Clio Payments Links API
  phrasing_intents:
  - id: ClioPaymentsLink#index
    intent: List Clio Payments links
    question: Which Clio Payments links have been created since a certain date?
  - id: ClioPaymentsLink#create
    intent: Create a Clio Payments link
    question: How do I create a Clio Payments link for a client?
  - id: ClioPaymentsLink#show
    intent: Get a Clio Payments link
    question: What are the details of one Clio Payments link?
  - id: ClioPaymentsLink#update
    intent: Update a Clio Payments link
    question: Can I change the amount or expiry of an existing Clio Payments link?
  phrasing_ops: 4
  slug: clio-clio-payments-links-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Payments allow users to record that funds (from checks, cash, credit cards, etc.) have been transferred from a client to the firm. In order to pay Bills, Payments must be [allocated](https://help.clio
  name: Clio Payments API
  phrasing_intents:
  - id: ClioPaymentsPayment#index
    intent: List payments
    question: Which payments have been made to a particular bill?
  - id: ClioPaymentsPayment#show
    intent: Get a payment
    question: How do I look up one payment by its ID?
  phrasing_ops: 2
  slug: clio-clio-payments-payments-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Comments are short text messages which can be associated with either Documents or Folders. If the Comment is created in association with a Document, it will also be associated with the Document's late
  name: Clio Comments API
  phrasing_intents:
  - id: Comment#index
    intent: List comments on documents and folders
    question: Which comments have been added to a document or folder?
  - id: Comment#create
    intent: Add a comment to a matter
    question: How do I add a note to a matter by email or elsewhere?
  - id: Comment#show
    intent: Get a comment
    question: What does a specific comment say?
  - id: Comment#update
    intent: Edit a comment
    question: How do I edit a comment?
  - id: Comment#destroy
    intent: Delete a comment
    question: Can I remove a comment I added to a matter by mistake?
  phrasing_ops: 5
  slug: clio-comments-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Users can view all logged phone calls and emails under the Communications tab in Clio. This is also where they can use [Clio internal messages](https://help.clio.com/hc/en-us/articles/9125264015259-In
  name: Clio Communications API
  phrasing_intents:
  - id: Communication#index
    intent: List communications
    question: How do I see all the communications recorded in Clio?
  - id: Communication#create
    intent: Create a communication
    question: How do I record a new email or phone call with a client in Clio?
  - id: Communication#show
    intent: Get a communication
    question: How do I read one communication by its ID?
  - id: Communication#update
    intent: Update a communication
    question: How do I edit an existing communication?
  - id: Communication#destroy
    intent: Delete a communication
    question: How do I delete a communication?
  phrasing_ops: 5
  slug: clio-communications-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: All clients, prospective clients, companies, and external co-counsels can be viewed as Contacts under the Contacts tab in Clio Manage. [Support Link](https://help.clio.com/hc/en-us/articles/9290486281
  name: Clio Contacts API
  phrasing_intents:
  - id: Contact#index
    intent: List contacts
    question: How do I find all my contacts?
  - id: Contact#create
    intent: Create a contact
    question: How do I add a new contact to Clio?
  - id: Contact#show
    intent: Get a contact
    question: How do I look up one contact's details?
  - id: Contact#update
    intent: Update a contact
    question: How do I change an existing contact's details?
  - id: Contact#destroy
    intent: Delete a contact
    question: How do I delete a contact?
  phrasing_ops: 5
  slug: clio-contacts-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Conversation Messages API from Clio — 2 operation(s) for conversation messages.
  name: Clio Conversation Messages API
  phrasing_intents:
  - id: ConversationMessage#index
    intent: List messages in a conversation
    question: How do I pull all the messages exchanged in a client conversation?
  - id: ConversationMessage#create
    intent: Send a message to a conversation
    question: How do I reply to a client conversation from my app?
  - id: ConversationMessage#show
    intent: Get one conversation message
    question: How do I read a single message from a conversation?
  phrasing_ops: 3
  slug: clio-conversation-messages-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Conversations API from Clio — 2 operation(s) for conversations.
  name: Clio Conversations API
  phrasing_intents:
  - id: Conversation#index
    intent: List client conversations
    question: How do I list all conversations with a client?
  - id: Conversation#show
    intent: Get one conversation
    question: How do I read a single conversation by ID?
  - id: Conversation#update
    intent: Update a conversation
    question: How do I update a conversation's subject or notes?
  phrasing_ops: 3
  slug: clio-conversations-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Credit Memos allow users to write off amounts that clients owe on approved Bills. They can be added in two "ways": when viewing a Bill, or when making a payment on a Bill. [Support Link](https://help.'
  name: Clio Credit Memos API
  phrasing_intents:
  - id: CreditMemo#index
    intent: List credit memos
    question: Which credit memos have been issued to a client?
  - id: CreditMemo#show
    intent: Get a credit memo
    question: What are the details of one credit memo?
  phrasing_ops: 2
  slug: clio-credit-memos-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: This endpoint provides the Legal Aid criminal controlled rates, which are the prescribed reimbursement rates for legal services provided under the Legal Aid Scheme. [Support Link](https://help.clio.co
  name: Clio Criminal Controlled Rates API
  phrasing_intents:
  - id: LaukCriminalControlledRate#index
    intent: List criminal controlled rates
    question: What are the controlled rates for criminal cases in a region?
  phrasing_ops: 1
  slug: clio-criminal-controlled-rates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Currencies API from Clio — 1 operation(s) for currencies.
  name: Clio Currencies API
  phrasing_intents:
  - id: Currency#index
    intent: List currencies
    question: What currencies does Clio support?
  phrasing_ops: 1
  slug: clio-currencies-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'In Clio, applications can create custom actions in our interface. Links are unique across an application, user, location in the UI (`ui_reference`) and label. When the user clicks on a custom action, '
  name: Clio Custom Actions API
  phrasing_intents:
  - id: CustomAction#index
    intent: List custom actions
    question: What custom actions are set up in my Clio account?
  - id: CustomAction#create
    intent: Create a custom action
    question: How do I add a new custom action to Clio?
  - id: CustomAction#show
    intent: Get a custom action
    question: How do I look up one custom action by ID?
  - id: CustomAction#update
    intent: Update a custom action
    question: How do I change an existing custom action?
  - id: CustomAction#destroy
    intent: Delete a custom action
    question: How do I delete a custom action?
  phrasing_ops: 5
  slug: clio-custom-actions-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Custom Field Sets API from Clio — 2 operation(s) for custom field sets.
  name: Clio Custom Field Sets API
  phrasing_intents:
  - id: CustomFieldSet#index
    intent: List custom field sets
    question: Which custom field sets are defined in Clio?
  - id: CustomFieldSet#create
    intent: Create a custom field set
    question: How do I define a new custom field set?
  - id: CustomFieldSet#show
    intent: Get a custom field set
    question: What fields does a given custom field set contain?
  - id: CustomFieldSet#update
    intent: Update a custom field set
    question: How do I change the fields on an existing custom field set?
  - id: CustomFieldSet#destroy
    intent: Delete a custom field set
    question: How do I delete a custom field set?
  phrasing_ops: 5
  slug: clio-custom-field-sets-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Custom Fields API from Clio — 2 operation(s) for custom fields.
  name: Clio Custom Fields API
  phrasing_intents:
  - id: CustomField#index
    intent: List custom fields
    question: What custom fields exist in Clio?
  - id: CustomField#create
    intent: Create a custom field
    question: Can I add a custom field to my Clio account?
  - id: CustomField#show
    intent: Get a custom field
    question: What type and options does a particular custom field have?
  - id: CustomField#update
    intent: Update a custom field
    question: How do I change the options on an existing custom field?
  - id: CustomField#destroy
    intent: Delete a custom field
    question: How do I delete a custom field I no longer use?
  phrasing_ops: 5
  slug: clio-custom-fields-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Damages API from Clio — 2 operation(s) for damages.
  name: Clio Damages API
  phrasing_intents:
  - id: Damage#index
    intent: List damages
    question: Which damages have been created since a certain date?
  - id: Damage#create
    intent: Create a damage
    question: How do I record a new damage?
  - id: Damage#show
    intent: Get a damage
    question: What are the details of one damage?
  - id: Damage#update
    intent: Update a damage
    question: How do I edit an existing damage?
  - id: Damage#destroy
    intent: Delete a damage
    question: How do I delete a damage?
  phrasing_ops: 5
  slug: clio-damages-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Document Archives API from Clio — 3 operation(s) for document archives.
  name: Clio Document Archives API
  phrasing_intents:
  - id: DocumentArchive#download
    intent: Download a document archive
    question: How do I download the file behind a document archive?
  - id: DocumentArchive#create
    intent: Create a document archive
    question: How do I archive a document?
  - id: DocumentArchive#show
    intent: Get a document archive
    question: What are the details of a document archive?
  phrasing_ops: 3
  slug: clio-document-archives-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Document Automation uses Document Templates to create standardized documents. Users select a Document Template (that they have created and uploaded) and a Matter to automatically create a document usi
  name: Clio Document Automations API
  phrasing_intents:
  - id: DocumentAutomation#index
    intent: List document automation templates
    question: Which document automation templates are set up in my Clio account?
  - id: DocumentAutomation#create
    intent: Create a document automation template
    question: How do I create a new document automation template?
  - id: DocumentAutomation#show
    intent: Get one document automation template
    question: What are the settings of a specific document automation template?
  phrasing_ops: 3
  slug: clio-document-automations-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Clio users can add Document Categories to their account to help organize their Documents. When a Document is uploaded or edited, a Document Category can be assigned. Users can filter by Document Categ
  name: Clio Document Categories API
  phrasing_intents:
  - id: DocumentCategory#index
    intent: List document categories
    question: What document categories exist in my practice?
  - id: DocumentCategory#create
    intent: Create a document category
    question: How do I add a new document category for client files?
  - id: DocumentCategory#show
    intent: Get a document category
    question: What are the details of one document category?
  - id: DocumentCategory#update
    intent: Update a document category
    question: How do I rename an existing document category?
  - id: DocumentCategory#destroy
    intent: Delete a document category
    question: How do I delete a document category I no longer use?
  phrasing_ops: 5
  slug: clio-document-categories-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Document Templates are files used to create standardized documents using Clio’s Document Automation feature. Document Templates contain merge fields, which are used to pull information from Clio into '
  name: Clio Document Templates API
  phrasing_intents:
  - id: DocumentTemplate#download
    intent: Download a document template
    question: How do I download the actual file contents of a document template?
  - id: DocumentTemplate#index
    intent: List document templates
    question: Which document templates exist in my firm?
  - id: DocumentTemplate#create
    intent: Create a document template
    question: How do I create a new reusable document template?
  - id: DocumentTemplate#show
    intent: Get a document template
    question: What are the details of one document template?
  - id: DocumentTemplate#update
    intent: Update a document template
    question: How do I edit an existing document template?
  - id: DocumentTemplate#destroy
    intent: Delete a document template
    question: How do I delete a document template?
  phrasing_ops: 6
  slug: clio-document-templates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Versions contain information about the version history of a document. Versioning allows users to track changes made to a document over time. [Support Link](https://help.clio.com/hc/en-us/articles/9290
  name: Clio Document Versions API
  phrasing_intents:
  - id: DocumentVersion#save_as_latest_version
    intent: Make a document version the latest version
    question: How do I make an older version of a document the latest version?
  - id: DocumentVersion#index
    intent: List a document's versions
    question: What versions exist for a document?
  phrasing_ops: 2
  slug: clio-document-versions-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Clio Documents are files uploaded to Clio. Files uploaded to Clio’s document integrations (e.g. Google Drive and Office365) are inaccessible through the API. [Support Link](https://help.clio.com/hc/en
  name: Clio Documents API
  phrasing_intents:
  - id: Document#download
    intent: Download a document
    question: How do I download a document by its ID?
  - id: Document#copy
    intent: Copy a document into a new document
    question: How do I make a copy of an existing document in Clio?
  - id: Document#index
    intent: List documents
    question: Which documents are attached to a matter?
  - id: Document#create
    intent: Create a document
    question: How do I create a new document?
  - id: Document#show
    intent: Get a document
    question: What are the details of a single document?
  - id: Document#update
    intent: Update a document
    question: How do I rename a document?
  - id: Document#destroy
    intent: Trash a document
    question: How do I delete a document?
  phrasing_ops: 7
  slug: clio-documents-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Email Addresses are email addresses associated with a Contact. This endpoint returns all email addresses associated with a Contact.
  name: Clio Email Addresses API
  phrasing_intents:
  - id: EmailAddress#index
    intent: List a contact's email addresses
    question: What email addresses does a contact have on file?
  phrasing_ops: 1
  slug: clio-email-addresses-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Event metrics keep track of firm users' unread web and mobile [In-app notifications](https://help.clio.com/hc/en-us/articles/9290346939547-Set-Up-Clio-Manage#settings-0-3) and unread [Clio Internal Me
  name: Clio Event Metrics API
  phrasing_intents:
  - id: EventMetrics#index
    intent: Count unread in-app events
    question: How many unread in-app notifications do I have?
  phrasing_ops: 1
  slug: clio-event-metrics-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: This endpoint provides the Legal Aid expense category rates, which are the prescribed reimbursement rates for legal services provided under the Legal Aid Scheme. [Support Link](https://help.clio.com/h
  name: Clio Expense Categories API
  phrasing_intents:
  - id: ExpenseCategory#index
    intent: List expense categories
    question: How do I list all the expense categories in a practice?
  - id: ExpenseCategory#create
    intent: Create an expense category
    question: How do I add a new expense category to a practice?
  - id: ExpenseCategory#show
    intent: Get one expense category
    question: How do I look up a single expense category by ID?
  - id: ExpenseCategory#update
    intent: Update an expense category
    question: How do I rename or edit an existing expense category?
  - id: ExpenseCategory#destroy
    intent: Delete an expense category
    question: How do I delete an expense category?
  - id: LaukExpenseCategory#index
    intent: List LAUK expense categories
    question: How do I list the LAUK expense categories for a region?
  phrasing_ops: 6
  slug: clio-expense-categories-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Files stored in Clio’s Documents section are organized in folders. Folders are automatically generated for new Contacts and Matters. Folders can also be manually created anywhere in the folder structu
  name: Clio Folders API
  phrasing_intents:
  - id: Folder#list
    intent: List the contents of a folder
    question: What documents are inside a particular folder?
  - id: Folder#index
    intent: List all folders
    question: What folders exist in my practice?
  - id: Folder#create
    intent: Create a folder inside a folder
    question: How do I create a new folder inside an existing folder?
  - id: Folder#show
    intent: Get a folder's details
    question: What are the details of a specific folder?
  - id: Folder#update
    intent: Rename, move or restore a folder
    question: Can I rename a folder or move it into another folder?
  - id: Folder#destroy
    intent: Move a folder to the trash
    question: How do I delete a folder?
  phrasing_ops: 6
  slug: clio-folders-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Grant Funding Sources API from Clio — 2 operation(s) for grant funding sources.
  name: Clio Grant Funding Sources API
  phrasing_intents:
  - id: GrantFundingSource#index
    intent: List grant funding sources
    question: Which grant funding sources are set up in Clio?
  - id: GrantFundingSource#create
    intent: Create a grant funding source
    question: How do I add a new grant funding source?
  - id: GrantFundingSource#update
    intent: Update a grant funding source
    question: How do I change an existing grant funding source?
  - id: GrantFundingSource#destroy
    intent: Delete a grant funding source
    question: How do I remove a grant funding source?
  phrasing_ops: 4
  slug: clio-grant-funding-sources-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Grants API from Clio — 2 operation(s) for grants.
  name: Clio Grants API
  phrasing_intents:
  - id: Grant#index
    intent: List grants
    question: Which grants have been created since a certain date?
  - id: Grant#create
    intent: Create a grant
    question: How do I create a new grant record?
  - id: Grant#show
    intent: Get a grant
    question: What are the details of one grant?
  - id: Grant#update
    intent: Update a grant
    question: How do I edit an existing grant?
  - id: Grant#destroy
    intent: Delete a grant
    question: How do I delete a grant?
  phrasing_ops: 5
  slug: clio-grants-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: In Clio, [permission levels](https://help.clio.com/hc/en-us/articles/9200279456667-Account-Users-and-Permissions#user-permissions-clio-manage--0-2) and [Matter permissions](https://help.clio.com/hc/en
  name: Clio Groups API
  phrasing_intents:
  - id: Group#index
    intent: List contact groups
    question: Which contact groups exist in my account?
  - id: Group#create
    intent: Create a contact group
    question: How do I create a new contact group?
  - id: Group#show
    intent: Get a contact group
    question: What are the details of one contact group?
  - id: Group#update
    intent: Update a contact group
    question: How do I rename or edit a contact group?
  - id: Group#destroy
    intent: Delete a contact group
    question: How do I delete a contact group?
  phrasing_ops: 5
  slug: clio-groups-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Interest Charges API from Clio — 2 operation(s) for interest charges.
  name: Clio Interest Charges API
  phrasing_intents:
  - id: InterestCharge#index
    intent: List interest charges
    question: How do I see the interest charges on a client's account?
  - id: InterestCharge#destroy
    intent: Delete an interest charge
    question: How do I remove an interest charge from a bill?
  phrasing_ops: 2
  slug: clio-interest-charges-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: There are over 1000 jurisdictions available to choose from when using Court Rules. These jurisdictions contain state, federal, appellate, and bankruptcy courts from across the United States. Jurisdict
  name: Clio Jurisdictions API
  phrasing_intents:
  - id: Jurisdiction#index
    intent: List jurisdictions
    question: Which jurisdictions are set up for my account?
  - id: Jurisdiction#show
    intent: Get a jurisdiction
    question: What are the details of one jurisdiction?
  phrasing_ops: 2
  slug: clio-jurisdictions-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Jurisdictions-to-Triggers calculates the effective dates of related court and agency rules that a lawyer must do for a Trigger. A Trigger is an activity or event which a lawyer or court does in a juri
  name: Clio Jurisdictions To Triggers API
  phrasing_intents:
  - id: JurisdictionsToTrigger#index
    intent: List triggers for a jurisdiction
    question: What triggers are configured for a given jurisdiction?
  - id: JurisdictionsToTrigger#show
    intent: Get one trigger for a jurisdiction
    question: What does a single trigger for a jurisdiction contain?
  phrasing_ops: 2
  slug: clio-jurisdictions-to-triggers-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Line Items API from Clio — 2 operation(s) for line items.
  name: Clio Line Items API
  phrasing_intents:
  - id: LineItem#index
    intent: List line items on bills
    question: How do I list the line items on a client's bill?
  - id: LineItem#update
    intent: Update a line item
    question: How do I change the amount on a line item?
  - id: LineItem#destroy
    intent: Delete a line item
    question: Can I delete a line item from a bill?
  phrasing_ops: 3
  slug: clio-line-items-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Log Entries populate the “Recents” dropdown in the header. The “Recent” section displays the ten Matters and Contacts that the user most recently accessed. When a user accesses a Contact or a Matter, '
  name: Clio Log Entries API
  phrasing_intents:
  - id: LogEntry#index
    intent: List log entries
    question: How do I pull the audit log entries from Clio?
  phrasing_ops: 1
  slug: clio-log-entries-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: All clients, prospective clients, companies, and external co-counsels can be viewed as Contacts under the Contacts tab in Clio Manage. [Support Link](https://help.clio.com/hc/en-us/articles/9290486281
  name: Clio Matter Contacts API
  phrasing_intents:
  - id: MatterContacts#index
    intent: List contacts on a matter
    question: Who are the people associated with a matter?
  phrasing_ops: 1
  slug: clio-matter-contacts-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: A Matter Docket connects a Matter with a Court Rule (and all of the Calendar Entries associated with the Court Rule). Matter Dockets are viewable on the Matter Edit screen under the Court Rules headin
  name: Clio Matter Dockets API
  phrasing_intents:
  - id: MatterDocket#preview
    intent: Preview calendar dates a docket would create
    question: How would a matter docket's deadlines look in a jurisdiction's calendar?
  - id: MatterDocket#index
    intent: List matter dockets
    question: Which matter dockets exist for a matter?
  - id: MatterDocket#create
    intent: Create a matter docket
    question: How do I create a docket for a client matter?
  - id: MatterDocket#show
    intent: Get a matter docket
    question: What deadlines are on a specific matter docket?
  - id: MatterDocket#destroy
    intent: Delete a matter docket
    question: How do I delete a matter docket?
  phrasing_ops: 5
  slug: clio-matter-dockets-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Matter Stages API from Clio — 1 operation(s) for matter stages.
  name: Clio Matter Stages API
  phrasing_intents:
  - id: MatterStage#index
    intent: List matter stages
    question: What matter stages are set up for a practice area?
  phrasing_ops: 1
  slug: clio-matter-stages-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: '[Matters](https://help.clio.com/hc/en-us/articles/9285920226075-Clio-Manage-Matters-Overview) in Clio represent a firm’s cases. All relevant information—Bills, Documents, Time Entries, etc.—are contai'
  name: Clio Matters API
  phrasing_intents:
  - id: Matter#index
    intent: List matters
    question: Which matters are open and billable?
  - id: Matter#create
    intent: Create a matter
    question: How do I open a new matter for a client?
  - id: Matter#show
    intent: Get a matter
    question: What are the details of one matter?
  - id: Matter#update
    intent: Update a matter
    question: How do I change the status of an existing matter?
  - id: Matter#destroy
    intent: Delete a matter
    question: How do I delete a matter?
  phrasing_ops: 5
  slug: clio-matters-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Medical Bills are a subset of Medical Records Details and can be used to keep track of documents, bill dates, and liens. Note that these endpoints only handle Updating and Destroying a record. Creatin
  name: Clio Medical Bills API
  phrasing_intents:
  - id: MedicalBill#update
    intent: Update a medical bill
    question: How do I edit a medical bill?
  - id: MedicalBill#destroy
    intent: Delete a medical bill
    question: How do I delete a medical bill record?
  phrasing_ops: 2
  slug: clio-medical-bills-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Medical Records are a subset of Medical Records Details and can be used to keep track of documents, start dates, and end dates. Note that these endpoints only handle Updating and Destroying a record. '
  name: Clio Medical Records API
  phrasing_intents:
  - id: MedicalRecord#update
    intent: Update a medical record
    question: How do I change a patient's diagnosis in their medical record?
  - id: MedicalRecord#destroy
    intent: Delete a medical record
    question: How do I delete a patient's medical record?
  phrasing_ops: 2
  slug: clio-medical-records-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Medical Records Details allow you to track requests for medical records and medical bills, track treatment dates, follow up on requests, upload medical files, and track liens and outstanding balances '
  name: Clio Medical Records Details API
  phrasing_intents:
  - id: MedicalRecordsRequest#index
    intent: List medical records details
    question: Which medical records were created or updated since a date?
  - id: MedicalRecordsRequest#create
    intent: Create medical records details and bills
    question: How do I submit a patient's medical records, records and bills together?
  - id: MedicalRecordsRequest#show
    intent: Get one medical records detail
    question: What are the details of one medical records detail?
  - id: MedicalRecordsRequest#update
    intent: Update a medical records detail
    question: How do I edit an existing medical records detail?
  - id: MedicalRecordsRequest#destroy
    intent: Delete a medical records detail
    question: What happens to medical records and bills when I delete a detail?
  phrasing_ops: 5
  slug: clio-medical-records-details-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: In-app notifications are used to notify firm users of important events or changes in Clio, initiated by other firm users. These events are displayed in the **Your firm** tab of the notifications panel
  name: Clio My Events API
  phrasing_intents:
  - id: MyEvent#index
    intent: List my in-app notification events
    question: What notifications have been sent to my Clio app?
  - id: MyEvent#update
    intent: Mark an in-app event as read or unread
    question: How do I mark a notification as read?
  - id: MyEvent#destroy
    intent: Clear an in-app notification event
    question: How do I clear a single notification from my app?
  phrasing_ops: 3
  slug: clio-my-events-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Notes can be added to Matters or Contacts in Clio to record meeting notes, research, or anything else a user might want. The field can hold hundreds of pages, so users can add plenty of information. N
  name: Clio Notes API
  phrasing_intents:
  - id: Note#index
    intent: List notes of a given type
    question: How do I pull all notes on a matter?
  - id: Note#create
    intent: Create a note
    question: How do I add a note to a contact or matter?
  - id: Note#show
    intent: Get a note
    question: How do I read one note?
  - id: Note#update
    intent: Update a note
    question: How do I edit a note?
  - id: Note#destroy
    intent: Delete a note
    question: How do I delete a note?
  phrasing_ops: 5
  slug: clio-notes-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Outstanding Client Balances API from Clio — 1 operation(s) for outstanding client balances.
  name: Clio Outstanding Client Balances API
  phrasing_intents:
  - id: OutstandingClientBalance#index
    intent: List outstanding client balances
    question: Which clients have bills that are still outstanding?
  phrasing_ops: 1
  slug: clio-outstanding-client-balances-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Phone Numbers are phone numbers associated with a Contact. This endpoint returns all phone numbers associated with a Contact.
  name: Clio Phone Numbers API
  phrasing_intents:
  - id: PhoneNumber#index
    intent: List a contact's phone numbers
    question: What phone numbers are on a client's contact record?
  phrasing_ops: 1
  slug: clio-phone-numbers-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The practice area field can be added to Matters and used for filtering purposes, or just for reference. Users can create their own practice areas in their [Firm Preferences settings](https://help.clio
  name: Clio Practice Areas API
  phrasing_intents:
  - id: PracticeArea#index
    intent: List practice areas
    question: Which practice areas are set up in my Clio account?
  - id: PracticeArea#create
    intent: Create a practice area
    question: How do I add a new practice area to Clio?
  - id: PracticeArea#show
    intent: Get a practice area
    question: What are the details of one practice area?
  - id: PracticeArea#update
    intent: Update a practice area
    question: Can I rename an existing practice area?
  - id: PracticeArea#destroy
    intent: Delete a practice area
    question: How do I remove a practice area I no longer use?
  phrasing_ops: 5
  slug: clio-practice-areas-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Related Contacts API from Clio — 1 operation(s) for related contacts.
  name: Clio Related Contacts API
  phrasing_intents:
  - id: RelatedContacts#index
    intent: List contacts related to a matter
    question: Who are the people related to a given matter?
  phrasing_ops: 1
  slug: clio-related-contacts-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Relationships are used on a Matter to track Contacts related to the Matter. Relationships are can be found on the Contacts sub tab of a Matter. [Support Link](https://help.clio.com/hc/en-us/articles/9
  name: Clio Relationships API
  phrasing_intents:
  - id: Relationship#index
    intent: List matter contacts
    question: Which contacts are on a given matter?
  - id: Relationship#create
    intent: Add a contact to a matter
    question: How do I add a contact to a matter?
  - id: Relationship#show
    intent: Get a relationship
    question: What are the details of one relationship?
  - id: Relationship#update
    intent: Update a relationship
    question: How do I change a contact's role on a matter?
  - id: Relationship#destroy
    intent: Delete a relationship
    question: How do I remove a contact from a matter?
  phrasing_ops: 5
  slug: clio-relationships-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Reminders can be added to Tasks or Calendar Entries. Reminder emails can be sent by a User to themselves, other Users, Clio For Co-Counsel/Clio Connect Contacts, or [any authorized email](https://help
  name: Clio Reminders API
  phrasing_intents:
  - id: Reminder#index
    intent: List reminders
    question: What reminders are set up for a calendar event?
  - id: Reminder#create
    intent: Create a reminder
    question: How do I set a reminder on a task or calendar event?
  - id: Reminder#show
    intent: Get a reminder
    question: What are the details of one reminder?
  - id: Reminder#update
    intent: Update a reminder
    question: How do I change the details of an existing reminder?
  - id: Reminder#destroy
    intent: Delete a reminder
    question: How do I delete a reminder?
  phrasing_ops: 5
  slug: clio-reminders-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Report Presets can be created to streamline report generation workflow by saving report option parameters as a Preset. [Support Link](https://help.clio.com/hc/en-us/articles/9290078155803-Generate-Rep
  name: Clio Report Presets API
  phrasing_intents:
  - id: ReportPreset#generate_report
    intent: Generate a report from a report preset
    question: Can I run a stored report preset to produce a new report file?
  - id: ReportPreset#index
    intent: List saved report presets
    question: Which saved report presets do I have?
  - id: ReportPreset#create
    intent: Create a saved report preset
    question: How do I save a report as a preset for later use?
  - id: ReportPreset#show
    intent: Get a saved report preset
    question: What are the settings of one saved report preset?
  - id: ReportPreset#update
    intent: Update a saved report preset
    question: How do I change the settings of an existing report preset?
  - id: ReportPreset#destroy
    intent: Delete a saved report preset
    question: How do I delete a report preset I no longer use?
  phrasing_ops: 6
  slug: clio-report-presets-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Schedule report generation for an existing Report Preset using Report Schedules. A Report Schedule will generate reports from the specified Preset's report options on a daily, weekly or monthly basis.
  name: Clio Report Schedules API
  phrasing_intents:
  - id: ReportSchedule#index
    intent: List report schedules
    question: Which report schedules are set up for my firm?
  - id: ReportSchedule#create
    intent: Create a report schedule
    question: How do I schedule a report to run automatically?
  - id: ReportSchedule#show
    intent: Get a report schedule
    question: What are the details of one report schedule?
  - id: ReportSchedule#update
    intent: Update a report schedule
    question: Can I change the settings of an existing report schedule?
  - id: ReportSchedule#destroy
    intent: Delete a report schedule
    question: How do I stop a scheduled report by deleting its schedule?
  phrasing_ops: 5
  slug: clio-report-schedules-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Reports API from Clio — 3 operation(s) for reports.
  name: Clio Reports API
  phrasing_intents:
  - id: Report#download
    intent: Download a completed report
    question: How do I download a report that has already finished running?
  - id: Report#index
    intent: List reports
    question: Which reports have been run in Clio?
  - id: Report#create
    intent: Create a new report
    question: How do I create a new report to run?
  - id: Report#show
    intent: Get one report
    question: What are the details of a single report?
  phrasing_ops: 4
  slug: clio-reports-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Service Types are used when creating new Court Rules involving the delivery of documents. In order to calculate the correct deadline to send the document, an account will specify their Service Type. C
  name: Clio Service Types API
  phrasing_intents:
  - id: ServiceType#index
    intent: List service types
    question: What service types are available for court rules?
  - id: ServiceType#show
    intent: Get one service type
    question: What are the details of a specific service type?
  phrasing_ops: 2
  slug: clio-service-types-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: With Task Template Lists, users can create groups of [Task Templates](https://docs.developers.clio.com/clio-manage/api-reference/#tag/Task-Templates) for the types of projects they work on most often.
  name: Clio Task Template Lists API
  phrasing_intents:
  - id: TaskTemplateList#copy
    intent: Copy a task template list
    question: How do I duplicate a task template list?
  - id: TaskTemplateList#index
    intent: List task template lists
    question: Which task template lists exist in my practice?
  - id: TaskTemplateList#create
    intent: Create a task template list
    question: How do I create a new task template list?
  - id: TaskTemplateList#show
    intent: Get a task template list
    question: What tasks are in a particular task template list?
  - id: TaskTemplateList#update
    intent: Update a task template list
    question: How do I rename or reorder tasks in a task template list?
  - id: TaskTemplateList#destroy
    intent: Delete a task template list
    question: How do I delete a task template list?
  phrasing_ops: 6
  slug: clio-task-template-lists-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Task Templates are the individual [Tasks](https://docs.developers.clio.com/clio-manage/api-reference/#tag/Tasks) which comprise a [Task Template List](https://docs.developers.clio.com/clio-manage/api-
  name: Clio Task Templates API
  phrasing_intents:
  - id: TaskTemplate#index
    intent: List task templates
    question: What task templates exist in my Clio account?
  - id: TaskTemplate#create
    intent: Create a task template
    question: How do I create a reusable task template for recurring matters?
  - id: TaskTemplate#show
    intent: Get a task template
    question: What are the details of one task template?
  - id: TaskTemplate#update
    intent: Update a task template
    question: How do I edit an existing task template?
  - id: TaskTemplate#destroy
    intent: Delete a task template
    question: How do I delete a task template I no longer use?
  phrasing_ops: 5
  slug: clio-task-templates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Task Types are used to better categorize and filter tasks. This is a simple text field which is limited to 50 characters. Task Types are part of the Advanced Tasks feature which is not available to al
  name: Clio Task Types API
  phrasing_intents:
  - id: TaskType#index
    intent: List matter task types
    question: What task types are available for matters?
  - id: TaskType#create
    intent: Create a matter task type
    question: How do I add a new task type for matters?
  - id: TaskType#show
    intent: Get a matter task type
    question: What are the details of one task type?
  - id: TaskType#update
    intent: Update a matter task type
    question: How do I rename an existing task type?
  phrasing_ops: 4
  slug: clio-task-types-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Tasks are used to assign and track work. Users can set priorities, due dates, and add reminders. Tasks can be assigned to firm users as well as Contacts (such as clients or co-counsel). [Support Link]
  name: Clio Tasks API
  phrasing_intents:
  - id: Task#index
    intent: List tasks
    question: Which tasks are assigned to a given client?
  - id: Task#create
    intent: Create a task
    question: How do I create a new task for a client?
  - id: Task#show
    intent: Get a task
    question: What are the details of one task?
  - id: Task#update
    intent: Update a task
    question: How do I mark a task as complete?
  - id: Task#destroy
    intent: Delete a task
    question: How do I delete a task?
  phrasing_ops: 5
  slug: clio-tasks-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Tax Rate Configurations API from Clio — 2 operation(s) for tax rate configurations.
  name: Clio Tax Rate Configurations API
  phrasing_intents:
  - id: TaxRateConfiguration#index
    intent: List tax rate configurations
    question: Which tax rates are configured in my Clio account?
  - id: TaxRateConfiguration#create
    intent: Create a tax rate configuration
    question: How do I add a new tax rate for a tax authority?
  - id: TaxRateConfiguration#show
    intent: Get a tax rate configuration
    question: What rate and authority does a specific tax rate configuration have?
  - id: TaxRateConfiguration#update
    intent: Update a tax rate configuration
    question: How do I change the rate on an existing tax rate configuration?
  - id: TaxRateConfiguration#destroy
    intent: Delete a tax rate configuration
    question: Can I delete a tax rate configuration that is still in use?
  phrasing_ops: 5
  slug: clio-tax-rate-configurations-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Clio''s Text Snippets feature allows users to create a list of predefined abbreviations for commonly used phrases. For example, a user could configure their settings to have “meeting with client” show '
  name: Clio Text Snippets API
  phrasing_intents:
  - id: TextSnippet#index
    intent: List text snippets
    question: What text snippets do I have saved for reuse?
  - id: TextSnippet#create
    intent: Create a text snippet
    question: How do I save a reusable text snippet?
  - id: TextSnippet#show
    intent: Get a text snippet
    question: What does a specific text snippet contain?
  - id: TextSnippet#update
    intent: Update a text snippet
    question: How do I change the text of an existing snippet?
  - id: TextSnippet#destroy
    intent: Delete a text snippet
    question: How do I delete a text snippet I no longer use?
  phrasing_ops: 5
  slug: clio-text-snippets-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'Timers are used to track time spent on billable work. They are used with hourly-billable [Time Entries](https://docs.developers.clio.com/clio-manage/api-reference/#tag/Activities). The Timer modal is '
  name: Clio Timers API
  phrasing_intents:
  - id: Timer#show
    intent: Get a time tracking timer
    question: How do I see the details of a time tracking timer?
  - id: Timer#destroy
    intent: Stop and delete a time tracking timer
    question: How do I stop a timer I started by mistake?
  - id: Timer#create
    intent: Start a time tracking timer
    question: How do I start a timer to track time on a matter?
  phrasing_ops: 3
  slug: clio-timers-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Trust Line Items API from Clio — 2 operation(s) for trust line items.
  name: Clio Trust Line Items API
  phrasing_intents:
  - id: TrustLineItem#index
    intent: List trust line items
    question: How do I list trust line items for a matter?
  - id: TrustLineItem#update
    intent: Update a trust line item
    question: How do I change the amount on a trust line item?
  phrasing_ops: 2
  slug: clio-trust-line-items-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Trust Requests API from Clio — 1 operation(s) for trust requests.
  name: Clio Trust Requests API
  phrasing_intents:
  - id: TrustRequest#create
    intent: Open a trust request
    question: How do I open a trust request for a client?
  phrasing_ops: 1
  slug: clio-trust-requests-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: A User is anyone with the ability to log in to Clio. This does not include Clio for Co-Counsel/Clio Connect users. [Support Link](https://help.clio.com/hc/en-us/articles/9200279456667-Account-Users-an
  name: Clio Users API
  phrasing_intents:
  - id: User#who_am_i
    intent: Get the current user's profile
    question: Which user is my API token signed in as?
  - id: User#index
    intent: List users
    question: Who are all the users in my Clio account?
  - id: User#show
    intent: Get a user's profile
    question: What are the details of a specific user?
  phrasing_ops: 3
  slug: clio-users-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: '[UTBMS codes](http://utbms.com/) standardize Time and Expense entries across the legal profession. Clio users can enter their Activities using UTBMS codes in order to provide electronic invoices. [Sup'
  name: Clio Utbms Codes API
  phrasing_intents:
  - id: UtbmsCode#index
    intent: List UTBMS codes
    question: What UTBMS codes are available for a given set?
  - id: UtbmsCode#show
    intent: Get a UTBMS code
    question: How do I look up one UTBMS code by its ID?
  phrasing_ops: 2
  slug: clio-utbms-codes-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: '[UTBMS codes](https://docs.developers.clio.com/clio-manage/api-reference/#tag/Utbms-Codes) are divided into code sets. Each set includes Activities relevant to a certain type of law (for example, liti'
  name: Clio Utbms Sets API
  phrasing_intents:
  - id: UtbmsSet#index
    intent: List UTBMS sets
    question: Which UTBMS sets have been created since a date?
  phrasing_ops: 1
  slug: clio-utbms-sets-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Webhooks are a way of detecting events in Clio without the need for polling. A webhook can be subscribed to a number of `events` on a model. Some events will be different depending on the chosen model
  name: Clio Webhooks API
  phrasing_intents:
  - id: Webhook#index
    intent: List webhooks
    question: Which webhooks have been created since a certain date?
  - id: Webhook#create
    intent: Create a webhook
    question: How do I register a webhook to be notified when a matter is updated?
  - id: Webhook#show
    intent: Get a webhook
    question: What URL and events does a specific webhook listen for?
  - id: Webhook#update
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: Webhook#destroy
    intent: Delete a webhook
    question: How do I stop a webhook from receiving notifications?
  phrasing_ops: 5
  slug: clio-webhooks-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Matter Protected Funds API from Clio — 2 operation(s) for matter protected funds.
  name: Clio Matter Protected Funds API
  phrasing_intents:
  - id: MatterProtectedFund#index
    intent: Get the protected funds for one matter
    question: How much money is held in protected funds for a single matter?
  - id: MatterProtectedFund#account_index
    intent: List protected funds across all matters
    question: What protected funds exist across every matter I have access to?
  phrasing_ops: 2
  slug: clio-matter-protected-funds-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Matter Transfers API from Clio — 2 operation(s) for matter transfers.
  name: Clio Matter Transfers API
  phrasing_intents:
  - id: MatterTransfer#create
    intent: Transfer a matter to another user
    question: How do I move a matter from one user to another?
  - id: MatterTransfer#show
    intent: Get a matter transfer
    question: What is the status of a matter transfer?
  - id: MatterTransfer#update
    intent: Update a matter transfer
    question: How do I update an existing matter transfer?
  phrasing_ops: 3
  slug: clio-matter-transfers-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: A rate table assignment links a Matter or Contact to a rate table category, so time logged against it is priced from that category's rates. This read-only endpoint lists the assignments for the Matter
  name: Clio Rate Table Assignments API
  phrasing_intents:
  - id: RateTableAssignment#index
    intent: List rate table assignments
    question: Which rate tables are assigned to matters or contacts?
  phrasing_ops: 1
  slug: clio-rate-table-assignments-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: A rate table category is a column in a rate table, such as a timekeeper level, holding the rates for the timekeepers assigned to it. These endpoints add a category to a rate table, rename or reorder o
  name: Clio Rate Table Categories API
  phrasing_intents:
  - id: RateTableCategory#create
    intent: Add a category to a rate table
    question: How do I add a new category to a rate table?
  - id: RateTableCategory#update
    intent: Rename or move a rate table category
    question: How do I rename a rate table category?
  - id: RateTableCategory#destroy
    intent: Remove a rate table category
    question: How do I delete a rate table category?
  phrasing_ops: 3
  slug: clio-rate-table-categories-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: A rate is what a timekeeper bills for one rate table category, from a date. This endpoint sets a timekeeper's rate in a category from today or a future date, one at a time or up to 200 at once with `X
  name: Clio Rate Table Rates API
  phrasing_intents:
  - id: RateTableRate#create
    intent: Set a timekeeper's rate in a rate table
    question: How do I set a lawyer's rate in a rate table for a future date?
  phrasing_ops: 1
  slug: clio-rate-table-rates-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: 'A timekeeper is a firm user who has rates on a rate table. These endpoints list the users on a rate table on a given date, add a user to a rate table, with a blank rate in every category from a given '
  name: Clio Rate Table Timekeepers API
  phrasing_intents:
  - id: RateTableTimekeeper#index
    intent: List the timekeepers on a rate table
    question: Which firm users have a rate on a rate table as of a given date?
  - id: RateTableTimekeeper#create
    intent: Add a user to a rate table
    question: How do I add a paralegal to my firm's rate table?
  - id: RateTableTimekeeper#destroy
    intent: Remove a timekeeper from a rate table
    question: How do I stop a timekeeper from being billed on a rate table?
  phrasing_ops: 3
  slug: clio-rate-table-timekeepers-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Rate tables let firms manage billing rates across multiple categories (levels) of timekeepers. A rate table has a single currency and a set of categories, each holding the rates for the timekeepers as
  name: Clio Rate Tables API
  phrasing_intents:
  - id: RateTable#archive
    intent: Archive a rate table
    question: How do I archive a rate table so matters and contacts fall back to their next rate source?
  - id: RateTable#unarchive
    intent: Unarchive a rate table
    question: Can I reactivate an archived rate table?
  - id: RateTable#index
    intent: List rate tables
    question: Which rate tables are visible to my user?
  - id: RateTable#create
    intent: Create a rate table
    question: How do I create a new rate table?
  - id: RateTable#show
    intent: Get a rate table
    question: What are the details of one rate table?
  - id: RateTable#update
    intent: Update a rate table
    question: How do I change an existing rate table?
  - id: RateTable#destroy
    intent: Delete a rate table
    question: How do I permanently delete a rate table?
  phrasing_ops: 7
  slug: clio-rate-tables-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Safe Custody Packet Locations API from Clio — 1 operation(s) for safe custody packet locations.
  name: Clio Safe Custody Packet Locations API
  phrasing_intents:
  - id: SafeCustodyPacketLocation#index
    intent: List safe custody packet locations
    question: Which offices hold our safe custody packets?
  - id: SafeCustodyPacketLocation#create
    intent: Create a safe custody packet location
    question: How do I add a new office as a packet location?
  phrasing_ops: 2
  slug: clio-safe-custody-packet-locations-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Safe Custody Packets API from Clio — 2 operation(s) for safe custody packets.
  name: Clio Safe Custody Packets API
  phrasing_intents:
  - id: SafeCustodyPacket#index
    intent: List safe custody packets
    question: Which safe custody packets are held on behalf of a client?
  - id: SafeCustodyPacket#create
    intent: Create a safe custody packet
    question: How do I create a safe custody packet for a client?
  - id: SafeCustodyPacket#show
    intent: Get a safe custody packet
    question: What are the details of one safe custody packet?
  - id: SafeCustodyPacket#update
    intent: Update a safe custody packet
    question: How do I update the details of a custody packet?
  phrasing_ops: 4
  slug: clio-safe-custody-packets-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: The Safe Custody Records API from Clio — 3 operation(s) for safe custody records.
  name: Clio Safe Custody Records API
  phrasing_intents:
  - id: SafeCustodyRecord#state_changes
    intent: Record a custody state change
    question: How do I move a record from held to removed?
  - id: SafeCustodyRecord#index
    intent: List safe custody records
    question: Which records are currently held in safe custody?
  - id: SafeCustodyRecord#create
    intent: Create a safe custody record
    question: How do I add a new record to safe custody?
  - id: SafeCustodyRecord#show
    intent: Get a safe custody record
    question: What is the custody state of a specific record?
  - id: SafeCustodyRecord#update
    intent: Update a safe custody record
    question: Can I change an existing custody record?
  phrasing_ops: 5
  slug: clio-safe-custody-records-api
- baseURL: https://app.clio.com/api/v4
  baseurl_source: declared
  description: Fixed Fee Categories are custom templates for fixed fee Activities. Each Fixed Fee Category holds a name and a default amount, so a firm can bill the same fixed fee consistently across Matters.
  name: Clio Fixed Fee Categories API
  slug: clio-fixed-fee-categories-api
artifact_total: 314
asyncapis:
- description: ''
  name: Clio Webhooks
  slug: clio-webhooks
collections:
- collection_type: open
  name: Clio API Documentation Activities API
  slug: open-clio-activities-api
- collection_type: open
  name: Clio API Documentation Activities Activity Descriptions API
  slug: open-clio-activity-descriptions-api
- collection_type: open
  name: Clio API Documentation Activities Activity Rates API
  slug: open-clio-activity-rates-api
- collection_type: open
  name: Clio API Documentation Activities Allocations API
  slug: open-clio-allocations-api
- collection_type: open
  name: Clio API Documentation Activities Bank Accounts API
  slug: open-clio-bank-accounts-api
- collection_type: open
  name: Clio API Documentation Activities Bank Transactions API
  slug: open-clio-bank-transactions-api
- collection_type: open
  name: Clio API Documentation Activities Bank Transfers API
  slug: open-clio-bank-transfers-api
- collection_type: open
  name: Clio API Documentation Activities Bill Themes API
  slug: open-clio-bill-themes-api
- collection_type: open
  name: Clio API Documentation Activities Billable Clients API
  slug: open-clio-billable-clients-api
- collection_type: open
  name: Clio API Documentation Activities Billable Matters API
  slug: open-clio-billable-matters-api
- collection_type: open
  name: Clio API Documentation Activities Billing Settings API
  slug: open-clio-billing-settings-api
- collection_type: open
  name: Clio API Documentation Activities Bills API
  slug: open-clio-bills-api
- collection_type: open
  name: Clio API Documentation Activities Calendar Entries API
  slug: open-clio-calendar-entries-api
- collection_type: open
  name: Clio API Documentation Activities Calendar Entry Event Types API
  slug: open-clio-calendar-entry-event-types-api
- collection_type: open
  name: Clio API Documentation Activities Calendar Visibilities API
  slug: open-clio-calendar-visibilities-api
- collection_type: open
  name: Clio API Documentation Activities Calendars API
  slug: open-clio-calendars-api
- collection_type: open
  name: Clio API Documentation Activities Civil Certificated Rates API
  slug: open-clio-civil-certificated-rates-api
- collection_type: open
  name: Clio API Documentation Activities Civil Controlled Rates API
  slug: open-clio-civil-controlled-rates-api
- collection_type: open
  name: Clio API Documentation Activities Clients API
  slug: open-clio-clients-api
- collection_type: open
  name: Clio API Documentation Activities Clio Payments Links API
  slug: open-clio-clio-payments-links-api
- collection_type: open
  name: Clio API Documentation Activities Clio Payments Payments API
  slug: open-clio-clio-payments-payments-api
- collection_type: open
  name: Clio API Documentation Activities Comments API
  slug: open-clio-comments-api
- collection_type: open
  name: Clio API Documentation Activities Communications API
  slug: open-clio-communications-api
- collection_type: open
  name: Clio API Documentation Activities Contacts API
  slug: open-clio-contacts-api
- collection_type: open
  name: Clio API Documentation Activities Conversation Messages API
  slug: open-clio-conversation-messages-api
- collection_type: open
  name: Clio API Documentation Activities Conversations API
  slug: open-clio-conversations-api
- collection_type: open
  name: Clio API Documentation Activities Credit Memos API
  slug: open-clio-credit-memos-api
- collection_type: open
  name: Clio API Documentation Activities Criminal Controlled Rates API
  slug: open-clio-criminal-controlled-rates-api
- collection_type: open
  name: Clio API Documentation Activities Currencies API
  slug: open-clio-currencies-api
- collection_type: open
  name: Clio API Documentation Activities Custom Actions API
  slug: open-clio-custom-actions-api
- collection_type: open
  name: Clio API Documentation Activities Custom Field Sets API
  slug: open-clio-custom-field-sets-api
- collection_type: open
  name: Clio API Documentation Activities Custom Fields API
  slug: open-clio-custom-fields-api
- collection_type: open
  name: Clio API Documentation Activities Damages API
  slug: open-clio-damages-api
- collection_type: open
  name: Clio API Documentation Activities Document Archives API
  slug: open-clio-document-archives-api
- collection_type: open
  name: Clio API Documentation Activities Document Automations API
  slug: open-clio-document-automations-api
- collection_type: open
  name: Clio API Documentation Activities Document Categories API
  slug: open-clio-document-categories-api
- collection_type: open
  name: Clio API Documentation Activities Document Templates API
  slug: open-clio-document-templates-api
- collection_type: open
  name: Clio API Documentation Activities Document Versions API
  slug: open-clio-document-versions-api
- collection_type: open
  name: Clio API Documentation Activities Documents API
  slug: open-clio-documents-api
- collection_type: open
  name: Clio API Documentation Activities Email Addresses API
  slug: open-clio-email-addresses-api
- collection_type: open
  name: Clio API Documentation Activities Event Metrics API
  slug: open-clio-event-metrics-api
- collection_type: open
  name: Clio API Documentation Activities Expense Categories API
  slug: open-clio-expense-categories-api
- collection_type: open
  name: Clio API Documentation Activities Folders API
  slug: open-clio-folders-api
- collection_type: open
  name: Clio API Documentation Activities Grant Funding Sources API
  slug: open-clio-grant-funding-sources-api
- collection_type: open
  name: Clio API Documentation Activities Grants API
  slug: open-clio-grants-api
- collection_type: open
  name: Clio API Documentation Activities Groups API
  slug: open-clio-groups-api
- collection_type: open
  name: Clio API Documentation Activities Interest Charges API
  slug: open-clio-interest-charges-api
- collection_type: open
  name: Clio API Documentation Activities Jurisdictions API
  slug: open-clio-jurisdictions-api
- collection_type: open
  name: Clio API Documentation Activities Jurisdictions To Triggers API
  slug: open-clio-jurisdictions-to-triggers-api
- collection_type: open
  name: Clio API Documentation Activities Line Items API
  slug: open-clio-line-items-api
- collection_type: open
  name: Clio API Documentation Activities Log Entries API
  slug: open-clio-log-entries-api
- collection_type: open
  name: Clio API Documentation Activities Matter Contacts API
  slug: open-clio-matter-contacts-api
- collection_type: open
  name: Clio API Documentation Activities Matter Dockets API
  slug: open-clio-matter-dockets-api
- collection_type: open
  name: Clio API Documentation Activities Matter Stages API
  slug: open-clio-matter-stages-api
- collection_type: open
  name: Clio API Documentation Activities Matters API
  slug: open-clio-matters-api
- collection_type: open
  name: Clio API Documentation Activities Medical Bills API
  slug: open-clio-medical-bills-api
- collection_type: open
  name: Clio API Documentation Activities Medical Records API
  slug: open-clio-medical-records-api
- collection_type: open
  name: Clio API Documentation Activities Medical Records Details API
  slug: open-clio-medical-records-details-api
- collection_type: open
  name: Clio API Documentation Activities My Events API
  slug: open-clio-my-events-api
- collection_type: open
  name: Clio API Documentation Activities Notes API
  slug: open-clio-notes-api
- collection_type: open
  name: Clio API Documentation Activities Outstanding Client Balances API
  slug: open-clio-outstanding-client-balances-api
- collection_type: open
  name: Clio API Documentation Activities Phone Numbers API
  slug: open-clio-phone-numbers-api
- collection_type: open
  name: Clio API Documentation Activities Practice Areas API
  slug: open-clio-practice-areas-api
- collection_type: open
  name: Clio API Documentation Activities Related Contacts API
  slug: open-clio-related-contacts-api
- collection_type: open
  name: Clio API Documentation Activities Relationships API
  slug: open-clio-relationships-api
- collection_type: open
  name: Clio API Documentation Activities Reminders API
  slug: open-clio-reminders-api
- collection_type: open
  name: Clio API Documentation Activities Report Presets API
  slug: open-clio-report-presets-api
- collection_type: open
  name: Clio API Documentation Activities Report Schedules API
  slug: open-clio-report-schedules-api
- collection_type: open
  name: Clio API Documentation Activities Reports API
  slug: open-clio-reports-api
- collection_type: open
  name: Clio API Documentation Activities Service Types API
  slug: open-clio-service-types-api
- collection_type: open
  name: Clio API Documentation Activities Task Template Lists API
  slug: open-clio-task-template-lists-api
- collection_type: open
  name: Clio API Documentation Activities Task Templates API
  slug: open-clio-task-templates-api
- collection_type: open
  name: Clio API Documentation Activities Task Types API
  slug: open-clio-task-types-api
- collection_type: open
  name: Clio API Documentation Activities Tasks API
  slug: open-clio-tasks-api
- collection_type: open
  name: Clio API Documentation Activities Tax Rate Configurations API
  slug: open-clio-tax-rate-configurations-api
- collection_type: open
  name: Clio API Documentation Activities Text Snippets API
  slug: open-clio-text-snippets-api
- collection_type: open
  name: Clio API Documentation Activities Timers API
  slug: open-clio-timers-api
- collection_type: open
  name: Clio API Documentation Activities Trust Line Items API
  slug: open-clio-trust-line-items-api
- collection_type: open
  name: Clio API Documentation Activities Trust Requests API
  slug: open-clio-trust-requests-api
- collection_type: open
  name: Clio API Documentation Activities Users API
  slug: open-clio-users-api
- collection_type: open
  name: Clio API Documentation Activities Utbms Codes API
  slug: open-clio-utbms-codes-api
- collection_type: open
  name: Clio API Documentation Activities Utbms Sets API
  slug: open-clio-utbms-sets-api
- collection_type: open
  name: Clio API Documentation Activities Webhooks API
  slug: open-clio-webhooks-api
- collection_type: open
  name: Clio API Documentation
  slug: open-clio
common:
- group: commercial
  href: https://artifacts.apis.io/clio/finops/clio-finops.yml
  title: ''
  type: FinOps
  url: finops/clio-finops.yml
- group: design
  href: https://artifacts.apis.io/clio/vocabulary/clio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clio/asyncapi/clio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clio/data-model/clio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clio/changelog/clio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clio-changelog.yml
- group: design
  href: https://artifacts.apis.io/clio/conventions/clio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clio-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clio.com/
- group: auth
  href: https://artifacts.apis.io/clio/security/clio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clio-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/clio/lifecycle/clio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clio/lifecycle/clio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clio/errors/clio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clio/conformance/clio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clio-conformance.yml
- group: other
  href: https://artifacts.apis.io/clio/overlays/clio-activities-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clio-activities-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/clio/well-known/clio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clio-security.txt
- group: auth
  href: https://artifacts.apis.io/clio/well-known/clio-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clio-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/clio/well-known/clio-ca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clio-ca-security.txt
- group: auth
  href: https://artifacts.apis.io/clio/well-known/clio-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clio-au-security.txt
- group: auth
  href: https://artifacts.apis.io/clio/well-known/clio-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clio-app-security.txt
- group: agent
  href: https://artifacts.apis.io/clio/well-known/clio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clio-well-known.yml
- group: other
  href: https://artifacts.apis.io/clio/hosts/clio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clio-hosts.yml
- group: build
  href: https://artifacts.apis.io/clio/integrations/clio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clio/vendors/clio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clio-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developers.clio.com/category/getting-started/
- group: operate
  href: https://artifacts.apis.io/clio/rate-limits/clio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clio/plans/clio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/clio/capabilities/clio-capability-edges.yml
  title: Clio Business Capability Map
  type: CapabilityMap
  url: capabilities/clio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clio/agentic-access/clio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clio/security/clio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clio/security/clio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clio/security/clio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clio---cloud-based-legal-technology
- group: company
  title: ''
  type: Website
  url: https://www.clio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developers.clio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clio.com/pricing/
- group: start
  title: ''
  type: Portal
  url: https://docs.developers.clio.com/
- group: docs
  title: ''
  type: Reference
  url: https://docs.developers.clio.com/api-docs/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.developers.clio.com/api-docs/authorization/
- group: start
  title: ''
  type: Login
  url: https://app.clio.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.clio.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.clio.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clio.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clio.com/terms/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/clio
- group: design
  href: https://artifacts.apis.io/clio/json-ld/clio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clio-context.jsonld
- group: design
  href: https://artifacts.apis.io/clio/rules/clio-rules.yml
  title: ''
  type: Spectral
  url: rules/clio-rules.yml
- group: other
  href: https://artifacts.apis.io/clio/privacy/clio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clio-privacy-policy.yml
created: '2026-05-11'
description: Clio is the Intelligent Legal Work Platform that connects the business and practice of law in one place, offering cloud‑based practice management, billing, trust accounting, document management, and AI‑driven tools to streamline intake, drafting, and decision‑making for law firms of all sizes. It serves over 400,000 legal professionals across 130 countries, providing integrations, secure data handling, and a 99.9% uptime guarantee.API is a REST/JSON API at app.clio.com/api/v4 that uses OAuth 2.0 (authorization code flow) for authentication and exposes the full data model behind Clio Manage, with regional endpoints for the U.S., Canada, EU/UK, and Australia. Webhooks deliver near real-time event notifications, and the Clio App Directory hosts certified third-party integrations.
finops:
- has_sources: true
  method: derived
  name: Clio Finops
  primary_unit: user
  service_category: ''
  slug: clio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clio.png
json_schemas:
- name: ActivityDescription_List
  property_count: 1
  slug: clio-activity-description-list
- name: ActivityDescription_Show
  property_count: 1
  slug: clio-activity-description-show
- name: Activity_List
  property_count: 1
  slug: clio-activity-list
- name: ActivityRate_List
  property_count: 1
  slug: clio-activity-rate-list
- name: ActivityRate_Show
  property_count: 1
  slug: clio-activity-rate-show
- name: Activity_Show
  property_count: 1
  slug: clio-activity-show
- name: Allocation_List
  property_count: 1
  slug: clio-allocation-list
- name: Allocation_Show
  property_count: 1
  slug: clio-allocation-show
- name: BankAccount_List
  property_count: 1
  slug: clio-bank-account-list
- name: BankAccount_Show
  property_count: 1
  slug: clio-bank-account-show
- name: BankTransaction_List
  property_count: 1
  slug: clio-bank-transaction-list
- name: BankTransaction_Show
  property_count: 1
  slug: clio-bank-transaction-show
- name: BankTransfer_Show
  property_count: 1
  slug: clio-bank-transfer-show
- name: Bill_List
  property_count: 1
  slug: clio-bill-list
- name: Bill_Show
  property_count: 1
  slug: clio-bill-show
- name: BillTheme_List
  property_count: 1
  slug: clio-bill-theme-list
- name: BillTheme_Show
  property_count: 1
  slug: clio-bill-theme-show
- name: BillableClient_List
  property_count: 1
  slug: clio-billable-client-list
- name: BillableMatter_List
  property_count: 1
  slug: clio-billable-matter-list
- name: BillableMatter_Show
  property_count: 1
  slug: clio-billable-matter-show
- name: BillingSetting_Show
  property_count: 1
  slug: clio-billing-setting-show
- name: CalendarEntryEventType
  property_count: 6
  slug: clio-calendar-entry-event-type
- name: CalendarEntry_List
  property_count: 1
  slug: clio-calendar-entry-list
- name: CalendarEntry_Show
  property_count: 1
  slug: clio-calendar-entry-show
- name: Calendar_List
  property_count: 1
  slug: clio-calendar-list
- name: Calendar_Show
  property_count: 1
  slug: clio-calendar-show
- name: CalendarVisibility_List
  property_count: 1
  slug: clio-calendar-visibility-list
- name: CalendarVisibility_Show
  property_count: 1
  slug: clio-calendar-visibility-show
- name: Client_Show
  property_count: 1
  slug: clio-client-show
- name: ClioPaymentsLink_List
  property_count: 1
  slug: clio-clio-payments-link-list
- name: ClioPaymentsLink_Show
  property_count: 1
  slug: clio-clio-payments-link-show
- name: ClioPaymentsPayment_List
  property_count: 1
  slug: clio-clio-payments-payment-list
- name: ClioPaymentsPayment_Show
  property_count: 1
  slug: clio-clio-payments-payment-show
- name: Comment_List
  property_count: 1
  slug: clio-comment-list
- name: Comment_Show
  property_count: 1
  slug: clio-comment-show
- name: Communication_List
  property_count: 1
  slug: clio-communication-list
- name: Communication_Show
  property_count: 1
  slug: clio-communication-show
- name: Contact_List
  property_count: 1
  slug: clio-contact-list
- name: Contact_Show
  property_count: 1
  slug: clio-contact-show
- name: Conversation_List
  property_count: 1
  slug: clio-conversation-list
- name: ConversationMessage_List
  property_count: 1
  slug: clio-conversation-message-list
- name: ConversationMessage_Show
  property_count: 1
  slug: clio-conversation-message-show
- name: Conversation_Show
  property_count: 1
  slug: clio-conversation-show
- name: CreditMemo_List
  property_count: 1
  slug: clio-credit-memo-list
- name: CreditMemo_Show
  property_count: 1
  slug: clio-credit-memo-show
- name: Currency_List
  property_count: 1
  slug: clio-currency-list
- name: CustomAction_List
  property_count: 1
  slug: clio-custom-action-list
- name: CustomAction_Show
  property_count: 1
  slug: clio-custom-action-show
- name: CustomField_List
  property_count: 1
  slug: clio-custom-field-list
- name: CustomFieldSet_List
  property_count: 1
  slug: clio-custom-field-set-list
- name: CustomFieldSet_Show
  property_count: 1
  slug: clio-custom-field-set-show
- name: CustomField_Show
  property_count: 1
  slug: clio-custom-field-show
- name: Damage_List
  property_count: 1
  slug: clio-damage-list
- name: Damage_Show
  property_count: 1
  slug: clio-damage-show
- name: DocumentArchive_Show
  property_count: 1
  slug: clio-document-archive-show
- name: DocumentAutomation_List
  property_count: 1
  slug: clio-document-automation-list
- name: DocumentAutomation_Show
  property_count: 1
  slug: clio-document-automation-show
- name: DocumentCategory_List
  property_count: 1
  slug: clio-document-category-list
- name: DocumentCategory_Show
  property_count: 1
  slug: clio-document-category-show
- name: Document_List
  property_count: 1
  slug: clio-document-list
- name: Document_Show
  property_count: 1
  slug: clio-document-show
- name: DocumentTemplate_List
  property_count: 1
  slug: clio-document-template-list
- name: DocumentTemplate_Show
  property_count: 1
  slug: clio-document-template-show
- name: DocumentVersion_List
  property_count: 1
  slug: clio-document-version-list
- name: EmailAddress_List
  property_count: 1
  slug: clio-email-address-list
- name: EventMetrics_Show
  property_count: 1
  slug: clio-event-metrics-show
- name: ExpenseCategory_List
  property_count: 1
  slug: clio-expense-category-list
- name: ExpenseCategory_Show
  property_count: 1
  slug: clio-expense-category-show
- name: Folder_List
  property_count: 1
  slug: clio-folder-list
- name: Folder_Show
  property_count: 1
  slug: clio-folder-show
- name: GrantFundingSource_List
  property_count: 1
  slug: clio-grant-funding-source-list
- name: GrantFundingSource_Show
  property_count: 1
  slug: clio-grant-funding-source-show
- name: Grant_List
  property_count: 1
  slug: clio-grant-list
- name: Grant_Show
  property_count: 1
  slug: clio-grant-show
- name: Group_List
  property_count: 1
  slug: clio-group-list
- name: Group_Show
  property_count: 1
  slug: clio-group-show
- name: InterestCharge_List
  property_count: 1
  slug: clio-interest-charge-list
- name: Item_List
  property_count: 1
  slug: clio-item-list
- name: Jurisdiction_List
  property_count: 1
  slug: clio-jurisdiction-list
- name: Jurisdiction_Show
  property_count: 1
  slug: clio-jurisdiction-show
- name: JurisdictionsToTrigger_List
  property_count: 1
  slug: clio-jurisdictions-to-trigger-list
- name: JurisdictionsToTrigger_Show
  property_count: 1
  slug: clio-jurisdictions-to-trigger-show
- name: LaukCivilCertificatedRate_List
  property_count: 1
  slug: clio-lauk-civil-certificated-rate-list
- name: LaukCivilControlledRate_List
  property_count: 1
  slug: clio-lauk-civil-controlled-rate-list
- name: LaukCriminalControlledRate_List
  property_count: 1
  slug: clio-lauk-criminal-controlled-rate-list
- name: LaukExpenseCategory_List
  property_count: 1
  slug: clio-lauk-expense-category-list
- name: LineItem_List
  property_count: 1
  slug: clio-line-item-list
- name: LineItem_Show
  property_count: 1
  slug: clio-line-item-show
- name: LogEntry_List
  property_count: 1
  slug: clio-log-entry-list
- name: MatterContacts_List
  property_count: 1
  slug: clio-matter-contacts-list
- name: MatterDocket_List
  property_count: 1
  slug: clio-matter-docket-list
- name: MatterDocket_Show
  property_count: 1
  slug: clio-matter-docket-show
- name: Matter_List
  property_count: 1
  slug: clio-matter-list
- name: Matter_Show
  property_count: 1
  slug: clio-matter-show
- name: MatterStage_List
  property_count: 1
  slug: clio-matter-stage-list
- name: MedicalBill_Show
  property_count: 1
  slug: clio-medical-bill-show
- name: MedicalRecord_Show
  property_count: 1
  slug: clio-medical-record-show
- name: MedicalRecordsRequest_List
  property_count: 1
  slug: clio-medical-records-request-list
- name: MedicalRecordsRequest_Show
  property_count: 1
  slug: clio-medical-records-request-show
- name: MyEvent_List
  property_count: 1
  slug: clio-my-event-list
- name: MyEvent_Show
  property_count: 1
  slug: clio-my-event-show
- name: Note_List
  property_count: 1
  slug: clio-note-list
- name: Note_Show
  property_count: 1
  slug: clio-note-show
- name: OutstandingClientBalance_List
  property_count: 1
  slug: clio-outstanding-client-balance-list
- name: PhoneNumber_List
  property_count: 1
  slug: clio-phone-number-list
- name: PracticeArea_List
  property_count: 1
  slug: clio-practice-area-list
- name: PracticeArea_Show
  property_count: 1
  slug: clio-practice-area-show
- name: RelatedContacts_List
  property_count: 1
  slug: clio-related-contacts-list
- name: Relationship_List
  property_count: 1
  slug: clio-relationship-list
- name: Relationship_Show
  property_count: 1
  slug: clio-relationship-show
- name: Reminder_List
  property_count: 1
  slug: clio-reminder-list
- name: Reminder_Show
  property_count: 1
  slug: clio-reminder-show
- name: Report_List
  property_count: 1
  slug: clio-report-list
- name: ReportPreset_List
  property_count: 1
  slug: clio-report-preset-list
- name: ReportPreset_Show
  property_count: 1
  slug: clio-report-preset-show
- name: ReportSchedule_List
  property_count: 1
  slug: clio-report-schedule-list
- name: ReportSchedule_Show
  property_count: 1
  slug: clio-report-schedule-show
- name: Report_Show
  property_count: 1
  slug: clio-report-show
- name: ServiceType_List
  property_count: 1
  slug: clio-service-type-list
- name: ServiceType_Show
  property_count: 1
  slug: clio-service-type-show
jsonld:
- class_count: 0
  name: Clio Context
  property_count: 9
  slug: clio-context
layout: provider
modified: '2026-09-16'
name: Clio
nav: Providers
network: true
overview: 'Clio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 97 APIs, including Activities API, Activity Descriptions API, Activity Rates API, and 94 more. Tagged areas include Billing, Calendaring, Document Management, Law Firms, and Legal.


  The Clio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clio''s developer surface includes changelog, getting-started guide, documentation, pricing, developer portal, authentication, support, and 41 more developer resources.'
plans:
- name: Clio Plans Pricing
  plan_count: 4
  slug: clio-plans-pricing
- name: Clio Price Estimates
  plan_count: 0
  slug: clio-price-estimates
random_paper: 23
rate_limits:
- limit_count: 1
  name: Clio Rate Limits
  slug: clio-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Clio API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: clio-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.48
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 52.9
    discoverability: 67.9
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.7
      total: 94
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clio/clio-2026-06-20T174526.png
security:
- kind: domain-security
  name: Clio Domain Security
  slug: clio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Clio Vulnerability Disclosure
  slug: clio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Clio Trust Center
  slug: clio-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: clio-bank-accounts-create-and-retrieve
  slug: clio-bank-accounts-create-and-retrieve
  url: https://artifacts.apis.io/clio/skills/clio-bank-accounts-create-and-retrieve.md
- name: clio-create-and-retrieve-payment-link
  slug: clio-create-and-retrieve-payment-link
  url: https://artifacts.apis.io/clio/skills/clio-create-and-retrieve-payment-link.md
slug: clio
tags:
- Billing
- Calendaring
- Document Management
- Law Firms
- Legal
- Matter Management
- OAuth
- Practice Management
- Time Tracking
- Trust Accounting
- Canada
- Authentication
website: https://www.clio.com/
---
