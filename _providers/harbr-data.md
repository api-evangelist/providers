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
- description: Harbr provides a data marketplace and exchange platform for external data sharing and governance.
  name: Harbr Data API
  slug: harbr-data-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/harbr-data/hosts/harbr-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harbr-data-hosts.yml
- group: auth
  href: https://artifacts.apis.io/harbr-data/security/harbr-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbr-data-domain-security.yml
created: '2026-11-29'
description: Harbr Data is a health venture firm that invests in and supports digital health and deep‑tech startups. The team provides capital, strategic guidance, and operational expertise to accelerate founders building innovative healthcare solutions. Harbr backs early‑stage companies, offering up to £150k via its syndicate SPV, and leverages a network of investors, industry experts, and partners to drive growth and market access. Their mission is to improve lives by fostering disruptive health models and supporting founders through product, strategy, and market challenges.
layout: provider
modified: '2026-11-29'
name: Harbr Data
nav: Providers
network: true
overview: Harbr Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Venture, Investment, and Digital Health.
random_paper: 22
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Harbr Data Domain Security
  slug: harbr-data-domain-security
  summary_line: TLSv1.3 · DMARC
slug: harbr-data
tags:
- Company
- Health
- Venture
- Investment
- Digital Health
- Deep Tech
---
