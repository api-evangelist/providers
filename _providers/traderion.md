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
  href: https://artifacts.apis.io/traderion/security/traderion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traderion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traderion.com
- group: agent
  href: https://artifacts.apis.io/traderion/llms/traderion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traderion-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/traderionalpha
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/10130393/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Traderion/
created: '2026-07-17'
description: Traderion is a fintech company that combines technology and gamification to build digital learning platforms for banks and financial institutions. Its products include a gamified sales and trading simulator covering equities, FX, bonds, and commodities with AI-powered feedback, a MiFID II regulatory-compliance training platform built as a virtual simulated bank, and a risk-profiling platform for identifying and detecting risky behavioral patterns within organizations. A Seedcamp portfolio company, Traderion does not currently publish a public developer portal or API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/traderion.png
layout: provider
modified: '2026-07-21'
name: Traderion
nav: Providers
network: true
overview: Traderion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trading, Training, and Simulation.
random_paper: 8
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/traderion/traderion-2026-09-02T164057.png
security:
- kind: domain-security
  name: Traderion Domain Security
  slug: traderion-domain-security
  summary_line: TLSv1.3
slug: traderion
tags:
- Company
- Fintech
- Trading
- Training
- Simulation
- Compliance
- Risk Management
- Financial Markets
website: https://traderion.com
---
