---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Microsoft Exchange Agentic Access
  operation_count: 86
  slug: microsoft-exchange-agentic-access
  summary_line: 86 operations · 48 acting
api_count: 6
apis:
- description: Legacy SOAP-based API for Exchange Server providing comprehensive access to mailbox data and operations. Planned for deprecation in Exchange Online in October 2026, with Microsoft Graph recommended fo
  name: Exchange Web Services (EWS)
  slug: exchange-web-services-ews
- description: PowerShell module for managing Exchange Online through REST-based cmdlets. Provides the complete Exchange management surface for administrative tasks including mailbox management, mail flow rules, and
  name: Exchange Online PowerShell API
  slug: exchange-online-powershell-api
- description: Service that enables client applications to automatically configure themselves for Exchange connectivity using minimal user input. Supports SOAP and POX protocols for discovering EWS endpoint URLs and
  name: Exchange Autodiscover API
  slug: exchange-autodiscover-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: View accepted domains and their configurations
  name: Microsoft Exchange Accepted Domains API
  phrasing_intents:
  - id: getAcceptedDomains
    intent: List accepted domains
    question: Which domains has my organization accepted for email?
  phrasing_ops: 1
  slug: microsoft-exchange-accepted-domains-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing message attachments
  name: Microsoft Exchange Attachments API
  phrasing_intents:
  - id: listMessageAttachments
    intent: List attachments on an email message
    question: Which files are attached to a particular email in my inbox?
  - id: addMessageAttachment
    intent: Attach a file or item to an email
    question: How do I attach a file to an email in Exchange Online?
  phrasing_ops: 2
  slug: microsoft-exchange-attachments-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing calendars
  name: Microsoft Exchange Calendars API
  phrasing_intents:
  - id: listCalendars
    intent: List the user's calendars
    question: Which calendars does the signed-in user have?
  - id: createCalendar
    intent: Create a calendar
    question: How do I create a new calendar for a team?
  - id: getCalendar
    intent: Get a calendar
    question: What color and owner does a particular calendar have?
  - id: updateCalendar
    intent: Update a calendar
    question: Can I change the color or default meeting provider of an existing calendar?
  - id: deleteCalendar
    intent: Delete a calendar
    question: How do I delete a calendar I no longer use?
  - id: listCalendarEvents
    intent: List events in a calendar
    question: What events are scheduled in a given calendar?
  - id: createEventInCalendar
    intent: Create an event in a calendar
    question: How do I schedule a meeting in a specific calendar?
  phrasing_ops: 7
  slug: microsoft-exchange-calendars-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing contact folders
  name: Microsoft Exchange Contact Folders API
  phrasing_intents:
  - id: listContactFolders
    intent: List the contact folders in my default contacts folder
    question: What contact folders are in my default contacts folder?
  - id: createContactFolder
    intent: Create a contact folder
    question: How do I create a folder to organize my contacts?
  - id: getContactFolder
    intent: Get a contact folder
    question: What are the details of one contact folder?
  - id: updateContactFolder
    intent: Update a contact folder
    question: Can I rename an existing contact folder?
  - id: deleteContactFolder
    intent: Delete a contact folder
    question: How do I delete a contact folder?
  - id: listContactsInFolder
    intent: List contacts in a contact folder
    question: Who are the contacts in a particular folder?
  - id: createContactInFolder
    intent: Add a contact to a contact folder
    question: How do I add a new person to a contact folder?
  - id: listContactChildFolders
    intent: List child folders of a contact folder
    question: What subfolders sit under a contact folder?
  phrasing_ops: 9
  slug: microsoft-exchange-contact-folders-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing personal contacts
  name: Microsoft Exchange Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List all personal contacts
    question: How do I see every contact in my Outlook address book?
  - id: createContact
    intent: Add a personal contact
    question: How do I add a new person to my Outlook contacts?
  - id: getContact
    intent: Get a personal contact
    question: How do I look up one contact by ID?
  - id: updateContact
    intent: Update a personal contact
    question: How do I change an existing contact's phone number?
  - id: deleteContact
    intent: Delete a personal contact
    question: How do I remove a contact from my address book?
  - id: getContactDelta
    intent: Get changed contacts since a token
    question: How do I sync only the contacts that changed since my last sync?
  - id: listContactsInFolder
    intent: List contacts in a contact folder
    question: How do I see the contacts inside one of my contact folders?
  - id: createContactInFolder
    intent: Add a contact to a contact folder
    question: How do I put a new contact into a specific contact folder?
  phrasing_ops: 8
  slug: microsoft-exchange-contacts-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Retrieve distribution group and dynamic distribution group membership
  name: Microsoft Exchange Distribution Groups API
  phrasing_intents:
  - id: getDistributionGroupMembers
    intent: Get the members of a static distribution group
    question: Who are the members of a static distribution group?
  - id: getDynamicDistributionGroupMembers
    intent: Get the members of a dynamic distribution group
    question: How do I see who a dynamic distribution group includes?
  phrasing_ops: 2
  slug: microsoft-exchange-distribution-groups-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing calendar events
  name: Microsoft Exchange Events API
  phrasing_intents:
  - id: listEvents
    intent: List my calendar events
    question: What meetings are on my calendar today?
  - id: createEvent
    intent: Create a calendar event
    question: How do I schedule a meeting in my calendar?
  - id: getEvent
    intent: Get a calendar event
    question: What are the details of one event?
  - id: updateEvent
    intent: Update a calendar event
    question: Can I change the time or location of an existing event?
  - id: deleteEvent
    intent: Delete a calendar event
    question: How do I remove an event from my calendar?
  - id: acceptEvent
    intent: Accept a meeting invitation
    question: How do I accept an invitation to a meeting?
  - id: tentativelyAcceptEvent
    intent: Tentatively accept a meeting
    question: Can I tentatively accept a meeting invitation?
  - id: declineEvent
    intent: Decline a meeting invitation
    question: How do I decline an invitation to a meeting?
  phrasing_ops: 16
  slug: microsoft-exchange-events-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing mail folders
  name: Microsoft Exchange Mail Folders API
  phrasing_intents:
  - id: listMailFolders
    intent: List mail folders in the mailbox
    question: What mail folders exist in my mailbox?
  - id: createMailFolder
    intent: Create a mail folder
    question: How do I create a new folder in my mailbox?
  - id: getMailFolder
    intent: Get a mail folder
    question: What are the properties of a mail folder?
  - id: updateMailFolder
    intent: Rename or hide a mail folder
    question: Can I rename an existing mail folder?
  - id: deleteMailFolder
    intent: Move a mail folder to Deleted Items
    question: How do I delete a mail folder?
  - id: listMailFolderMessages
    intent: List messages in a mail folder
    question: What messages are in a particular folder?
  - id: createMessageInFolder
    intent: Create a message in a mail folder
    question: How do I create a new email in a folder?
  - id: listChildFolders
    intent: List child folders of a folder
    question: What folders sit under a given folder?
  phrasing_ops: 11
  slug: microsoft-exchange-mail-folders-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for discovering mailbox structure and content
  name: Microsoft Exchange Mailbox Discovery API
  phrasing_intents:
  - id: listMailboxes
    intent: Discover a user's mailboxes
    question: Which mailboxes belong to a user, including the archive?
  - id: listMailboxFolders
    intent: List folders in a mailbox
    question: What folders exist in a user's mailbox for import or export?
  phrasing_ops: 2
  slug: microsoft-exchange-mailbox-discovery-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for exporting content from mailboxes
  name: Microsoft Exchange Mailbox Export API
  phrasing_intents:
  - id: listMailboxFolderItems
    intent: List items in a mailbox folder
    question: How do I list the emails in a user's mailbox folder for export?
  - id: exportMailboxItemContent
    intent: Export a mailbox item as MIME
    question: How do I export one email from a mailbox with all its headers and attachments?
  phrasing_ops: 2
  slug: microsoft-exchange-mailbox-export-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: View and manage mailbox folder permissions
  name: Microsoft Exchange Mailbox Folder Permissions API
  phrasing_intents:
  - id: manageMailboxFolderPermission
    intent: View and manage mailbox folder permissions
    question: How do I grant someone permission to read a shared mailbox folder?
  phrasing_ops: 1
  slug: microsoft-exchange-mailbox-folder-permissions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for importing content into mailboxes
  name: Microsoft Exchange Mailbox Import API
  phrasing_intents:
  - id: importMailboxItem
    intent: Import a full-fidelity item into a mailbox folder
    question: How do I import a MIME message into a mailbox folder preserving all metadata?
  phrasing_ops: 1
  slug: microsoft-exchange-mailbox-import-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: View and update mailbox properties and delegation
  name: Microsoft Exchange Mailboxes API
  phrasing_intents:
  - id: manageMailbox
    intent: View or update a mailbox's delegation
    question: How do I give a delegate permission to send on behalf of a mailbox?
  phrasing_ops: 1
  slug: microsoft-exchange-mailboxes-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for managing email messages
  name: Microsoft Exchange Messages API
  phrasing_intents:
  - id: listMessages
    intent: List all messages in my mailbox
    question: How do I see every email in my mailbox, including Deleted Items?
  - id: createDraftMessage
    intent: Create a draft email
    question: How do I start writing a new email but not send it yet?
  - id: getMessage
    intent: Get an email message
    question: How do I read a single email by its ID?
  - id: updateMessage
    intent: Edit a draft email
    question: Can I change the subject or body of an email I haven't sent yet?
  - id: deleteMessage
    intent: Delete an email
    question: How do I delete an email from my mailbox?
  - id: sendDraftMessage
    intent: Send a draft email
    question: How do I send an email draft I created earlier?
  - id: replyToMessage
    intent: Reply to an email
    question: How do I reply to the sender of an email?
  - id: replyAllToMessage
    intent: Reply to everyone on an email
    question: How do I reply to all recipients of an email?
  phrasing_ops: 17
  slug: microsoft-exchange-messages-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Retrieve organization-level Exchange configuration
  name: Microsoft Exchange Organization Configuration API
  phrasing_intents:
  - id: getOrganizationConfig
    intent: Get organization MailTips and limits
    question: What is my organization's maximum send size?
  phrasing_ops: 1
  slug: microsoft-exchange-organization-configuration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for retrieving relevant people
  name: Microsoft Exchange People API
  phrasing_intents:
  - id: listPeople
    intent: List people relevant to me
    question: Who are the people most relevant to me right now?
  - id: listUserPeople
    intent: List people relevant to another user
    question: Who are the people most relevant to a colleague?
  phrasing_ops: 2
  slug: microsoft-exchange-people-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Operations for scheduling and free/busy information
  name: Microsoft Exchange Scheduling API
  phrasing_intents:
  - id: listCalendarView
    intent: List calendar events in a time range
    question: What events are on my calendar between two dates?
  - id: getSchedule
    intent: Get free/busy schedules for people
    question: Can I check when a group of people are free for a meeting?
  - id: findMeetingTimes
    intent: Find meeting times and locations
    question: Can the scheduler suggest meeting times that work for everyone?
  phrasing_ops: 3
  slug: microsoft-exchange-scheduling-api
arazzos:
- description: Find a message that has attachments, read it, and list its attachments.
  name: Microsoft Exchange Audit Message Attachments
  slug: microsoft-exchange-audit-message-attachments-workflow
- description: Read Exchange organization configuration, then list accepted domains.
  name: Microsoft Exchange Audit Organization and Domains
  slug: microsoft-exchange-audit-org-and-domains-workflow
- description: Create a draft message, add a file attachment to it, then send the draft.
  name: Microsoft Exchange Compose, Attach, and Send Mail
  slug: microsoft-exchange-compose-attach-send-mail-workflow
- description: Discover a user's mailbox, drill into its folders, and list folder items.
  name: Microsoft Exchange Discover Mailbox Content
  slug: microsoft-exchange-discover-mailbox-content-workflow
- description: Suggest meeting times for attendees, then book the top suggestion.
  name: Microsoft Exchange Find Times and Book a Meeting
  slug: microsoft-exchange-find-times-and-book-meeting-workflow
- description: Read current folder permissions, then add a permission for a user.
  name: Microsoft Exchange Grant a Mailbox Folder Permission
  slug: microsoft-exchange-grant-folder-permission-workflow
- description: Read a mailbox's properties, then grant Send on Behalf delegation.
  name: Microsoft Exchange Inspect and Delegate a Mailbox
  slug: microsoft-exchange-inspect-and-delegate-mailbox-workflow
- description: Pick a source item, export its full MIME content, and import it elsewhere.
  name: Microsoft Exchange Migrate a Mailbox Item
  slug: microsoft-exchange-migrate-mailbox-item-workflow
- description: Create a contact folder, add a contact to it, and read the contact back.
  name: Microsoft Exchange Organize a Contacts Folder
  slug: microsoft-exchange-organize-contacts-folder-workflow
- description: Create a mail folder, confirm it, and create a message inside it.
  name: Microsoft Exchange Organize a Folder and File a Message
  slug: microsoft-exchange-organize-folder-and-file-message-workflow
- description: Create a forward draft, edit its body, and send it to new recipients.
  name: Microsoft Exchange Prepare and Send a Forward
  slug: microsoft-exchange-prepare-and-send-forward-workflow
- description: Create a new calendar, add an event to it, and read the event back.
  name: Microsoft Exchange Provision a Calendar and Add an Event
  slug: microsoft-exchange-provision-calendar-and-add-event-workflow
- description: Find the newest message from a given sender, read it, and send a reply.
  name: Microsoft Exchange Reply to Latest Message from a Sender
  slug: microsoft-exchange-reply-to-latest-from-sender-workflow
- description: List upcoming events, read the next one, and accept the invitation.
  name: Microsoft Exchange Review and Respond to an Invite
  slug: microsoft-exchange-review-and-respond-to-invite-workflow
- description: Create a calendar event, confirm it, then attach a file to it.
  name: Microsoft Exchange Schedule an Event with an Attachment
  slug: microsoft-exchange-schedule-event-with-attachment-workflow
- description: Find the newest unread inbox message, read it, mark it read, and file it.
  name: Microsoft Exchange Triage and Move a Message
  slug: microsoft-exchange-triage-and-move-message-workflow
- description: Find a contact by email and update it if it exists, otherwise create it.
  name: Microsoft Exchange Upsert a Contact
  slug: microsoft-exchange-upsert-contact-workflow
artifact_total: 155
collections:
- collection_type: postman
  name: Microsoft Exchange Exchange Online Admin API
  slug: postman-microsoft-exchange-admin-api
- collection_type: postman
  name: Microsoft Exchange Microsoft Graph Calendar API
  slug: postman-microsoft-exchange-graph-calendar
- collection_type: postman
  name: Microsoft Exchange Microsoft Graph Contacts API
  slug: postman-microsoft-exchange-graph-contacts
- collection_type: postman
  name: Microsoft Exchange Microsoft Graph Mailbox Import Export API
  slug: postman-microsoft-exchange-graph-import-export
- collection_type: postman
  name: Microsoft Exchange Microsoft Graph Mail API
  slug: postman-microsoft-exchange-graph-mail
- collection_type: postman
  name: Microsoft Exchange Microsoft Graph People API
  slug: postman-microsoft-exchange-graph-people
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains API
  slug: open-microsoft-exchange-accepted-domains-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin API
  slug: open-microsoft-exchange-admin-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Attachments API
  slug: open-microsoft-exchange-attachments-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Calendars API
  slug: open-microsoft-exchange-calendars-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Contact Folders API
  slug: open-microsoft-exchange-contact-folders-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Contacts API
  slug: open-microsoft-exchange-contacts-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Distribution Groups API
  slug: open-microsoft-exchange-distribution-groups-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Events API
  slug: open-microsoft-exchange-events-api
- collection_type: open
  name: Microsoft Exchange Microsoft Graph Calendar API
  slug: open-microsoft-exchange-graph-calendar
- collection_type: open
  name: Microsoft Exchange Microsoft Graph Contacts API
  slug: open-microsoft-exchange-graph-contacts
- collection_type: open
  name: Microsoft Exchange Microsoft Graph Mailbox Import Export API
  slug: open-microsoft-exchange-graph-import-export
- collection_type: open
  name: Microsoft Exchange Microsoft Graph Mail API
  slug: open-microsoft-exchange-graph-mail
- collection_type: open
  name: Microsoft Exchange Microsoft Graph People API
  slug: open-microsoft-exchange-graph-people
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Mail Folders API
  slug: open-microsoft-exchange-mail-folders-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Mailbox Discovery API
  slug: open-microsoft-exchange-mailbox-discovery-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Mailbox Export API
  slug: open-microsoft-exchange-mailbox-export-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Mailbox Folder Permissions API
  slug: open-microsoft-exchange-mailbox-folder-permissions-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Mailbox Import API
  slug: open-microsoft-exchange-mailbox-import-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Mailboxes API
  slug: open-microsoft-exchange-mailboxes-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Messages API
  slug: open-microsoft-exchange-messages-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Organization Configuration API
  slug: open-microsoft-exchange-organization-configuration-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains People API
  slug: open-microsoft-exchange-people-api
- collection_type: open
  name: Microsoft Exchange Exchange Online Admin Accepted Domains Scheduling API
  slug: open-microsoft-exchange-scheduling-api
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/rules/microsoft-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/rules/microsoft-exchange-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-exchange-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/json-ld/microsoft-exchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-exchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/vocabulary/microsoft-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-exchange-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-exchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/microsoft-exchange/mcp/microsoft-exchange-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-exchange-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-exchange/mcp/microsoft-exchange-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-exchange-mcp.yml
- group: other
  href: https://artifacts.apis.io/microsoft-exchange/hosts/microsoft-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-exchange/vendors/microsoft-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-exchange-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: commercial
  href: https://artifacts.apis.io/microsoft-exchange/plans/microsoft-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-exchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-exchange/rate-limits/microsoft-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-exchange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-exchange/finops/microsoft-exchange-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-exchange-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-exchange/overlays/microsoft-exchange-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-exchange-admin-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-exchange/agentic-access/microsoft-exchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-exchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-exchange/security/microsoft-exchange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-exchange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-exchange/security/microsoft-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-exchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-exchange/authentication/microsoft-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-exchange-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-exchange/scopes/microsoft-exchange-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-exchange-scopes.yml
- group: build
  href: https://artifacts.apis.io/microsoft-exchange/packages/microsoft-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-exchange-packages.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-exchange/well-known/microsoft-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-exchange-well-known.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-exchange/well-known/microsoft-exchange-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-exchange-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-exchange/mcp/microsoft-exchange-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/microsoft-exchange-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-exchange/llms/microsoft-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-exchange-llms.txt
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/conformance/microsoft-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-exchange-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/errors/microsoft-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/lifecycle/microsoft-exchange-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-exchange-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/conventions/microsoft-exchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-exchange-conventions.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-exchange/changelog/microsoft-exchange-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-exchange-changelog.yml
- group: build
  href: https://artifacts.apis.io/microsoft-exchange/cli/microsoft-exchange-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-exchange-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/data-model/microsoft-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-exchange-data-model.yml
- group: start
  href: https://artifacts.apis.io/microsoft-exchange/sandbox/microsoft-exchange-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-exchange-sandbox.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-exchange/overview
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-audit-message-attachments-workflow.yml
  title: Microsoft Exchange Audit Message Attachments
  type: Arazzo
  url: arazzo/microsoft-exchange-audit-message-attachments-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-audit-org-and-domains-workflow.yml
  title: Microsoft Exchange Audit Organization and Domains
  type: Arazzo
  url: arazzo/microsoft-exchange-audit-org-and-domains-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-compose-attach-send-mail-workflow.yml
  title: Microsoft Exchange Compose, Attach, and Send Mail
  type: Arazzo
  url: arazzo/microsoft-exchange-compose-attach-send-mail-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-discover-mailbox-content-workflow.yml
  title: Microsoft Exchange Discover Mailbox Content
  type: Arazzo
  url: arazzo/microsoft-exchange-discover-mailbox-content-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-find-times-and-book-meeting-workflow.yml
  title: Microsoft Exchange Find Times and Book a Meeting
  type: Arazzo
  url: arazzo/microsoft-exchange-find-times-and-book-meeting-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-grant-folder-permission-workflow.yml
  title: Microsoft Exchange Grant a Mailbox Folder Permission
  type: Arazzo
  url: arazzo/microsoft-exchange-grant-folder-permission-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-inspect-and-delegate-mailbox-workflow.yml
  title: Microsoft Exchange Inspect and Delegate a Mailbox
  type: Arazzo
  url: arazzo/microsoft-exchange-inspect-and-delegate-mailbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-migrate-mailbox-item-workflow.yml
  title: Microsoft Exchange Migrate a Mailbox Item
  type: Arazzo
  url: arazzo/microsoft-exchange-migrate-mailbox-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-organize-contacts-folder-workflow.yml
  title: Microsoft Exchange Organize a Contacts Folder
  type: Arazzo
  url: arazzo/microsoft-exchange-organize-contacts-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-organize-folder-and-file-message-workflow.yml
  title: Microsoft Exchange Organize a Folder and File a Message
  type: Arazzo
  url: arazzo/microsoft-exchange-organize-folder-and-file-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-prepare-and-send-forward-workflow.yml
  title: Microsoft Exchange Prepare and Send a Forward
  type: Arazzo
  url: arazzo/microsoft-exchange-prepare-and-send-forward-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-provision-calendar-and-add-event-workflow.yml
  title: Microsoft Exchange Provision a Calendar and Add an Event
  type: Arazzo
  url: arazzo/microsoft-exchange-provision-calendar-and-add-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-reply-to-latest-from-sender-workflow.yml
  title: Microsoft Exchange Reply to Latest Message from a Sender
  type: Arazzo
  url: arazzo/microsoft-exchange-reply-to-latest-from-sender-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-review-and-respond-to-invite-workflow.yml
  title: Microsoft Exchange Review and Respond to an Invite
  type: Arazzo
  url: arazzo/microsoft-exchange-review-and-respond-to-invite-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-schedule-event-with-attachment-workflow.yml
  title: Microsoft Exchange Schedule an Event with an Attachment
  type: Arazzo
  url: arazzo/microsoft-exchange-schedule-event-with-attachment-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-triage-and-move-message-workflow.yml
  title: Microsoft Exchange Triage and Move a Message
  type: Arazzo
  url: arazzo/microsoft-exchange-triage-and-move-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/arazzo/microsoft-exchange-upsert-contact-workflow.yml
  title: Microsoft Exchange Upsert a Contact
  type: Arazzo
  url: arazzo/microsoft-exchange-upsert-contact-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/graph
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/exchange/client-developer/exchange-server-development
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.microsoft.com/en-us/graph/quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/microsoft365dev/tag/exchange/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.office365.com/
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us/office
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficeDev
- group: operate
  title: ''
  type: Community
  url: https://techcommunity.microsoft.com/category/exchange
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-365/exchange/email
- group: start
  title: ''
  type: Login
  url: https://admin.exchange.microsoft.com
- group: start
  title: ''
  type: Signup
  url: https://signup.azure.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/microsoft-365/exchange/compare-microsoft-exchange-online-plans
- group: other
  title: ''
  type: Graph Explorer
  url: https://developer.microsoft.com/en-us/graph/graph-explorer
- group: design
  href: https://artifacts.apis.io/microsoft-exchange/json-ld/microsoft-exchange-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/microsoft-exchange-context.jsonld
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/json-schema/microsoft-exchange-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-exchange-message-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/json-schema/microsoft-exchange-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-exchange-event-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/json-schema/microsoft-exchange-contact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-exchange-contact-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/json-schema/microsoft-exchange-calendar-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-exchange-calendar-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/json-schema/microsoft-exchange-mail-folder-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-exchange-mail-folder-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/json-schema/microsoft-exchange-person-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-exchange-person-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-exchange/terms/microsoft-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-exchange/privacy/microsoft-exchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-exchange-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-exchange/eligibility/microsoft-exchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-exchange-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-exchange/ai-preferences/microsoft-exchange-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-exchange-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-exchange/data-license/microsoft-exchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-exchange-data-license.yml
created: '2024-01-01'
description: A comprehensive API collection for Microsoft Exchange Server and Exchange Online, providing programmatic access to email, calendars, contacts, and other mailbox resources through Microsoft Graph, EWS, PowerShell, Autodiscover, and the Exchange Online Admin API.
finops:
- has_sources: true
  method: generated
  name: Microsoft Exchange Finops
  primary_unit: ''
  service_category: Email and Collaboration
  slug: microsoft-exchange-finops
  template: false
image: https://learn.microsoft.com/en-us/media/logos/logo-ms-social.png
json_schemas:
- name: AdminApiResponse
  property_count: 3
  slug: microsoft-exchange-admin-api-response
- name: AdminApiResponse
  property_count: 3
  slug: microsoft-exchange-adminapiresponse
- name: AttachmentCollectionResponse
  property_count: 2
  slug: microsoft-exchange-attachment-collection-response
- name: Attachment
  property_count: 8
  slug: microsoft-exchange-attachment
- name: AttachmentCollectionResponse
  property_count: 2
  slug: microsoft-exchange-attachmentcollectionresponse
- name: AttendeeBase
  property_count: 2
  slug: microsoft-exchange-attendee-base
- name: Attendee
  property_count: 4
  slug: microsoft-exchange-attendee
- name: AttendeeBase
  property_count: 2
  slug: microsoft-exchange-attendeebase
- name: CalendarCollectionResponse
  property_count: 3
  slug: microsoft-exchange-calendar-collection-response
- name: Microsoft Exchange Calendar
  property_count: 14
  slug: microsoft-exchange-calendar
- name: CalendarCollectionResponse
  property_count: 3
  slug: microsoft-exchange-calendarcollectionresponse
- name: ContactCollectionResponse
  property_count: 3
  slug: microsoft-exchange-contact-collection-response
- name: ContactDeltaResponse
  property_count: 4
  slug: microsoft-exchange-contact-delta-response
- name: ContactFolderCollectionResponse
  property_count: 3
  slug: microsoft-exchange-contact-folder-collection-response
- name: ContactFolder
  property_count: 3
  slug: microsoft-exchange-contact-folder
- name: Microsoft Exchange Contact
  property_count: 38
  slug: microsoft-exchange-contact
- name: ContactCollectionResponse
  property_count: 3
  slug: microsoft-exchange-contactcollectionresponse
- name: ContactDeltaResponse
  property_count: 4
  slug: microsoft-exchange-contactdeltaresponse
- name: ContactFolder
  property_count: 3
  slug: microsoft-exchange-contactfolder
- name: ContactFolderCollectionResponse
  property_count: 3
  slug: microsoft-exchange-contactfoldercollectionresponse
- name: DateTimeTimeZone
  property_count: 2
  slug: microsoft-exchange-date-time-time-zone
- name: DateTimeTimeZone
  property_count: 2
  slug: microsoft-exchange-datetimetimezone
- name: EmailAddress
  property_count: 2
  slug: microsoft-exchange-emailaddress
- name: EventCollectionResponse
  property_count: 3
  slug: microsoft-exchange-event-collection-response
- name: Microsoft Exchange Calendar Event
  property_count: 40
  slug: microsoft-exchange-event
- name: EventCollectionResponse
  property_count: 3
  slug: microsoft-exchange-eventcollectionresponse
- name: FollowupFlag
  property_count: 4
  slug: microsoft-exchange-followupflag
- name: InternetMessageHeader
  property_count: 2
  slug: microsoft-exchange-internetmessageheader
- name: ItemBody
  property_count: 2
  slug: microsoft-exchange-itembody
- name: LocationConstraint
  property_count: 3
  slug: microsoft-exchange-location-constraint
- name: Location
  property_count: 8
  slug: microsoft-exchange-location
- name: LocationConstraint
  property_count: 3
  slug: microsoft-exchange-locationconstraint
- name: LocationConstraintItem
  property_count: 3
  slug: microsoft-exchange-locationconstraintitem
- name: MailFolderCollectionResponse
  property_count: 3
  slug: microsoft-exchange-mail-folder-collection-response
- name: Microsoft Exchange Mail Folder
  property_count: 7
  slug: microsoft-exchange-mail-folder
- name: MailboxFolder
  property_count: 7
  slug: microsoft-exchange-mailbox-folder
- name: MailboxItem
  property_count: 8
  slug: microsoft-exchange-mailbox-item
- name: Mailbox
  property_count: 6
  slug: microsoft-exchange-mailbox
- name: MailboxFolder
  property_count: 7
  slug: microsoft-exchange-mailboxfolder
- name: MailboxItem
  property_count: 8
  slug: microsoft-exchange-mailboxitem
- name: MailFolder
  property_count: 7
  slug: microsoft-exchange-mailfolder
- name: MailFolderCollectionResponse
  property_count: 3
  slug: microsoft-exchange-mailfoldercollectionresponse
- name: MeetingTimeSuggestionsResult
  property_count: 3
  slug: microsoft-exchange-meeting-time-suggestions-result
- name: MeetingTimeSuggestion
  property_count: 7
  slug: microsoft-exchange-meetingtimesuggestion
- name: MeetingTimeSuggestionsResult
  property_count: 3
  slug: microsoft-exchange-meetingtimesuggestionsresult
- name: MessageCollectionResponse
  property_count: 3
  slug: microsoft-exchange-message-collection-response
- name: Microsoft Exchange Message
  property_count: 31
  slug: microsoft-exchange-message
- name: MessageCollectionResponse
  property_count: 3
  slug: microsoft-exchange-messagecollectionresponse
- name: ODataError
  property_count: 1
  slug: microsoft-exchange-odataerror
- name: OnlineMeetingInfo
  property_count: 6
  slug: microsoft-exchange-onlinemeetinginfo
- name: OutlookGeoCoordinates
  property_count: 5
  slug: microsoft-exchange-outlookgeocoordinates
- name: PatternedRecurrence
  property_count: 2
  slug: microsoft-exchange-patternedrecurrence
- name: PersonCollectionResponse
  property_count: 3
  slug: microsoft-exchange-person-collection-response
- name: Microsoft Exchange Person
  property_count: 20
  slug: microsoft-exchange-person
- name: PersonCollectionResponse
  property_count: 3
  slug: microsoft-exchange-personcollectionresponse
- name: PersonType
  property_count: 2
  slug: microsoft-exchange-persontype
- name: Phone
  property_count: 2
  slug: microsoft-exchange-phone
- name: PhysicalAddress
  property_count: 5
  slug: microsoft-exchange-physicaladdress
- name: Recipient
  property_count: 1
  slug: microsoft-exchange-recipient
- name: RecurrencePattern
  property_count: 7
  slug: microsoft-exchange-recurrencepattern
- name: RecurrenceRange
  property_count: 5
  slug: microsoft-exchange-recurrencerange
- name: ResponseStatus
  property_count: 2
  slug: microsoft-exchange-responsestatus
- name: ScheduleInformation
  property_count: 5
  slug: microsoft-exchange-schedule-information
- name: ScheduleInformation
  property_count: 5
  slug: microsoft-exchange-scheduleinformation
- name: ScheduleItem
  property_count: 6
  slug: microsoft-exchange-scheduleitem
- name: ScoredEmailAddress
  property_count: 3
  slug: microsoft-exchange-scoredemailaddress
- name: TimeConstraint
  property_count: 2
  slug: microsoft-exchange-time-constraint
- name: TimeSlot
  property_count: 2
  slug: microsoft-exchange-time-slot
- name: TimeConstraint
  property_count: 2
  slug: microsoft-exchange-timeconstraint
- name: TimeSlot
  property_count: 2
  slug: microsoft-exchange-timeslot
- name: Website
  property_count: 3
  slug: microsoft-exchange-website
- name: WorkingHours
  property_count: 4
  slug: microsoft-exchange-workinghours
json_structures:
- name: Microsoft Exchange Structure
  property_count: 0
  slug: microsoft-exchange-structure
jsonld:
- class_count: 0
  name: Microsoft Exchange Context
  property_count: 13
  slug: microsoft-exchange-context
layout: provider
mcp_servers:
- description: Microsoft documents a hosted, tenant-level Mail Tools MCP server (Server ID mcp_MailTools) in the Agent 365 / Copilot Studio MCP server reference (preview), exposing Microsoft Graph mail operations ag
  name: Microsoft Exchange MCP Server
  slug: microsoft-exchange
modified: '2026-06-20'
name: Microsoft Exchange
nav: Providers
network: true
overview: 'Microsoft Exchange publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accepted Domains API, Attachments API, Calendars API, and 17 more. Tagged areas include Calendar, Collaboration, Contacts, Email, and Enterprise.


  The Microsoft Exchange catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Microsoft Exchange''s developer surface includes authentication, changelog, CLI, sandbox, developer portal, documentation, getting-started guide, and 76 more developer resources.'
plans:
- name: Microsoft Exchange Plans Pricing
  plan_count: 4
  slug: microsoft-exchange-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 7
  name: Microsoft Exchange Rate Limits
  slug: microsoft-exchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft Exchange — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-exchange-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Microsoft Exchange API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 8
  slug: microsoft-exchange-rules
scopes:
- name: Microsoft Exchange Scopes
  scope_count: 18
  slug: microsoft-exchange-scopes
  summary_line: 18 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.65
  coverage:
    artifact_dirs: 45
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 82.0
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-exchange/microsoft-exchange-2026-06-20T185501.png
security:
- kind: authentication
  name: Microsoft Exchange Authentication
  slug: microsoft-exchange-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft Exchange Domain Security
  slug: microsoft-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Exchange Vulnerability Disclosure
  slug: microsoft-exchange-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: microsoft-exchange-manage-contacts
  slug: microsoft-exchange-manage-contacts
  url: https://artifacts.apis.io/microsoft-exchange/skills/microsoft-exchange-manage-contacts.md
- name: microsoft-exchange-schedule-meeting
  slug: microsoft-exchange-schedule-meeting
  url: https://artifacts.apis.io/microsoft-exchange/skills/microsoft-exchange-schedule-meeting.md
- name: microsoft-exchange-send-mail
  slug: microsoft-exchange-send-mail
  url: https://artifacts.apis.io/microsoft-exchange/skills/microsoft-exchange-send-mail.md
- name: microsoft-exchange-triage-inbox
  slug: microsoft-exchange-triage-inbox
  url: https://artifacts.apis.io/microsoft-exchange/skills/microsoft-exchange-triage-inbox.md
slug: microsoft-exchange
tags:
- Calendar
- Collaboration
- Contacts
- Email
- Enterprise
website: https://www.microsoft.com/en-us/microsoft-365/exchange/email
---
