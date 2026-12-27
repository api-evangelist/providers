---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Textmagic Agentic Access
  operation_count: 49
  slug: textmagic-agentic-access
  summary_line: 49 operations · 20 acting
api_count: 1
apis:
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Track bulk send sessions.
  name: Textmagic Bulk API
  phrasing_intents:
  - id: getBulkSessions
    intent: List my bulk text sending sessions
    question: Where can I see all the big batch sends I've kicked off?
  - id: getBulkSession
    intent: Check the status of a bulk send
    question: Is my large text blast still sending or finished?
  phrasing_ops: 2
  slug: textmagic-bulk-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Manage two-way conversations.
  name: Textmagic Chats API
  phrasing_intents:
  - id: getChats
    intent: List my text conversations
    question: Where can I see all my ongoing text conversations with customers?
  - id: getChat
    intent: Look up one text conversation
    question: How do I open the details of a single chat thread?
  - id: getChatMessages
    intent: Read the messages in a conversation
    question: Can I read the full back-and-forth texts with one customer?
  - id: updateChatStatus
    intent: Change the status of chats
    question: Can I mark several customer conversations as closed at once?
  phrasing_ops: 4
  slug: textmagic-chats-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Manage contacts in the address book.
  name: Textmagic Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List my contacts
    question: Where can I see everyone in my texting address book?
  - id: createContact
    intent: Add a new contact
    question: How do I save a new customer's phone number for texting?
  - id: getContact
    intent: Look up one contact
    question: What details do I have saved for a specific customer?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a customer from my contacts for good?
  - id: updateContact
    intent: Edit an existing contact
    question: How do I fix a customer's phone number or name on an existing contact?
  - id: searchContacts
    intent: Search my contacts
    question: Can I find a customer in my contacts by typing part of their name or number?
  phrasing_ops: 6
  slug: textmagic-contacts-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Manage contact lists.
  name: Textmagic Lists API
  phrasing_intents:
  - id: getLists
    intent: List my contact lists
    question: What contact lists have I set up for texting?
  - id: createList
    intent: Create a contact list
    question: How do I start a new group of customers to text together?
  - id: getList
    intent: Look up one contact list
    question: What details are stored for a specific list?
  - id: updateList
    intent: Rename or edit a contact list
    question: How do I rename a list I already created?
  - id: deleteList
    intent: Delete a contact list
    question: How do I get rid of a list I no longer use?
  - id: getListContacts
    intent: See who is on a contact list
    question: Who are the customers on a particular list?
  - id: assignContactsToList
    intent: Add contacts to a list
    question: How do I put existing contacts onto a list?
  - id: unassignContactsFromList
    intent: Remove contacts from a list
    question: Can I take contacts off a list without deleting them?
  phrasing_ops: 8
  slug: textmagic-lists-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Send and manage outbound SMS messages.
  name: Textmagic Messages API
  phrasing_intents:
  - id: getMessages
    intent: List texts I have sent
    question: Where can I see all the text messages my business has sent?
  - id: sendMessage
    intent: Send a text message
    question: How do I text a customer a reminder about their appointment at a set time?
  - id: getMessage
    intent: Look up one sent text
    question: What happened to a specific text I sent?
  - id: deleteMessage
    intent: Delete a sent text from history
    question: Can I remove a sent message from my records?
  - id: searchMessages
    intent: Search texts I have sent
    question: Can I find sent messages that mention a certain word?
  - id: getMessagePrice
    intent: Check what a text will cost
    question: How much will it cost to send this text before I send it?
  phrasing_ops: 6
  slug: textmagic-messages-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Find and manage dedicated virtual numbers.
  name: Textmagic Numbers API
  phrasing_intents:
  - id: getNumbers
    intent: List my dedicated numbers
    question: Which dedicated phone numbers does my business own?
  - id: buyNumber
    intent: Buy a dedicated phone number
    question: How do I get my own phone number for business texting?
  - id: getAvailableNumbers
    intent: Find numbers available to buy
    question: What phone numbers can I buy in my country?
  - id: getNumber
    intent: Look up one dedicated number
    question: What are the details of a number I own?
  - id: cancelNumber
    intent: Cancel a dedicated number
    question: How do I stop paying for a phone number I don't need?
  phrasing_ops: 5
  slug: textmagic-numbers-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Retrieve and manage inbound messages.
  name: Textmagic Replies API
  phrasing_intents:
  - id: getReplies
    intent: List texts customers sent me
    question: Where can I see the replies customers have texted back?
  - id: getReply
    intent: Read one incoming text
    question: What did a customer say in a specific reply?
  - id: deleteReply
    intent: Delete an incoming text
    question: Can I delete a reply I received?
  phrasing_ops: 3
  slug: textmagic-replies-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Manage scheduled (future-dated) messages.
  name: Textmagic Schedules API
  phrasing_intents:
  - id: getSchedules
    intent: List my scheduled texts
    question: Which texts do I have scheduled to go out later?
  - id: getSchedule
    intent: Look up one scheduled text
    question: What's in a specific text I scheduled?
  - id: deleteSchedule
    intent: Cancel a scheduled text
    question: How do I stop a scheduled reminder text from going out?
  phrasing_ops: 3
  slug: textmagic-schedules-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Apply for and manage alphanumeric sender IDs.
  name: Textmagic Sender IDs API
  phrasing_intents:
  - id: getSenderIds
    intent: List my approved sender names
    question: Which sender names am I approved to text from?
  - id: createSenderId
    intent: Apply for a sender name
    question: How do I get my business name to show as the sender of my texts?
  - id: getSenderId
    intent: Look up one sender name
    question: What's the status of a sender name I have?
  - id: deleteSenderId
    intent: Delete a sender name
    question: How do I remove a sender name I no longer use?
  phrasing_ops: 4
  slug: textmagic-sender-ids-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Account, usage, and spending statistics.
  name: Textmagic Stats API
  phrasing_intents:
  - id: getUser
    intent: View my account information
    question: What account details and balance does my texting account have?
  - id: getSpendingStats
    intent: See how much I have spent on texting
    question: How much did my business spend on texts last month?
  - id: ping
    intent: Check the service is reachable
    question: Is the Textmagic service up right now?
  phrasing_ops: 3
  slug: textmagic-stats-api
- baseURL: https://rest.textmagic.com/api/v2
  baseurl_source: declared
  description: Manage reusable message templates.
  name: Textmagic Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List my message templates
    question: What saved text templates do I have?
  - id: createTemplate
    intent: Save a new message template
    question: How do I save a reusable appointment reminder text?
  - id: getTemplate
    intent: Look up one message template
    question: What does a specific saved template say?
  - id: updateTemplate
    intent: Edit a message template
    question: How do I change the wording of a template I already saved?
  - id: deleteTemplate
    intent: Delete a message template
    question: How do I remove a template I don't use?
  phrasing_ops: 5
  slug: textmagic-templates-api
artifact_total: 31
collections:
- collection_type: open
  name: Textmagic REST Bulk API
  slug: open-textmagic-bulk-api
- collection_type: open
  name: Textmagic REST Bulk Chats API
  slug: open-textmagic-chats-api
- collection_type: open
  name: Textmagic REST Bulk Contacts API
  slug: open-textmagic-contacts-api
- collection_type: open
  name: Textmagic REST Bulk Lists API
  slug: open-textmagic-lists-api
- collection_type: open
  name: Textmagic REST Bulk Messages API
  slug: open-textmagic-messages-api
- collection_type: open
  name: Textmagic REST Bulk Numbers API
  slug: open-textmagic-numbers-api
- collection_type: open
  name: Textmagic REST Bulk Replies API
  slug: open-textmagic-replies-api
- collection_type: open
  name: Textmagic REST Bulk Schedules API
  slug: open-textmagic-schedules-api
- collection_type: open
  name: Textmagic REST Bulk Sender IDs API
  slug: open-textmagic-sender-ids-api
- collection_type: open
  name: Textmagic REST Bulk Stats API
  slug: open-textmagic-stats-api
- collection_type: open
  name: Textmagic REST Bulk Templates API
  slug: open-textmagic-templates-api
- collection_type: open
  name: Textmagic REST API
  slug: open-textmagic
common:
- group: other
  href: https://artifacts.apis.io/textmagic/capabilities/textmagic-capability-edges.yml
  title: Textmagic Business Capability Map
  type: CapabilityMap
  url: capabilities/textmagic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/textmagic/agentic-access/textmagic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/textmagic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/textmagic/security/textmagic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textmagic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/textmagic/authentication/textmagic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/textmagic-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.textmagic.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/textmagic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/textmagic
- group: company
  title: ''
  type: Website
  url: https://www.textmagic.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.textmagic.com/
- group: commercial
  href: https://artifacts.apis.io/textmagic/plans/textmagic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/textmagic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/textmagic/rate-limits/textmagic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/textmagic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/textmagic/finops/textmagic-finops.yml
  title: ''
  type: FinOps
  url: finops/textmagic-finops.yml
created: '2026-06-20'
description: Textmagic is a business text-messaging platform offering two-way SMS, bulk messaging, SMS marketing, and team inboxes. Its REST API (v2) lets developers send and receive messages, manage contacts and lists, schedule and template messages, and administer sender IDs and dedicated numbers programmatically over HTTPS.
finops:
- has_sources: true
  method: generated
  name: Textmagic Finops
  primary_unit: ''
  service_category: Communications
  slug: textmagic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/textmagic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.textmagic.com over HTTP.
  name: Textmagic MCP Server
  slug: textmagic
modified: '2026-06-20'
name: Textmagic
nav: Providers
network: true
overview: 'Textmagic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Bulk API, Chats API, Contacts API, and 8 more. Tagged areas include SMS, Text Messaging, Messaging, Communications, and CPaaS.


  The Textmagic catalog on APIs.io includes 1 Spectral governance ruleset.


  Textmagic''s developer surface includes authentication, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Textmagic Plans Pricing
  plan_count: 4
  slug: textmagic-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Textmagic Rate Limits
  slug: textmagic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Textmagic API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: textmagic-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 20.4
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.0
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/textmagic/textmagic-2026-06-20T195211.png
security:
- kind: authentication
  name: Textmagic Authentication
  slug: textmagic-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Textmagic Domain Security
  slug: textmagic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: textmagic
tags:
- SMS
- Text Messaging
- Messaging
- Communications
- CPaaS
website: https://www.textmagic.com
---
