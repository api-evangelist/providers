---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/evaa-sg/hosts/evaa-sg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evaa-sg-hosts.yml
- group: other
  href: https://artifacts.apis.io/evaa-sg/vendors/evaa-sg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evaa-sg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evaa-sg/security/evaa-sg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evaa-sg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evaa.sg/
coverage:
  checked: '2026-11-07'
  detail: The provider's website is public but offers no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.evaa.sg/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EVAA is an AI research and ventures company based in Singapore, building avatar agents, enterprise AI, and consumer research for the Global South. They aim to create innovative AI solutions that do not yet exist, focusing on food tech, health tech, and other emerging sectors to empower the Global South with cutting‑edge technology.
image: https://www.evaa.sg/brand/evaa-logo.png
layout: provider
modified: '2026-11-07'
name: EVAA
nav: Providers
network: true
overview: EVAA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Singapore, Avatar Agents, Enterprise AI, and Global South.
plans:
- name: EVAA Plans Pricing
  plan_count: 0
  slug: evaa-sg-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: EVAA Rate Limits
  slug: evaa-sg-rate-limits
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 20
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EVAA Authentication
  slug: evaa-sg-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EVAA Domain Security
  slug: evaa-sg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evaa-sg
tags:
- Artificial Intelligence
- Singapore
- Avatar Agents
- Enterprise AI
- Global South
- Research
- Ventures
website: https://www.evaa.sg/
---
