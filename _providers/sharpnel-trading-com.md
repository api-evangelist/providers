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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sharpnel Trading Agentic Access
  operation_count: 4
  slug: sharpnel-trading-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Public read‑only API providing dealer‑gamma levels, graded records and a paper‑trading desk.
  name: Sharpnel Trading API
  slug: sharpnel-trading-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/sharpnel-trading-com/agentic-access/sharpnel-trading-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sharpnel-trading-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sharpnel-trading-com/plans/sharpnel-trading-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharpnel-trading-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sharpnel-trading-com/rules/sharpnel-trading-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sharpnel-trading-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/sharpnel-trading-com/changelog/sharpnel-trading-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sharpnel-trading-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/sharpnel-trading-com/conformance/sharpnel-trading-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharpnel-trading-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharpnel-trading-com/llms/sharpnel-trading-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharpnel-trading-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sharpnel-trading-com/hosts/sharpnel-trading-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharpnel-trading-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sharpnel-trading-com/vendors/sharpnel-trading-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sharpnel-trading-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sharpnel-trading.com/press
- group: start
  title: ''
  type: Login
  url: https://www.sharpnel-trading.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sharpnel-trading.com/changelog
- group: auth
  href: https://artifacts.apis.io/sharpnel-trading-com/security/sharpnel-trading-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharpnel-trading-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharpnel-trading.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sharpnel-trading.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sharpnel-trading.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sharpnel-trading.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sharpnel-trading.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sharpnel-trading.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sharpnel-trading.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sharpnel-trading.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.sharpnel-trading.com/contact
created: '2026-11-24'
description: Sharpnel Trading provides a professional trading terminal platform that offers live market data, correlation analysis, gamma and flow insights, and customizable levels for traders. Built by a solo developer, the service emphasizes transparency with a public changelog and a focus on institutional‑grade tools for both retail and professional users. The platform includes features such as market rotation tracking, dealer positioning, and off‑exchange flow monitoring, aiming to fill a long‑standing gap in the trading terminal market.
image: https://www.sharpnel-trading.com/images/og-coin-2026-08-27.jpg
layout: provider
modified: '2026-11-24'
name: Sharpnel Trading
nav: Providers
network: true
overview: 'Sharpnel Trading is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, Trading Platform, Analytics, desktop terminal, and Options Analytics.


  The Sharpnel Trading catalog on APIs.io includes 1 Spectral governance ruleset.


  Sharpnel Trading''s developer surface includes changelog, documentation, getting-started guide, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Sharpnel Trading Plans Pricing
  plan_count: 7
  slug: sharpnel-trading-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Sharpnel Trading API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: sharpnel-trading-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sharpnel Trading Domain Security
  slug: sharpnel-trading-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sharpnel-trading-com
tags:
- Market Data
- Trading Platform
- Analytics
- desktop terminal
- Options Analytics
- Prop Firms
website: https://sharpnel-trading.com/
---
