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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/datanode/hosts/datanode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datanode-hosts.yml
- group: auth
  href: https://artifacts.apis.io/datanode/security/datanode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datanode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datanodelabs.com/
created: '2026-12-15'
description: DataNode, Inc. is a Y Combinator-backed company building a foundation model for commodity markets. Its model learns how real-world events -- storms closing ports, refineries going offline, short harvests -- move prices and risk, drawing on observations from land, sea and orbit across production, transport, storage, processing, distribution and demand. It returns full distributions of prices and risk as forecasts that companies can feed into risk systems, trading models and AI agents. Access is currently by request; no public API, documentation or developer portal is published on its site.
image: https://framerusercontent.com/images/E75nD7RiXfmKUAjlr9YRYbOoI74.png
layout: provider
modified: '2026-12-15'
name: DataNode
nav: Providers
network: true
overview: DataNode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commodities, Forecasting, Foundation Models, and Artificial Intelligence.
plans:
- name: DataNode Plans Pricing
  plan_count: 0
  slug: datanode-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: DataNode Rate Limits
  slug: datanode-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DataNode Domain Security
  slug: datanode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datanode
tags:
- Company
- Commodities
- Forecasting
- Foundation Models
- Artificial Intelligence
- Risk Management
- Trading
website: https://datanodelabs.com/
---
