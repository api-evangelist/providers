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
  href: https://artifacts.apis.io/swiatlowodotwarty/hosts/swiatlowodotwarty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiatlowodotwarty-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.swiatlowodotwarty.pl/kategoria/blog/
- group: auth
  href: https://artifacts.apis.io/swiatlowodotwarty/security/swiatlowodotwarty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiatlowodotwarty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiatlowodotwarty.pl
coverage:
  checked: '2026-12-14'
  detail: The provider offers wholesale broadband services and does not expose a public API.
  evidence:
  - status: 404
    url: https://api.swiatlowodotwarty.pl/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-14'
description: Polski Światłowód Otwarty (PSO) is a wholesale broadband operator in Poland, providing open‑access fiber‑optic internet to over 5.2 million households across 16 voivodeships. The company is backed by investors P4 sp. z o.o., the iliad Group, and InfraVia Capital Partners, and aims to expand coverage to more than 6 million households. PSO focuses on building digital infrastructure, fostering teamwork, and delivering reliable high‑speed connectivity for homes and businesses.
layout: provider
modified: '2026-12-14'
name: Polski Światłowód Otwarty
nav: Providers
network: true
overview: 'Polski Światłowód Otwarty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Internet, Broadband, Poland, Wholesale, and Fiber.


  Polski Światłowód Otwarty''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.29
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
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Polski Światłowód Otwarty Domain Security
  slug: swiatlowodotwarty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiatlowodotwarty
tags:
- Internet
- Broadband
- Poland
- Wholesale
- Fiber
website: https://swiatlowodotwarty.pl
---
