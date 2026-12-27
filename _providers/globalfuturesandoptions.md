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
- group: other
  href: https://artifacts.apis.io/globalfuturesandoptions/hosts/globalfuturesandoptions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalfuturesandoptions-hosts.yml
- group: other
  href: https://artifacts.apis.io/globalfuturesandoptions/vendors/globalfuturesandoptions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globalfuturesandoptions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/globalfuturesandoptions/security/globalfuturesandoptions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalfuturesandoptions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/globalfuturesandoptions
created: '2026-12-02'
description: Globalfuturesandoptions is a financial services company that provides a platform for trading futures and options contracts across multiple global markets. The platform offers real-time market data, advanced order types, risk management tools, and integration capabilities for institutional and retail traders. It aims to deliver high-performance execution, regulatory compliance, and comprehensive reporting to support sophisticated trading strategies. The company focuses on transparency, security, and scalability to serve a diverse client base worldwide.
layout: provider
modified: '2026-12-02'
name: Globalfuturesandoptions
nav: Providers
network: true
overview: Globalfuturesandoptions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Trading, Futures, and Options.
random_paper: 14
score:
  band: minimal
  composite: 0.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 0.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globalfuturesandoptions/globalfuturesandoptions-2026-12-08T212516.png
security:
- kind: domain-security
  name: Globalfuturesandoptions Domain Security
  slug: globalfuturesandoptions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: globalfuturesandoptions
tags:
- Finance
- Trading
- Futures
- Options
website: https://equityzen.com/company/globalfuturesandoptions
---
