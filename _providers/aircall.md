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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Aircall Agentic Access
  operation_count: 35
  slug: aircall-agentic-access
  summary_line: 35 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: List, transfer, comment, tag and archive calls.
  name: Aircall Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls
    question: What calls have been made on my account?
  - id: searchCalls
    intent: Search calls
    question: Can I search calls by caller or callee?
  - id: getCall
    intent: Retrieve a call
    question: Can I get the details of one call?
  - id: transferCall
    intent: Transfer a call
    question: Can I transfer an active call to another agent?
  - id: commentCall
    intent: Add a comment to a call
    question: Can I add a note to a call?
  - id: tagCall
    intent: Tag a call
    question: Can I tag a call with a label?
  - id: archiveCall
    intent: Archive a call
    question: Can I archive a call?
  phrasing_ops: 7
  slug: aircall-calls-api
- description: Create, retrieve, update and delete users and organize them into teams.
  name: Aircall Users & Teams API
  slug: aircall-users-teams-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: Configure phone numbers and SMS settings.
  name: Aircall Numbers API
  phrasing_intents:
  - id: listNumbers
    intent: List phone numbers
    question: Which phone numbers are available to my account?
  - id: getNumber
    intent: Retrieve a phone number
    question: What are the settings of one specific number?
  - id: updateNumber
    intent: Update a phone number
    question: How do I change the settings of an existing number?
  phrasing_ops: 3
  slug: aircall-numbers-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: Manage customer contacts shared across the workspace.
  name: Aircall Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Which contacts are in my Aircall account?
  - id: createContact
    intent: Create a contact
    question: How do I add a new person to my contacts?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I edit an existing contact?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my account?
  phrasing_ops: 5
  slug: aircall-contacts-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: Register, list and manage event subscriptions.
  name: Aircall Webhooks API
  slug: aircall-webhooks-api
- description: Send and receive SMS/MMS and group messages.
  name: Aircall Messaging API
  slug: aircall-messaging-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: Access transcriptions, sentiment analysis, summaries and action items.
  name: Aircall Conversation Intelligence API
  phrasing_intents:
  - id: getTranscription
    intent: Get a call's transcription
    question: Can I get a verbatim transcript of a recorded call?
  - id: getSummary
    intent: Get a call's AI summary
    question: Can AI summarize a call for me?
  phrasing_ops: 2
  slug: aircall-conversation-intelligence-api
- description: Create and manage outbound dialer campaigns.
  name: Aircall Dialer Campaign API
  slug: aircall-dialer-campaign-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Calls API from Aircall — 7 operation(s) for calls.
  name: Aircall Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls
    question: What calls have been made on my account?
  - id: searchCalls
    intent: Search calls
    question: Can I search calls by caller or callee?
  - id: getCall
    intent: Retrieve a call
    question: Can I get the details of one call?
  - id: transferCall
    intent: Transfer a call
    question: Can I transfer an active call to another agent?
  - id: commentCall
    intent: Add a comment to a call
    question: Can I add a note to a call?
  - id: tagCall
    intent: Tag a call
    question: Can I tag a call with a label?
  - id: archiveCall
    intent: Archive a call
    question: Can I archive a call?
  phrasing_ops: 7
  slug: aircall-calls-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Contacts API from Aircall — 2 operation(s) for contacts.
  name: Aircall Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Which contacts are in my Aircall account?
  - id: createContact
    intent: Create a contact
    question: How do I add a new person to my contacts?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I edit an existing contact?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my account?
  phrasing_ops: 5
  slug: aircall-contacts-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Conversation Intelligence API from Aircall — 2 operation(s) for conversation intelligence.
  name: Aircall Conversation Intelligence API
  phrasing_intents:
  - id: getTranscription
    intent: Get a call's transcription
    question: Can I get a verbatim transcript of a recorded call?
  - id: getSummary
    intent: Get a call's AI summary
    question: Can AI summarize a call for me?
  phrasing_ops: 2
  slug: aircall-conversation-intelligence-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Numbers API from Aircall — 2 operation(s) for numbers.
  name: Aircall Numbers API
  phrasing_intents:
  - id: listNumbers
    intent: List phone numbers
    question: Which phone numbers are available to my account?
  - id: getNumber
    intent: Retrieve a phone number
    question: What are the settings of one specific number?
  - id: updateNumber
    intent: Update a phone number
    question: How do I change the settings of an existing number?
  phrasing_ops: 3
  slug: aircall-numbers-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Tags API from Aircall — 2 operation(s) for tags.
  name: Aircall Tags API
  phrasing_intents:
  - id: listTags
    intent: List contact tags
    question: What contact tags are defined in my account?
  - id: createTag
    intent: Create a contact tag
    question: How do I create a new tag for organizing contacts?
  - id: getTag
    intent: Retrieve a contact tag
    question: What is the name and color of a specific contact tag?
  - id: updateTag
    intent: Update a contact tag
    question: How do I rename or recolor an existing contact tag?
  - id: deleteTag
    intent: Delete a contact tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 5
  slug: aircall-tags-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Teams API from Aircall — 2 operation(s) for teams.
  name: Aircall Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in my account?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: getTeam
    intent: Retrieve a team
    question: Can I look up one team by ID?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  phrasing_ops: 4
  slug: aircall-teams-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Users API from Aircall — 2 operation(s) for users.
  name: Aircall Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Which users are in my account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my account?
  - id: getUser
    intent: Retrieve a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's settings?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my account?
  phrasing_ops: 5
  slug: aircall-users-api
- baseURL: https://api.aircall.io/v1
  baseurl_source: declared
  description: The Webhooks API from Aircall — 2 operation(s) for webhooks.
  name: Aircall Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send webhook events to my own endpoint?
  - id: getWebhook
    intent: Retrieve a webhook
    question: How do I check the URL and settings of one webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop events being sent to an endpoint?
  phrasing_ops: 4
  slug: aircall-webhooks-api
artifact_total: 35
asyncapis:
- description: AsyncAPI description of Aircall's outbound webhook surface. Aircall delivers event notifications by issuing HTTP POST requests with a JSON body to a subscriber `url` that is registered through the Web
  name: Aircall Webhooks
  slug: aircall-webhooks-asyncapi
collections:
- collection_type: open
  name: Aircall Public Calls API
  slug: open-aircall-calls-api
- collection_type: open
  name: Aircall Public Calls Contacts API
  slug: open-aircall-contacts-api
- collection_type: open
  name: Aircall Public Calls Conversation Intelligence API
  slug: open-aircall-conversation-intelligence-api
- collection_type: open
  name: Aircall Public Calls Numbers API
  slug: open-aircall-numbers-api
- collection_type: open
  name: Aircall Public Calls Tags API
  slug: open-aircall-tags-api
- collection_type: open
  name: Aircall Public Calls Teams API
  slug: open-aircall-teams-api
- collection_type: open
  name: Aircall Public Calls Users API
  slug: open-aircall-users-api
- collection_type: open
  name: Aircall Public Calls Webhooks API
  slug: open-aircall-webhooks-api
- collection_type: open
  name: Aircall Public API
  slug: open-aircall
common:
- group: other
  href: https://artifacts.apis.io/aircall/capabilities/aircall-capability-edges.yml
  title: Aircall Business Capability Map
  type: CapabilityMap
  url: capabilities/aircall-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://aircall.io/blog/
- group: agent
  href: https://artifacts.apis.io/aircall/agentic-access/aircall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aircall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aircall/security/aircall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aircall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aircall/security/aircall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aircall-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aircall/authentication/aircall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aircall-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aircall/scopes/aircall-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aircall-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aircall
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aircall
- group: company
  title: ''
  type: Website
  url: https://aircall.io/
- group: commercial
  href: https://artifacts.apis.io/aircall/plans/aircall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aircall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aircall/rate-limits/aircall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aircall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aircall/finops/aircall-finops.yml
  title: ''
  type: FinOps
  url: finops/aircall-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.aircall.io/llms.txt
- group: other
  href: https://artifacts.apis.io/aircall/compliance/aircall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aircall-compliance.yml
created: '2026-05-08'
description: Aircall is a cloud-based phone system for sales and support teams with deep CRM integrations. APIs for users, calls, numbers, contacts, tags, webhooks, and Aircall AI.
finops:
- has_sources: true
  method: generated
  name: Aircall Finops
  primary_unit: ''
  service_category: Communications
  slug: aircall-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aircall.png
layout: provider
modified: '2026-10-06'
name: Aircall
nav: Providers
network: true
overview: 'Aircall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Calls API, Numbers API, Contacts API, and 13 more. Tagged areas include Communications, Voice, Cloud Phone, CRM, and Sales.


  The Aircall catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Aircall''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
plans:
- name: Aircall Plans Pricing
  plan_count: 1
  slug: aircall-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Aircall Rate Limits
  slug: aircall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Aircall — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: aircall-asyncapi-spectral-rules
scopes:
- name: Aircall Scopes
  scope_count: 1
  slug: aircall-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.8
    catalog_earned_first_party: 0.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 11.4
    contract_quality: 57.9
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aircall/aircall-2026-06-20T171433.png
security:
- kind: authentication
  name: Aircall Authentication
  slug: aircall-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Aircall Domain Security
  slug: aircall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aircall Trust Center
  slug: aircall-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP, GDPR
slug: aircall
tags:
- Communications
- Voice
- Cloud Phone
- CRM
- Sales
website: https://aircall.io/
---
