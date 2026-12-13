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
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Whippy Agentic Access
  operation_count: 34
  slug: whippy-agentic-access
  summary_line: 34 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Send campaigns and inspect campaign analytics.
  name: Whippy Campaigns API
  slug: whippy-campaigns-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: List and inspect channels and channel membership.
  name: Whippy Channels API
  slug: whippy-channels-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Manage contacts and communication preferences.
  name: Whippy Contacts API
  slug: whippy-contacts-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: List, search, and update conversations and their messages.
  name: Whippy Conversations API
  slug: whippy-conversations-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Send SMS / MMS, email, and fax messages.
  name: Whippy Messaging API
  slug: whippy-messaging-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Manage automated multi-step sequences and their contacts.
  name: Whippy Sequences API
  slug: whippy-sequences-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Push first-party custom events into Whippy.
  name: Whippy Webhooks API
  slug: whippy-webhooks-api
artifact_total: 24
collections:
- collection_type: open
  name: Whippy Public Campaigns API
  slug: open-whippy-campaigns-api
- collection_type: open
  name: Whippy Public Campaigns Channels API
  slug: open-whippy-channels-api
- collection_type: open
  name: Whippy Public Campaigns Contacts API
  slug: open-whippy-contacts-api
- collection_type: open
  name: Whippy Public Campaigns Conversations API
  slug: open-whippy-conversations-api
- collection_type: open
  name: Whippy Public Campaigns Messaging API
  slug: open-whippy-messaging-api
- collection_type: open
  name: Whippy Public Campaigns Sequences API
  slug: open-whippy-sequences-api
- collection_type: open
  name: Whippy Public Campaigns Webhooks API
  slug: open-whippy-webhooks-api
- collection_type: open
  name: Whippy Public API
  slug: open-whippy
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.whippy.ai/pricing
- group: other
  href: https://artifacts.apis.io/whippy/capabilities/whippy-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/whippy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whippy/agentic-access/whippy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whippy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whippy/security/whippy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whippy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whippy/authentication/whippy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whippy-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whippy-ai
- group: company
  title: ''
  type: Website
  url: https://www.whippy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whippy.ai
- group: commercial
  href: https://artifacts.apis.io/whippy/plans/whippy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whippy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whippy/rate-limits/whippy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whippy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whippy/finops/whippy-finops.yml
  title: ''
  type: FinOps
  url: finops/whippy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.whippy.ai/blog
created: '2026-06-20'
description: Whippy is an AI-powered customer communication platform unifying SMS, email, voice, and fax into a single omnichannel inbox. Its public REST API (X-WHIPPY-KEY header) lets developers send messages, manage contacts and conversations, run campaigns and automated sequences, configure channels, and subscribe to webhooks.
finops:
- has_sources: true
  method: derived
  name: Whippy Finops
  primary_unit: subscription
  service_category: ''
  slug: whippy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whippy.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.whippy.ai over HTTP; 4 tools listed.
  name: Whippy MCP Server
  slug: whippy
modified: '2026-06-20'
name: Whippy
nav: Providers
network: true
overview: 'Whippy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Campaigns API, Channels API, Contacts API, and 4 more. Tagged areas include Communications, Messaging, SMS, Email, and Voice.


  The Whippy catalog on APIs.io includes 1 Spectral governance ruleset.


  Whippy''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Whippy Plans Pricing
  plan_count: 6
  slug: whippy-plans-pricing
- name: Whippy Price Estimates
  plan_count: 0
  slug: whippy-price-estimates
random_paper: 1
rate_limits:
- limit_count: 12
  name: Whippy Rate Limits
  slug: whippy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Whippy API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: whippy-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 20.4
      score: 4.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 40.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 54.2
    developer_ergonomics: 31.4
    discoverability: 68.3
    operational_transparency: 28.6
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 4.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/whippy/whippy-2026-06-20T201440.png
security:
- kind: authentication
  name: Whippy Authentication
  slug: whippy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Whippy Domain Security
  slug: whippy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whippy
tags:
- Communications
- Messaging
- SMS
- Email
- Voice
- Artificial Intelligence
- Campaigns
- Sequences
website: https://www.whippy.ai
---
