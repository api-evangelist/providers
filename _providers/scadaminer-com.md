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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SCADA Miner provides a REST API for accessing wind farm SCADA data and analytics.
  name: SCADA Miner API
  slug: scada-miner-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scadaminer-com/llms/scadaminer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scadaminer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scadaminer-com/well-known/scadaminer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scadaminer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scadaminer-com/hosts/scadaminer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scadaminer-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scadaminer-com/security/scadaminer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scadaminer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scadaminer.com/
- group: company
  title: ''
  type: Blog
  url: https://www.scadaminer.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.scadaminer.com/system-description/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scadaminer.com/contact-pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.scadaminer.com/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.scadaminer.com/wind-farm-scada-data-analysis/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.scadaminer.com/system-description/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: SCADA Miner provides wind farm operators with advanced SCADA data analysis, forecasting, and NEM exploration tools. Their cloud‑based platform continuously retrieves operational data, identifies issues, and generates actionable reports to increase profitability and ensure grid compliance. Services include self‑forecasting, NEM price analysis, and detailed technical articles, all without requiring additional hardware.
image: https://www.scadaminer.com/wp-content/uploads/2015/10/diagram-left1.png
layout: provider
modified: '2026-11-23'
name: SCADA Miner
nav: Providers
network: true
overview: 'SCADA Miner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Wind, SCADA, Data Analytics, and Cloud.


  SCADA Miner''s developer surface includes engineering blog, documentation, pricing, support, getting-started guide, and 5 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 13.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SCADA Miner Domain Security
  slug: scadaminer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scadaminer-com
tags:
- Energy
- Wind
- SCADA
- Data Analytics
- Cloud
website: https://www.scadaminer.com/
---
