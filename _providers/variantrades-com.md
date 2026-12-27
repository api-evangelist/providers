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
    cli: half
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing trading data and user profile information.
  name: VarianTrade GraphQL API
  slug: variantrade-graphql-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/variantrades-com/plans/variantrades-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/variantrades-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/variantrades-com/cli/variantrades-com-cli.yml
  title: ''
  type: CLI
  url: cli/variantrades-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/variantrades-com/well-known/variantrades-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/variantrades-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/variantrades-com/hosts/variantrades-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/variantrades-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/variantrades-com/vendors/variantrades-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/variantrades-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.variantrades.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.variantrades.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.variantrades.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.variantrades.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.variantrades.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.variantrades.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.variantrades.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/variantrades-com/security/variantrades-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/variantrades-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.variantrades.com/
created: '2026-11-27'
description: VarianTrade provides algorithmic trading signals delivered via Telegram, integrating with MetaTrader 5 and various brokers. The service scans multiple markets, filters setups based on risk and trend analysis, and sends actionable trade entries, stops, and targets directly to users. It emphasizes risk-controlled execution, independent signal review, and offers both free and paid plans with customizable limits.
image: https://variantrades.com/og-card.png
layout: provider
modified: '2026-11-27'
name: VarianTrade
nav: Providers
network: true
overview: 'VarianTrade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Algorithmic, Telegram, and Finance.


  VarianTrade''s developer surface includes CLI, pricing, documentation, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: VarianTrade Plans Pricing
  plan_count: 6
  slug: variantrades-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 20.6
      score: 20.7
      weight: 0.15
    base: 25.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VarianTrade Domain Security
  slug: variantrades-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: variantrades-com
tags:
- Company
- Trading
- Algorithmic
- Telegram
- Finance
website: https://www.variantrades.com/
---
