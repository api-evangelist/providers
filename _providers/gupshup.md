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
    agent_skills: false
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
    event_surface_described: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Gupshup Agentic Access
  operation_count: 6
  slug: gupshup-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: 'Broadcast SMS to a single number or many numbers programmatically via POST /msg on the /sm surface. Note - Gupshup has announced end-of-life for the /sm endpoints and recommends migrating SMS traffic '
  name: Gupshup SMS API
  slug: gupshup-sms-api
- description: Send RCS (Rich Communication Services) business messages - rich cards, carousels, suggested replies, and media. RCS is onboarding-gated (username / password issued by Gupshup) and served through the G
  name: Gupshup RCS API
  slug: gupshup-rcs-api
- description: Token-authenticated Partner surface (partner.gupshup.io) for BSPs and resellers - manage apps, templates, subscriptions/callbacks, and send messages through Meta-format passthrough endpoints (e.g. POS
  name: Gupshup Partner API
  slug: gupshup-partner-api
- baseURL: https://api.gupshup.io/wa/api/v1
  baseurl_source: declared
  description: Send WhatsApp session messages.
  name: Gupshup Messaging API
  phrasing_intents:
  - id: sendMessage
    intent: Send a WhatsApp message to a recipient
    question: How do I send a WhatsApp text message from my business number?
  phrasing_ops: 1
  slug: gupshup-messaging-api
- baseURL: https://api.gupshup.io/wa/api/v1
  baseurl_source: declared
  description: Manage user opt-in / opt-out and list interacted users.
  name: Gupshup Opt-In API
  phrasing_intents:
  - id: markUserOptIn
    intent: Record a WhatsApp opt-in for a number
    question: How do I record that a WhatsApp user has consented to receive messages?
  - id: markUserOptOut
    intent: Record a WhatsApp opt-out for a number
    question: How do I record that a WhatsApp user no longer wants messages?
  - id: listUsers
    intent: List WhatsApp users and their opt-in status
    question: Which WhatsApp numbers have interacted with my business and what is their opt-in status?
  phrasing_ops: 3
  slug: gupshup-opt-in-api
- baseURL: https://api.gupshup.io/wa/api/v1
  baseurl_source: declared
  description: Send and list WhatsApp template (HSM) messages.
  name: Gupshup Templates API
  phrasing_intents:
  - id: sendTemplateMessage
    intent: Send a WhatsApp template message
    question: How do I send a pre-approved WhatsApp template message to a customer?
  - id: listTemplates
    intent: List an app's WhatsApp templates
    question: Which WhatsApp message templates are registered and approved for my app?
  phrasing_ops: 2
  slug: gupshup-templates-api
artifact_total: 17
collections:
- collection_type: open
  name: Gupshup WhatsApp Business Messaging API
  slug: open-gupshup-messaging-api
- collection_type: open
  name: Gupshup WhatsApp Business Messaging Opt-In API
  slug: open-gupshup-opt-in-api
- collection_type: open
  name: Gupshup WhatsApp Business Messaging Templates API
  slug: open-gupshup-templates-api
- collection_type: open
  name: Gupshup WhatsApp Business API
  slug: open-gupshup
common:
- group: other
  href: https://artifacts.apis.io/gupshup/capabilities/gupshup-capability-edges.yml
  title: Gupshup Business Capability Map
  type: CapabilityMap
  url: capabilities/gupshup-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gupshup/agentic-access/gupshup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gupshup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gupshup/authentication/gupshup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gupshup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gupshup/security/gupshup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gupshup-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gupshup
- group: company
  title: ''
  type: Website
  url: https://www.gupshup.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gupshup.io
- group: commercial
  href: https://artifacts.apis.io/gupshup/plans/gupshup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gupshup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gupshup/rate-limits/gupshup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gupshup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gupshup/finops/gupshup-finops.yml
  title: ''
  type: FinOps
  url: finops/gupshup-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gupshup.io/resources/blog
created: '2026-07-12'
description: Gupshup is a conversational messaging and CPaaS platform (headquartered in India) that lets businesses send and receive messages across WhatsApp, SMS, RCS, and other channels, plus build chatbots and conversational AI journeys. The developer platform exposes REST APIs on api.gupshup.io - most prominently the WhatsApp Business API (send session and template messages, opt-in management, templates, media, and inbound webhooks) - authenticated with an apikey header and scoped to a registered app. Separate SMS, RCS, and Partner API surfaces are also documented.
finops:
- has_sources: true
  method: generated
  name: Gupshup Finops
  primary_unit: ''
  service_category: Conversational Messaging and CPaaS
  slug: gupshup-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gupshup.png
layout: provider
modified: '2026-07-12'
name: Gupshup
nav: Providers
network: true
overview: 'Gupshup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Messaging API, Opt-In API, Templates API, and 3 more. Tagged areas include Messaging, WhatsApp, Conversational AI, CPaaS, and SMS.


  The Gupshup catalog on APIs.io includes 1 Spectral governance ruleset.


  Gupshup''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Gupshup Plans Pricing
  plan_count: 4
  slug: gupshup-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Gupshup Rate Limits
  slug: gupshup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Gupshup API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: gupshup-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gupshup/gupshup-2026-07-25T220436.png
security:
- kind: authentication
  name: Gupshup Authentication
  slug: gupshup-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gupshup Domain Security
  slug: gupshup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gupshup
tags:
- Messaging
- WhatsApp
- Conversational AI
- CPaaS
- SMS
- RCS
- India
- Chatbots
- Business Messaging
- Communications
website: https://www.gupshup.io
---
