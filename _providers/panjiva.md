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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/panjiva/security/panjiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panjiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://panjiva.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spglobal.com/market-intelligence/en/solutions/products/panjiva-supply-chain-intelligence
- group: start
  title: ''
  type: Login
  url: https://panjiva.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://panjiva.com/research
- group: operate
  title: ''
  type: Support
  url: https://www.spglobal.com/market-intelligence/en/info/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spglobal.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spglobal.com/en/privacy/privacy-policy-english
created: '2026-07-17'
description: Panjiva is a supply chain intelligence platform owned by S&P Global Market Intelligence that delivers data-driven insights for the global trade community. It combines global import/export shipment records with machine learning analytics to profile companies, map supply chains, benchmark competitors, surface sales leads, and assess counterparty and supply-chain risk. Panjiva covers roughly 9 million companies and more than 2 billion shipment records spanning an estimated 35% of global trade flows. Trade data is also delivered programmatically to CRM systems, quantitative models, and research workflows through S&P Global's XpressFeed data-feed service and is surfaced inside S&P Capital IQ Pro. Access is enterprise and subscription based; Panjiva does not publish a public self-serve developer API portal.
image: https://panjiva.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Panjiva
nav: Providers
network: true
overview: 'Panjiva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Global Trade, Trade Data, and Supply Chain Intelligence.


  Panjiva''s developer surface includes pricing, engineering blog, support, and 5 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panjiva/panjiva-2026-08-07T191331.png
security:
- kind: domain-security
  name: Panjiva Domain Security
  slug: panjiva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: panjiva
tags:
- Company
- Supply Chain
- Global Trade
- Trade Data
- Supply Chain Intelligence
- Data Feed
- Risk Management
- S&P Global
website: https://panjiva.com/
---
