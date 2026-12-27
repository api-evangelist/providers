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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: SendHub Agentic Access
  operation_count: 28
  slug: sendhub-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.sendhub.com
  baseurl_source: declared
  description: Log in via Username & Password and "Sign In As User"
  name: SendHub Authentication API
  phrasing_intents:
  - id: login
    intent: Log in with username and password
    question: How do I get an auth session with my SendHub username and password?
  phrasing_ops: 1
  slug: sendhub-authentication-api
- baseURL: https://api.sendhub.com
  baseurl_source: declared
  description: Create and manage contacts.
  name: SendHub Contact API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I find a contact by phone number?
  - id: upsertContact
    intent: Create or update a contact
    question: How do I add a new contact to my SendHub account?
  - id: bulkUpsertContacts
    intent: Create, update or delete many contacts
    question: Can I add, update or delete several contacts in one request?
  - id: getContact
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: updateContact
    intent: Update a contact's name and number
    question: How do I change a contact's name or phone number?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: listGroupContacts
    intent: List contacts in a group
    question: Which contacts are in a particular group?
  phrasing_ops: 7
  slug: sendhub-contact-api
- baseURL: https://api.sendhub.com
  baseurl_source: declared
  description: Create and manage groups.
  name: SendHub Group API
  phrasing_intents:
  - id: listGroups
    intent: List text message groups
    question: Which text message groups do I have set up?
  - id: createGroup
    intent: Create a text message group
    question: How do I create a new text message group?
  - id: getGroup
    intent: Get a text message group
    question: What are the settings of one text message group?
  - id: updateGroup
    intent: Update a text message group
    question: How do I rename a text message group?
  - id: deleteGroup
    intent: Delete a text message group
    question: How do I delete a text message group?
  - id: listGroupContacts
    intent: List contacts in a text message group
    question: Who is in a particular text message group?
  - id: addRemoveGroupContacts
    intent: Add or remove contacts from a group
    question: How do I add contacts to a text message group?
  phrasing_ops: 7
  slug: sendhub-group-api
- baseURL: https://api.sendhub.com
  baseurl_source: declared
  description: Send and manage messages.
  name: SendHub Message API
  phrasing_intents:
  - id: sendMessage
    intent: Send an SMS or MMS to contacts
    question: How do I send a text message to a group of contacts?
  - id: getMessage
    intent: Get a sent message
    question: What is the status of a message I sent?
  - id: updateMessage
    intent: Reschedule a scheduled message
    question: Can I change the time a scheduled message goes out?
  - id: deleteMessage
    intent: Delete a scheduled message
    question: Can I cancel a message I scheduled but haven't sent yet?
  - id: listScheduledMessages
    intent: List scheduled messages
    question: Which messages are still waiting to be sent?
  phrasing_ops: 5
  slug: sendhub-message-api
- baseURL: https://api.sendhub.com
  baseurl_source: declared
  description: View and manage your account and lines
  name: SendHub Profile API
  phrasing_intents:
  - id: getSettings
    intent: Get my line's settings
    question: What settings are configured on my SendHub line?
  - id: updateSettings
    intent: Update my line's settings
    question: How do I turn on SMS forwarding for my line?
  - id: getProfile
    intent: Get my line's profile
    question: What details are stored about my SendHub line?
  - id: getEnterprise
    intent: Get my enterprise account
    question: What are the details of my enterprise account?
  - id: listUsers
    intent: List users in my enterprise
    question: Who are the users (lines) in my enterprise account?
  - id: getUser
    intent: Get a user in my enterprise
    question: What are the details of one user in my enterprise account?
  phrasing_ops: 6
  slug: sendhub-profile-api
- baseURL: https://api.sendhub.com
  baseurl_source: declared
  description: View and manage inbox threads.
  name: SendHub Thread API
  phrasing_intents:
  - id: listThreads
    intent: List inbox threads
    question: Which conversations are in my inbox?
  - id: getThread
    intent: Get an inbox thread
    question: How do I see the messages in one conversation?
  - id: deleteThread
    intent: Delete an inbox thread
    question: How do I remove a conversation from my inbox?
  phrasing_ops: 3
  slug: sendhub-thread-api
artifact_total: 24
asyncapis:
- description: ''
  name: Sendhub Webhooks
  slug: sendhub-webhooks
collections:
- collection_type: open
  name: SendHub Authentication API
  slug: open-sendhub-authentication-api
- collection_type: open
  name: SendHub Authentication Contact API
  slug: open-sendhub-contact-api
- collection_type: open
  name: SendHub Authentication Group API
  slug: open-sendhub-group-api
- collection_type: open
  name: SendHub Authentication Message API
  slug: open-sendhub-message-api
- collection_type: open
  name: SendHub Authentication Profile API
  slug: open-sendhub-profile-api
- collection_type: open
  name: SendHub Authentication Thread API
  slug: open-sendhub-thread-api
common:
- group: other
  href: https://artifacts.apis.io/sendhub/capabilities/sendhub-capability-edges.yml
  title: SendHub Business Capability Map
  type: CapabilityMap
  url: capabilities/sendhub-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://sendhub.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sendhub.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://integrations.sendhub.com/SendHub-API-v1-Documentation.html
- group: docs
  title: ''
  type: APIReference
  url: https://integrations.sendhub.com/SendHub-API-v1-Documentation.html
- group: commercial
  title: ''
  type: Pricing
  url: https://sendhub.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://sendhub.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://support.sendhub.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.sendhub.com/signup/
- group: start
  title: ''
  type: Login
  url: https://app.sendhub.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendhub.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendhub.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendhub
- group: auth
  href: https://artifacts.apis.io/sendhub/authentication/sendhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendhub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendhub/security/sendhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendhub-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sendhub/agentic-access/sendhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendhub-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/sendhub/packages/sendhub-packages.yml
  title: ''
  type: Packages
  url: packages/sendhub-packages.yml
- group: build
  href: https://artifacts.apis.io/sendhub/packages/sendhub-packages.yml
  title: ''
  type: SDKs
  url: packages/sendhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/sendhub/mcp/sendhub-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sendhub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendhub/llms/sendhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendhub-llms.txt
- group: design
  href: https://artifacts.apis.io/sendhub/errors/sendhub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendhub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sendhub/conventions/sendhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendhub/data-model/sendhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendhub-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendhub/lifecycle/sendhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendhub/conformance/sendhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendhub-conformance.yml
- group: other
  href: https://artifacts.apis.io/sendhub/overlays/sendhub-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendhub-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sendhub/asyncapi/sendhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendhub-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sendhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/sendhub/plans/sendhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendhub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sendhub/rate-limits/sendhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendhub-rate-limits.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sendhub.com/developer/
- group: commercial
  href: https://artifacts.apis.io/sendhub/terms/sendhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendhub/privacy/sendhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendhub/eligibility/sendhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendhub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sendhub/data-license/sendhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendhub-data-license.yml
created: '2026-07-17'
description: SendHub is a business text messaging platform for SMS/MMS marketing campaigns, two-way texting, appointment reminders, bulk messaging, SMS surveys, group messaging, and VoIP calling, used by more than 10,000 businesses. It exposes a REST-like v1 API at api.sendhub.com for programmatically managing contacts, groups, messages, inbox threads, account settings, and enterprise users, authenticated with a line username and API key (query params) or HTTP Basic. Published plans run Lite $19/mo to Basic $100/mo plus a quoted Custom tier, and every tier lists API access, though the developer page still says API access is custom-plan only. SendHub also supports 100+ integrations via direct connectors and Zapier plus inbound-SMS webhooks, and is a New Era Technology company. Surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: SendHub Finops
  primary_unit: subscription
  service_category: ''
  slug: sendhub-finops
  template: false
image: https://www.sendhub.com/wp-content/uploads/2019/01/faviconsendhub-150x150.png
layout: provider
modified: '2026-08-13'
name: SendHub
nav: Providers
network: true
overview: 'SendHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Contact API, Group API, and 3 more. Tagged areas include Company, SMS, Messaging, Text Messaging, and Communications.


  The SendHub catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SendHub''s developer surface includes documentation, API reference, pricing, engineering blog, support, signup flow, authentication, and 28 more developer resources.'
plans:
- name: SendHub Plans Pricing
  plan_count: 9
  slug: sendhub-plans-pricing
- name: SendHub Price Estimates
  plan_count: 0
  slug: sendhub-price-estimates
random_paper: 25
rate_limits:
- limit_count: 0
  name: SendHub Rate Limits
  slug: sendhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SendHub API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 9
  slug: sendhub-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.4
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.2
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 63.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sendhub/sendhub-2026-08-17T081802.png
security:
- kind: authentication
  name: SendHub Authentication
  slug: sendhub-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SendHub Domain Security
  slug: sendhub-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Manage contacts and groups
  slug: sendhub-manage-contacts-groups
  url: https://artifacts.apis.io/sendhub/skills/sendhub-manage-contacts-groups.md
- name: Read the two-way texting inbox
  slug: sendhub-read-inbox
  url: https://artifacts.apis.io/sendhub/skills/sendhub-read-inbox.md
- name: Send an SMS to contacts or groups
  slug: sendhub-send-message
  url: https://artifacts.apis.io/sendhub/skills/sendhub-send-message.md
slug: sendhub
tags:
- Company
- SMS
- Messaging
- Text Messaging
- Communications
- Marketing
- Webhook
- VoIP
website: https://sendhub.com
---
