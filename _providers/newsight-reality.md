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
  href: https://artifacts.apis.io/newsight-reality/hosts/newsight-reality-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newsight-reality-hosts.yml
- group: other
  href: https://artifacts.apis.io/newsight-reality/vendors/newsight-reality-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newsight-reality-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://newsightreality.com/press
- group: other
  title: ''
  type: Leadership
  url: https://newsightreality.com/team
- group: auth
  href: https://artifacts.apis.io/newsight-reality/security/newsight-reality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsight-reality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newsightreality.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://newsightreality.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: NewSight Reality provides augmented reality solutions for enterprise and consumer markets, focusing on high‑performance, low‑power AR hardware and software platforms. The company offers a suite of APIs enabling developers to integrate spatial mapping, object recognition, and real‑time collaboration into their applications. Their platform emphasizes scalability, security, and cross‑device compatibility, supporting a range of AR headsets and mobile devices.
image: http://static1.squarespace.com/static/5f3372ae3d2950316010ca2d/t/65f614dc3ad2fe762d5376ef/1710626012202/Screenshot+2024-03-06+at+9.40.38%E2%80%AFAM.png?format=1500w
layout: provider
modified: '2026-12-16'
name: NewSight Reality
nav: Providers
network: true
overview: NewSight Reality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Augmented Reality, Enterprise, Consumer, and Spatial Mapping.
random_paper: 0
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NewSight Reality Domain Security
  slug: newsight-reality-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newsight-reality
tags:
- Augmented Reality
- Enterprise
- Consumer
- Spatial Mapping
website: https://newsightreality.com/
---
