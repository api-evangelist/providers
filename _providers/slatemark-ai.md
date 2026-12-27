---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Slatemark AI platform providing market data and risk‑management tools. Documentation is at the Guides page.
  name: Slatemark API
  slug: slatemark-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/slatemark-ai/plans/slatemark-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slatemark-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slatemark-ai/llms/slatemark-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slatemark-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/slatemark-ai/well-known/slatemark-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slatemark-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/slatemark-ai/hosts/slatemark-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slatemark-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/slatemark-ai/vendors/slatemark-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slatemark-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://slatemark.ai/sign-up
- group: auth
  href: https://artifacts.apis.io/slatemark-ai/security/slatemark-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slatemark-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slatemark.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://slatemark.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://slatemark.ai/first-workflow
- group: operate
  title: ''
  type: Support
  url: https://slatemark.ai/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://slatemark.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slatemark.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slatemark.ai/privacy
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are served as HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://slatemark.ai/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Slatemark provides AI‑sourced market data and risk‑management tools for traders. Its platform lets users check event risk, position size, and how trades fit within their accounts. Features include real‑time quotes, technical analysis, option chain evaluation, and integration with brokerage accounts via a Plus subscription. The service aims to help professionals make informed decisions before executing trades, offering both free examples and paid plans for deeper insights.
image: https://slatemark.ai/brand/og-card.png
layout: provider
modified: '2026-11-24'
name: Slatemark
nav: Providers
network: true
overview: 'Slatemark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Market Data, and Risk Management.


  Slatemark''s developer surface includes signup flow, documentation, getting-started guide, support, pricing, and 9 more developer resources.'
plans:
- name: Slatemark Plans Pricing
  plan_count: 2
  slug: slatemark-ai-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 20.6
      score: 20.3
      weight: 0.15
    base: 22.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slatemark Domain Security
  slug: slatemark-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slatemark-ai
tags:
- Company
- Artificial Intelligence
- Finance
- Market Data
- Risk Management
- Trading
website: https://slatemark.ai/
---
