---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tradeflow/well-known/tradeflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradeflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradeflow/hosts/tradeflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tradeflow-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tradeflow/security/tradeflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradeflowai.com/
- group: company
  title: ''
  type: About
  url: https://www.tradeflowai.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.tradeflowai.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.tradeflowai.com/news
- group: start
  title: ''
  type: Demo
  url: https://www.tradeflowai.com/scheduledemo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/64303847
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/64303847
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradeflowai/
created: '2026-12-24'
description: TradeFlow (TradeFlow, Inc., New York, NY) is a Y Combinator-backed company that builds AI-powered software to facilitate trade settlement for financial firms. Its AI agents process post-trade data in any format, reconcile it against a firm's own systems, and handle exceptions automatically, with the stated mission of revolutionizing post-trade operations so firms can do more with less. TradeFlow sells through demos and direct contact and does not publish a public API, developer portal or API documentation on its website.
image: https://framerusercontent.com/assets/z5TsEJ4sJ5LBBzuYwAoRFn4ocSY.png
layout: provider
modified: '2026-12-24'
name: TradeFlow
nav: Providers
network: true
overview: 'TradeFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Post-Trade, Trade Settlement, and Reconciliation.


  TradeFlow''s developer surface includes support and 10 more developer resources.'
plans:
- name: TradeFlow Plans Pricing
  plan_count: 0
  slug: tradeflow-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: TradeFlow Rate Limits
  slug: tradeflow-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TradeFlow Domain Security
  slug: tradeflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradeflow
tags:
- Company
- Financial Services
- Post-Trade
- Trade Settlement
- Reconciliation
- Artificial Intelligence
- AI Agents
- Fintech
website: https://www.tradeflowai.com/
---
