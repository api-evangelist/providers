---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic send/receive/route over iMessage — 1:1 and group chats, attachments, rich links, tapbacks, typing indicators, location pins, webhook subscriptions and events.
  name: Chert Messaging API
  slug: chert-messaging-api
- description: Create, read and end FaceTime calls on a provisioned Chert line, with call lifecycle events.
  name: Chert FaceTime Calls API
  slug: chert-facetime-calls-api
artifact_total: 5
asyncapis:
- description: ''
  name: Chert Webhooks
  slug: chert-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://chert.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.trychert.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trychert.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trychert.com/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trychert.com/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://console.trychert.com
- group: operate
  title: ''
  type: Support
  url: https://www.trychert.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.trychert.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cherthq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trychert.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trychert.com/privacy
- group: agent
  href: https://artifacts.apis.io/chert/llms/chert-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chert-llms.txt
- group: auth
  href: https://artifacts.apis.io/chert/authentication/chert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chert-authentication.yml
- group: design
  href: https://artifacts.apis.io/chert/errors/chert-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chert-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chert/conventions/chert-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chert-conventions.yml
- group: design
  href: https://artifacts.apis.io/chert/conventions/chert-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chert-conventions.yml
- group: design
  href: https://artifacts.apis.io/chert/asyncapi/chert-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chert-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chert/lifecycle/chert-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chert-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/chert/mcp/chert-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/chert-mcp.yml
- group: start
  href: https://artifacts.apis.io/chert/sandbox/chert-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chert-sandbox.yml
- group: design
  href: https://artifacts.apis.io/chert/data-model/chert-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chert-data-model.yml
- group: auth
  href: https://artifacts.apis.io/chert/security/chert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chert-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/chert/terms/chert-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chert-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chert/privacy/chert-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chert-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chert/eligibility/chert-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chert-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chert/data-license/chert-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chert-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cherthq/clawdtime
created: '2026-07-17'
description: Chert is iMessage infrastructure for reaching people at scale. Its Messaging API lets teams programmatically send, receive, route, and observe real iMessage conversations — blue-bubble threads from verified numbers with typing indicators, tapback reactions, reply context, multi-recipient group threads, SMS fallback, file attachments, rich-link previews, one-time location pins, and delivery receipts. Chert also ships native integrations for Salesforce, HubSpot, and Slack, plus webhook subscriptions and an event stream (message.received, reaction.added/removed) for real-time inbound replies. Auth is bearer token or HMAC-SHA256 request signing; writes support an idempotency_key. Chert is a Y Combinator (Spring 2026) company based in the San Francisco Bay Area.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chert.png
layout: provider
modified: '2026-12-06'
name: Chert
nav: Providers
network: true
overview: 'Chert is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, I Message, Communications, and Webhook.


  The Chert catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Chert''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 20 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 36.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chert/chert-2026-07-25T205203.png
security:
- kind: authentication
  name: Chert Authentication
  slug: chert-authentication
  summary_line: http/hmac · 2 schemes
- kind: domain-security
  name: Chert Domain Security
  slug: chert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chert
tags:
- Company
- Messaging
- I Message
- Communications
- Webhook
- CRM Integration
website: https://chert.dev/
---
