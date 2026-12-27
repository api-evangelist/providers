---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to calls
  name: Quo Calls API
  phrasing_intents:
  - id: getCallRecordings_v1
    intent: Get recordings for a call
    question: Can I download the audio recordings from a call?
  - id: listCalls_v1
    intent: List calls between two numbers
    question: Which calls have been made between my number and another number?
  - id: getCallById_v1
    intent: Get a call by ID
    question: What are the details of one call?
  - id: getCallSummary_v1
    intent: Get a summary of a call
    question: Can I get a summary of a call?
  - id: getCallTranscript_v1
    intent: Get a transcript of a call
    question: Can I get a transcript of a call?
  - id: getCallVoicemails_v1
    intent: Get a voicemail for a call
    question: Can I retrieve the voicemail left on a call?
  phrasing_ops: 6
  slug: quo-calls-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: The Contact Custom Fields API from Quo — 1 operation(s) for contact custom fields.
  name: Quo Contact Custom Fields API
  phrasing_intents:
  - id: getContactCustomFields_v1
    intent: List contact custom fields
    question: What custom fields have I defined on contacts?
  phrasing_ops: 1
  slug: quo-contact-custom-fields-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to contacts
  name: Quo Contacts API
  phrasing_intents:
  - id: createContact_v1
    intent: Create a contact
    question: How do I add a new contact to my workspace?
  - id: listContacts_v1
    intent: List contacts
    question: Which contacts exist in my workspace?
  - id: getContactById_v1
    intent: Get a contact
    question: What details are stored for a specific contact?
  - id: updateContactById_v1
    intent: Update a contact
    question: How do I change a contact's details?
  - id: deleteContact_v1
    intent: Delete a contact
    question: How do I remove a contact from my workspace?
  phrasing_ops: 5
  slug: quo-contacts-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to conversations
  name: Quo Conversations API
  phrasing_intents:
  - id: listConversations_v1
    intent: List conversations
    question: Which conversations are open in my organization?
  - id: markConversationAsRead_v1
    intent: Mark a conversation as read
    question: How do I clear the unread indicator on a conversation?
  - id: markConversationAsDone_v1
    intent: Mark a conversation as done
    question: How do I remove a conversation from my inbox?
  - id: markConversationAsOpen_v1
    intent: Mark a conversation as open
    question: How do I reopen a conversation I marked done?
  phrasing_ops: 4
  slug: quo-conversations-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to text messages
  name: Quo Messages API
  phrasing_intents:
  - id: sendMessage_v1
    intent: Send a text message
    question: How do I send a text message from my Quo number to a customer?
  - id: listMessages_v1
    intent: List messages between participants
    question: How do I see the text messages exchanged between my number and a customer?
  - id: getMessageById_v1
    intent: Get a message by ID
    question: How do I look up one message by its ID?
  phrasing_ops: 3
  slug: quo-messages-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to phone numbers
  name: Quo Phone Numbers API
  phrasing_intents:
  - id: listPhoneNumbers_v1
    intent: List phone numbers in my workspace
    question: Which phone numbers are available in my Quo workspace?
  - id: getPhoneNumberById_v1
    intent: Get a phone number by ID
    question: What are the details of a specific phone number?
  phrasing_ops: 2
  slug: quo-phone-numbers-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: The Tasks API from Quo — 10 operation(s) for tasks.
  name: Quo Tasks API
  phrasing_intents:
  - id: listTasks_v1
    intent: List tasks
    question: What tasks do I have in Quo?
  - id: createTask_v1
    intent: Create a task
    question: How do I create a task linked to a phone number or conversation?
  - id: getTaskById_v1
    intent: Get a task
    question: What title and description does a task have?
  - id: deleteTask_v1
    intent: Delete a task
    question: How do I delete a task?
  - id: updateTask_v1
    intent: Update a task's title and description
    question: How do I rename a task or change its description?
  - id: completeTask_v1
    intent: Mark a task as completed
    question: How do I mark a task as done?
  - id: linkTaskToConversation_v1
    intent: Link a task to a conversation
    question: How do I attach a task to a conversation?
  - id: unlinkTaskFromConversation_v1
    intent: Unlink a task from a conversation
    question: How do I detach a task from a conversation?
  phrasing_ops: 13
  slug: quo-tasks-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to users
  name: Quo Users API
  phrasing_intents:
  - id: listUsers_v1
    intent: List users in the workspace
    question: Who are the users in my Quo workspace?
  - id: getUserById_v1
    intent: Get a user by ID
    question: How do I look up one user's details by their ID?
  phrasing_ops: 2
  slug: quo-users-api
- baseURL: https://api.quo.com
  baseurl_source: declared
  description: Operations related to webhooks
  name: Quo Webhooks API
  phrasing_intents:
  - id: listWebhooks_v1
    intent: List all webhooks
    question: Which webhooks are set up in my workspace?
  - id: getWebhookById_v1
    intent: Get a webhook by ID
    question: How do I look up one webhook by its ID?
  - id: deleteWebhookById_v1
    intent: Delete a webhook by ID
    question: How do I remove a webhook I no longer need?
  - id: createMessageWebhook_v1
    intent: Create a webhook for message events
    question: How do I get notified when messages are sent or received?
  - id: createCallWebhook_v1
    intent: Create a webhook for call events
    question: How do I get call events pushed to my endpoint?
  - id: createCallSummaryWebhook_v1
    intent: Create a webhook for call summaries
    question: How do I get call summaries posted to my webhook URL?
  - id: createCallTranscriptWebhook_v1
    intent: Create a webhook for call transcripts
    question: How do I get call transcripts posted to my endpoint?
  phrasing_ops: 7
  slug: quo-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Quo Webhooks
  slug: quo-webhooks
collections:
- collection_type: open
  name: Quo Public Calls API
  slug: open-quo-calls-api
- collection_type: open
  name: Quo Public Calls Contact Custom Fields API
  slug: open-quo-contact-custom-fields-api
- collection_type: open
  name: Quo Public Calls Contacts API
  slug: open-quo-contacts-api
- collection_type: open
  name: Quo Public Calls Conversations API
  slug: open-quo-conversations-api
- collection_type: open
  name: Quo Public Calls Messages API
  slug: open-quo-messages-api
- collection_type: open
  name: Quo Public Calls Phone Numbers API
  slug: open-quo-phone-numbers-api
- collection_type: open
  name: Quo Public Calls Tasks API
  slug: open-quo-tasks-api
- collection_type: open
  name: Quo Public Calls Users API
  slug: open-quo-users-api
- collection_type: open
  name: Quo Public Calls Webhooks API
  slug: open-quo-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.quo.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.quo.com/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/quo/plans/quo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/quo/capabilities/quo-capability-edges.yml
  title: Quo Business Capability Map
  type: CapabilityMap
  url: capabilities/quo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/quo/overlays/quo-public-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quo-public-api-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://quo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.quo.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.quo.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.quo.com/docs/mdx/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.quo.com/docs/mdx/api-reference/send-your-first-message
- group: operate
  title: ''
  type: Support
  url: https://support.quo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quo.com/docs/mdx/pricing-support/pricing-overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quo.com/docs/mdx/pricing-support/terms-of-service
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.quo.com/changelog
- group: agent
  href: https://artifacts.apis.io/quo/llms/quo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quo-llms.txt
- group: auth
  href: https://artifacts.apis.io/quo/authentication/quo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quo-authentication.yml
- group: design
  href: https://artifacts.apis.io/quo/conformance/quo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/quo/security/quo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quo/security/quo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quo/security/quo-trust-center.yml
  title: ''
  type: Compliance
  url: security/quo-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/quo/lifecycle/quo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/quo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quo/asyncapi/quo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/quo/mcp/quo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/quo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.quo.com/docs/mdx/api-reference/error-codes
- group: company
  title: ''
  type: Website
  url: https://www.quo.com/
- group: commercial
  href: https://artifacts.apis.io/quo/terms/quo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quo/compliance/quo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/quo-compliance.yml
- group: other
  href: https://artifacts.apis.io/quo/eligibility/quo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quo/ai-preferences/quo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quo/data-license/quo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quo-data-license.yml
created: '2026-07-17'
description: Quo (formerly OpenPhone) is an AI-powered business communication platform that unifies calls, texts, and contacts in one shared workspace for startups and small businesses. Its REST Public API (https://api.quo.com/v1) lets developers send and receive SMS, manage contacts, conversations, and tasks, retrieve AI-generated call summaries and transcripts, and subscribe to Standard-Webhooks-signed events for messages and calls. Authentication is via a workspace API key sent in the Authorization header. This profile was added to the API Evangelist network from VC portfolio discovery and enriched from Quo's live developer documentation and published OpenAPI.
finops:
- has_sources: true
  method: derived
  name: Quo Finops
  primary_unit: message segment
  service_category: ''
  slug: quo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quo.png
layout: provider
modified: '2026-10-06'
name: Quo
nav: Providers
network: true
overview: 'Quo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Calls API, Contact Custom Fields API, Contacts API, and 6 more. Tagged areas include Company, Communications, Messaging, SMS, and Voice.


  The Quo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Quo''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, changelog, and 24 more developer resources.'
plans:
- name: Quo Plans Pricing
  plan_count: 2
  slug: quo-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Quo API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: quo-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 20.4
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.23
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 63.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 53.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quo/quo-2026-08-17T081432.png
security:
- kind: authentication
  name: Quo Authentication
  slug: quo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Quo Domain Security
  slug: quo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Quo Trust Center
  slug: quo-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: Retrieve Quo call summaries and transcripts
  slug: quo-call-intelligence
  url: https://artifacts.apis.io/quo/skills/quo-call-intelligence.md
- name: Manage Quo tasks
  slug: quo-manage-tasks
  url: https://artifacts.apis.io/quo/skills/quo-manage-tasks.md
- name: Send a text message with Quo
  slug: quo-send-text-message
  url: https://artifacts.apis.io/quo/skills/quo-send-text-message.md
- name: Sync contacts into Quo
  slug: quo-sync-contacts
  url: https://artifacts.apis.io/quo/skills/quo-sync-contacts.md
slug: quo
tags:
- Company
- Communications
- Messaging
- SMS
- Voice
- Contacts
- Webhook
- Telephony
- Business Phone
- CPaaS
- Contact Center
- Phone System
- Shared Numbers
- AI Agents
- Small Business
- Integration
- CRM
- Call Routing
website: https://quo.com
---
