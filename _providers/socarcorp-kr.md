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
  href: https://artifacts.apis.io/socarcorp-kr/hosts/socarcorp-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socarcorp-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/socarcorp-kr/vendors/socarcorp-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socarcorp-kr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/socarcorp-kr/security/socarcorp-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socarcorp-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socarcorp.kr
coverage:
  checked: '2026-12-14'
  detail: The developer portal pages are JavaScript shells that render to HTML, preventing machine‑readable extraction.
  evidence:
  - status: 200
    url: https://www.socarcorp.kr
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Socarcorp Kr is a South Korean mobility platform company offering shared electric scooters and bicycles. It operates a network of personal mobility devices across major Korean cities, providing users with convenient, app-based access to short-distance transportation solutions. The company emphasizes sustainability and flexible urban mobility, targeting commuters, tourists, and residents seeking affordable, eco-friendly travel options.
layout: provider
modified: '2026-12-14'
name: Socarcorp Kr
nav: Providers
network: true
overview: Socarcorp Kr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, South Korea, Shared Mobility, and Electric Scooters.
random_paper: 38
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Socarcorp Kr Domain Security
  slug: socarcorp-kr-domain-security
  summary_line: TLSv1.3
slug: socarcorp-kr
tags:
- Company
- Mobility
- South Korea
- Shared Mobility
- Electric Scooters
website: https://socarcorp.kr
---
