---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Spun Com Webhooks
  slug: spun-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/spun-com/rate-limits/spun-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spun-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spun-com/plans/spun-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spun-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spun-com/asyncapi/spun-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spun-com-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://spun.com/security/
- group: agent
  href: https://artifacts.apis.io/spun-com/llms/spun-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spun-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/spun-com/well-known/spun-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spun-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spun-com/hosts/spun-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spun-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spun-com/vendors/spun-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spun-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spun.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://spun.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spun.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://spun.com/mcp/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spunlife
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spun.com/features/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spun.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/spun-com/security/spun-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spun-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spun-com/security/spun-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spun-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spun.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://spun.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://spun.com/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.spun.com/api/mcp
  - status: 200
    url: https://spun.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Spun provides a CRM platform built around WhatsApp, offering over 100 business tools that integrate AI assistants like ChatGPT and Claude. Users can manage pipelines, tasks, and notes directly within chat, share conversations with teams, and leverage AI for lead tracking, reporting, and automated follow‑ups. The service includes media handling, AI‑driven insights, and a free 7‑day trial with all features. Pricing plans are tiered, and the platform supports both self‑hosted and hosted MCP servers.
image: https://spun.com/social-card.png
layout: provider
modified: '2026-11-25'
name: Spun
nav: Providers
network: true
overview: 'Spun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, WhatsApp, Artificial Intelligence, Business Tools, and Messaging.


  The Spun catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Spun''s developer surface includes getting-started guide, API reference, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Spun Plans Pricing
  plan_count: 4
  slug: spun-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Spun Rate Limits
  slug: spun-com-rate-limits
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 51.0
    catalog_earned_first_party: 24.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spun Domain Security
  slug: spun-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Spun Trust Center
  slug: spun-com-trust-center
  summary_line: SOC 2, GDPR
slug: spun-com
tags:
- CRM
- WhatsApp
- Artificial Intelligence
- Business Tools
- Messaging
- Communications
website: https://spun.com/
---
