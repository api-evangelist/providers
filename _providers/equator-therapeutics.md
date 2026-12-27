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
  href: https://artifacts.apis.io/equator-therapeutics/hosts/equator-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equator-therapeutics-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://equatortherapeutics.com/team/simon-vu-ph-d/
- group: auth
  href: https://artifacts.apis.io/equator-therapeutics/security/equator-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equator-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equatortherapeutics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equatortherapeutics.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/equator-therapeutics/
created: '2026-12-15'
description: Equator Therapeutics, Inc. is a St. Louis, Missouri biotechnology company (Y Combinator-backed) developing a first-in-class drug that pharmacologically stimulates mitochondrial thermogenesis, the body's natural heat production, to achieve sustained weight loss and reverse obesity and metabolic disorders. Its science builds on measuring the electrical currents mitochondria use to generate heat and on high-throughput assays for thermogenic compounds. It publishes no public API or developer documentation.
image: https://equatortherapeutics.com/app/uploads/2021/06/logo.svg
layout: provider
modified: '2026-12-15'
name: Equator Therapeutics
nav: Providers
network: true
overview: Equator Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Obesity, and Metabolic Disorders.
random_paper: 31
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Equator Therapeutics Domain Security
  slug: equator-therapeutics-domain-security
  summary_line: TLSv1.3
slug: equator-therapeutics
tags:
- Company
- Biotechnology
- Drug Discovery
- Obesity
- Metabolic Disorders
- Mitochondria
- Thermogenesis
- Pharmaceuticals
website: https://equatortherapeutics.com/
---
