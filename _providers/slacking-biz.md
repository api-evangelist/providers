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
api_count: 1
apis:
- description: SEC EDGAR Financial Data API — Health scores, sentiment, financial statements, insider trades, and more.
  name: slacking.biz API
  slug: slacking-biz-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/slacking-biz/conformance/slacking-biz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slacking-biz-conformance.yml
- group: other
  href: https://artifacts.apis.io/slacking-biz/hosts/slacking-biz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slacking-biz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/slacking-biz/security/slacking-biz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slacking-biz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slacking.biz/
- group: docs
  title: ''
  type: APIReference
  url: https://slacking.biz/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://slacking.biz/signup
- group: company
  title: ''
  type: Blog
  url: https://slacking.biz/alerts
- group: start
  title: ''
  type: SignUp
  url: https://slacking.biz/signup
- group: start
  title: ''
  type: Login
  url: https://slacking.biz/login
- group: operate
  title: ''
  type: StatusPage
  url: https://slacking.biz/status
created: '2026-10-31'
description: Slacking Biz provides a financial data API that aggregates market, company, and economic indicators. The platform offers real-time and historical data streams, customizable dashboards, and integration tools for developers building fintech applications, investment analytics, and business intelligence solutions. It emphasizes secure access, comprehensive documentation, and flexible pricing plans for startups to enterprises.
layout: provider
modified: '2026-10-31'
name: slacking-biz
nav: Providers
network: true
overview: 'slacking-biz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Data API, SEC Filings, Company Health Scores, Insider Trading, and Sentiment Analysis.


  slacking-biz''s developer surface includes API reference, getting-started guide, engineering blog, signup flow, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 12.1
      score: 4.9
      weight: 0.15
    base: 10.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 62.5
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slacking-biz/slacking-biz-2026-11-03T143322.png
security:
- kind: domain-security
  name: slacking-biz Domain Security
  slug: slacking-biz-domain-security
  summary_line: no transport/DNS hardening detected
slug: slacking-biz
tags:
- Financial Data API
- SEC Filings
- Company Health Scores
- Insider Trading
- Sentiment Analysis
- Financial Statements
- Stock Screener
- Industry Comparison
website: https://slacking.biz/
---
