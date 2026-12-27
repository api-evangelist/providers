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
  band: agent-aware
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public JSON API providing MTG finance signals such as movers, all-time-high breaks, and box EV rankings. No authentication required.
  name: SpellBook Finance API
  slug: spellbook-finance-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/spellbook-finance-com/rate-limits/spellbook-finance-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spellbook-finance-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spellbook-finance-com/plans/spellbook-finance-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spellbook-finance-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/spellbook-finance-com/llms/spellbook-finance-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spellbook-finance-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/spellbook-finance-com/well-known/spellbook-finance-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spellbook-finance-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spellbook-finance-com/hosts/spellbook-finance-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spellbook-finance-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spellbook-finance-com/vendors/spellbook-finance-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spellbook-finance-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spellbook-finance.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spellbook-finance.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://spellbook-finance.com/pricing
- group: start
  title: ''
  type: Login
  url: https://spellbook-finance.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://spellbook-finance.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spellbook-finance.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://spellbook-finance.com/releases
- group: company
  title: ''
  type: Blog
  url: https://spellbook-finance.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://spellbook-finance.com/agent/install
- group: auth
  href: https://artifacts.apis.io/spellbook-finance-com/security/spellbook-finance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spellbook-finance-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spellbook-finance.com/
created: '2026-11-25'
description: SpellBook Finance provides trading‑card research, pricing and inventory‑management tools for card sellers and collectors. Users can compare market prices, automate listings across marketplaces, set price alerts, and track the value of their collections within a single free workspace.
image: https://spellbook-finance.com/og-default.png
layout: provider
modified: '2026-11-25'
name: SpellBook Finance
nav: Providers
network: true
overview: 'SpellBook Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading Cards, Research Tools, Pricing, and Collector Tools.


  SpellBook Finance''s developer surface includes pricing, documentation, changelog, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: SpellBook Finance Plans Pricing
  plan_count: 4
  slug: spellbook-finance-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: SpellBook Finance Rate Limits
  slug: spellbook-finance-com-rate-limits
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 29.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SpellBook Finance Domain Security
  slug: spellbook-finance-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spellbook-finance-com
tags:
- Trading Cards
- Research Tools
- Pricing
- Collector Tools
website: https://spellbook-finance.com/
---
