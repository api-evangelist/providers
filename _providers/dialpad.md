---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Dialpad Agentic Access
  operation_count: 38
  slug: dialpad-agentic-access
  summary_line: 38 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: Originate, control and read call records and recordings.
  name: Dialpad Calls API
  phrasing_intents:
  - id: initiateCall
    intent: Start an outbound call
    question: How do I dial a number from my app through Dialpad?
  - id: getCall
    intent: Get a call's status or details
    question: Is a particular call still in progress?
  - id: listCalls
    intent: List concluded calls
    question: Which calls have already ended?
  - id: transferCall
    intent: Transfer an active call
    question: How do I transfer a live call to another person?
  - id: hangupCall
    intent: End a call
    question: How do I hang up a call?
  - id: addCallParticipants
    intent: Add participants to a call
    question: How do I add someone to an ongoing call?
  - id: setCallLabels
    intent: Label a call
    question: How do I tag a call with a label?
  phrasing_ops: 7
  slug: dialpad-calls-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: Provision and manage users, offices and groups.
  name: Dialpad Users API
  phrasing_intents:
  - id: listUsers
    intent: List company users
    question: Which users are in my company?
  - id: createUser
    intent: Create a company user
    question: How do I add a new employee to Dialpad?
  - id: getUser
    intent: Get a company user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a company user
    question: Can I change a user's details?
  - id: deleteUser
    intent: Delete a company user
    question: How do I remove a user from the company?
  - id: initiateUserCall
    intent: Call on behalf of a user
    question: How do I make a call from a user's line?
  phrasing_ops: 6
  slug: dialpad-users-api
- description: Manage phone numbers including main lines and assignment.
  name: Dialpad Numbers API
  slug: dialpad-numbers-api
- description: Send and receive SMS and MMS.
  name: Dialpad SMS API
  slug: dialpad-sms-api
- description: Contact center call routing, queues, agents and stats.
  name: Dialpad Contact Center API
  slug: dialpad-contact-center-api
- description: Transcripts, summaries, sentiment, and Ai-powered moments.
  name: Dialpad Conversation AI API
  slug: dialpad-conversation-ai-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: Register and manage webhook subscriptions.
  name: Dialpad Webhooks API
  slug: dialpad-webhooks-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Calls API from Dialpad — 7 operation(s) for calls.
  name: Dialpad Calls API
  phrasing_intents:
  - id: initiateCall
    intent: Start an outbound call
    question: How do I dial a number from my app through Dialpad?
  - id: getCall
    intent: Get a call's status or details
    question: Is a particular call still in progress?
  - id: listCalls
    intent: List concluded calls
    question: Which calls have already ended?
  - id: transferCall
    intent: Transfer an active call
    question: How do I transfer a live call to another person?
  - id: hangupCall
    intent: End a call
    question: How do I hang up a call?
  - id: addCallParticipants
    intent: Add participants to a call
    question: How do I add someone to an ongoing call?
  - id: setCallLabels
    intent: Label a call
    question: How do I tag a call with a label?
  phrasing_ops: 7
  slug: dialpad-calls-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Contacts API from Dialpad — 2 operation(s) for contacts.
  name: Dialpad Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are the contacts in my Dialpad account?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to Dialpad?
  - id: getContact
    intent: Get a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: Can I edit an existing contact's details?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from Dialpad?
  phrasing_ops: 5
  slug: dialpad-contacts-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Offices API from Dialpad — 2 operation(s) for offices.
  name: Dialpad Offices API
  phrasing_intents:
  - id: listOffices
    intent: List offices
    question: Which offices exist in my Dialpad account?
  - id: createOffice
    intent: Create a secondary office
    question: How do I add a new office location?
  - id: getOffice
    intent: Get an office
    question: What are the details of one office?
  - id: updateOffice
    intent: Update an office
    question: How do I change an office's details?
  phrasing_ops: 4
  slug: dialpad-offices-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Recordings API from Dialpad — 2 operation(s) for recordings.
  name: Dialpad Recordings API
  phrasing_intents:
  - id: createRecordingShareLink
    intent: Create a share link for a recording
    question: How do I generate a link so someone can share a call recording?
  - id: getRecordingShareLink
    intent: Get a recording share link
    question: What is the status of a recording share link I created?
  phrasing_ops: 2
  slug: dialpad-recordings-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Rooms API from Dialpad — 2 operation(s) for rooms.
  name: Dialpad Rooms API
  phrasing_intents:
  - id: listRooms
    intent: List conference rooms
    question: Which conference rooms exist in my account?
  - id: createRoom
    intent: Create a conference room
    question: How do I add a new conference room?
  - id: getRoom
    intent: Get a conference room
    question: What are the details of one conference room?
  - id: updateRoom
    intent: Update a conference room
    question: How do I rename or change a conference room?
  phrasing_ops: 4
  slug: dialpad-rooms-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Subscriptions API from Dialpad — 3 operation(s) for subscriptions.
  name: Dialpad Subscriptions API
  phrasing_intents:
  - id: subscribeCallEvents
    intent: Subscribe to call events
    question: How do I get notified when a call starts or ends?
  - id: subscribeSmsEvents
    intent: Subscribe to SMS events
    question: How do I get notified when an SMS is sent or received?
  - id: subscribeContactEvents
    intent: Subscribe to contact events
    question: How do I get notified when a contact is added or updated?
  phrasing_ops: 3
  slug: dialpad-subscriptions-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Transcripts API from Dialpad — 2 operation(s) for transcripts.
  name: Dialpad Transcripts API
  phrasing_intents:
  - id: getTranscript
    intent: Get a call's transcript text
    question: Can I read the full transcript of a call?
  - id: getTranscriptUrl
    intent: Get a link to a call's transcript
    question: Where can I download the transcript of a call?
  phrasing_ops: 2
  slug: dialpad-transcripts-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Users API from Dialpad — 3 operation(s) for users.
  name: Dialpad Users API
  phrasing_intents:
  - id: listUsers
    intent: List company users
    question: Which users are in my company?
  - id: createUser
    intent: Create a company user
    question: How do I add a new employee to Dialpad?
  - id: getUser
    intent: Get a company user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a company user
    question: Can I change a user's details?
  - id: deleteUser
    intent: Delete a company user
    question: How do I remove a user from the company?
  - id: initiateUserCall
    intent: Call on behalf of a user
    question: How do I make a call from a user's line?
  phrasing_ops: 6
  slug: dialpad-users-api
- baseURL: https://dialpad.com/api/v2
  baseurl_source: declared
  description: The Webhooks API from Dialpad — 2 operation(s) for webhooks.
  name: Dialpad Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send event notifications to my own URL?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook subscribe to?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop event notifications by removing a webhook?
  phrasing_ops: 5
  slug: dialpad-webhooks-api
artifact_total: 36
collections:
- collection_type: open
  name: Dialpad Webhook Events API
  slug: open-dialpad-asyncapi
- collection_type: open
  name: Dialpad Calls API
  slug: open-dialpad-calls-api
- collection_type: open
  name: Dialpad Calls Contacts API
  slug: open-dialpad-contacts-api
- collection_type: open
  name: Dialpad Calls Offices API
  slug: open-dialpad-offices-api
- collection_type: open
  name: Dialpad Calls Recordings API
  slug: open-dialpad-recordings-api
- collection_type: open
  name: Dialpad Calls Rooms API
  slug: open-dialpad-rooms-api
- collection_type: open
  name: Dialpad Calls Subscriptions API
  slug: open-dialpad-subscriptions-api
- collection_type: open
  name: Dialpad Calls Transcripts API
  slug: open-dialpad-transcripts-api
- collection_type: open
  name: Dialpad Calls Users API
  slug: open-dialpad-users-api
- collection_type: open
  name: Dialpad Calls Webhooks API
  slug: open-dialpad-webhooks-api
- collection_type: open
  name: Dialpad API
  slug: open-dialpad
common:
- group: other
  href: https://artifacts.apis.io/dialpad/capabilities/dialpad-capability-edges.yml
  title: Dialpad Business Capability Map
  type: CapabilityMap
  url: capabilities/dialpad-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.dialpad.com/blog/
- group: agent
  href: https://artifacts.apis.io/dialpad/agentic-access/dialpad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialpad-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dialpad/security/dialpad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dialpad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dialpad/security/dialpad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialpad-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialpad/security/dialpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialpad-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dialpad/authentication/dialpad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialpad-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dialpad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dialpad
- group: company
  title: ''
  type: Website
  url: https://www.dialpad.com/
- group: commercial
  href: https://artifacts.apis.io/dialpad/plans/dialpad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialpad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dialpad/rate-limits/dialpad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialpad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialpad/finops/dialpad-finops.yml
  title: ''
  type: FinOps
  url: finops/dialpad-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.dialpad.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.dialpad.com/llms.txt
created: '2026-05-08'
description: Dialpad is an AI-powered cloud communications platform offering business phone, contact center, video, and messaging. Notable for Dialpad Ai (real-time transcription, sentiment, coaching).
finops:
- has_sources: true
  method: generated
  name: Dialpad Finops
  primary_unit: ''
  service_category: Communications
  slug: dialpad-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dialpad.png
layout: provider
modified: '2026-10-06'
name: Dialpad
nav: Providers
network: true
overview: 'Dialpad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Calls API, Users API, Webhooks API, and 13 more. Tagged areas include Communications, Voice, Artificial Intelligence, Contact Center, and UCaaS.


  The Dialpad catalog on APIs.io includes 1 Spectral governance ruleset.


  Dialpad''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
plans:
- name: Dialpad Plans Pricing
  plan_count: 1
  slug: dialpad-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Dialpad Rate Limits
  slug: dialpad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Dialpad API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: dialpad-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 56.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dialpad/dialpad-2026-06-20T180006.png
security:
- kind: authentication
  name: Dialpad Authentication
  slug: dialpad-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Dialpad Domain Security
  slug: dialpad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dialpad Vulnerability Disclosure
  slug: dialpad-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dialpad Trust Center
  slug: dialpad-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR, CSA STAR
slug: dialpad
tags:
- Communications
- Voice
- Artificial Intelligence
- Contact Center
- UCaaS
website: https://www.dialpad.com/
---
