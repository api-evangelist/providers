---
access_model:
  confidence: high
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Prowlo Com Webhooks
  slug: prowlo-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/prowlo-com/rate-limits/prowlo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prowlo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prowlo-com/plans/prowlo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prowlo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prowlo-com/asyncapi/prowlo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prowlo-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/prowlo-com/changelog/prowlo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prowlo-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/prowlo-com/authentication/prowlo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prowlo-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/prowlo-com/llms/prowlo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prowlo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/prowlo-com/well-known/prowlo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prowlo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prowlo-com/hosts/prowlo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prowlo-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://prowlo.com/tools/subreddit-stats/help
- group: start
  title: ''
  type: Login
  url: https://prowlo.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://prowlo.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://prowlo.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://prowlo.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/prowlo-com/security/prowlo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prowlo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prowlo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://prowlo.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://prowlo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://prowlo.com/blog
- group: company
  title: ''
  type: About
  url: https://prowlo.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prowlo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prowlo.com/terms
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://prowlo.com/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Prowlo provides AI‑enhanced access to Reddit and X data via a Managed Content Platform (MCP). It aggregates community posts, comments and keywords, transforms them into searchable, structured JSON, and delivers them through a REST API without requiring individual platform API keys. Users can monitor topics, set alerts, and integrate the data into their own agents or workflows. Prowlo emphasizes privacy, offering a free 14‑day trial and transparent pricing, and is built by Egidijus Ambrazas in Lithuania.
image: https://prowlo.com/og-image.png?v=2
layout: provider
modified: '2026-11-22'
name: Prowlo
nav: Providers
network: true
overview: 'Prowlo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Data, Reddit, and X.


  The Prowlo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Prowlo''s developer surface includes changelog, authentication, support, API reference, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: Prowlo Plans Pricing
  plan_count: 3
  slug: prowlo-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Prowlo Rate Limits
  slug: prowlo-com-rate-limits
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 42.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 20.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prowlo Authentication
  slug: prowlo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prowlo Domain Security
  slug: prowlo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prowlo-com
tags:
- Company
- Artificial Intelligence
- Social Data
- Reddit
- X
- MCP
website: https://prowlo.com/
---
