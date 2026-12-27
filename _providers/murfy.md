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
  href: https://artifacts.apis.io/murfy/hosts/murfy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/murfy-hosts.yml
- group: other
  href: https://artifacts.apis.io/murfy/vendors/murfy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/murfy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://murfy.fr/mentions-legales-cgu
- group: company
  title: ''
  type: Blog
  url: https://murfy.fr/blog
- group: auth
  href: https://artifacts.apis.io/murfy/security/murfy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murfy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.murfy.fr
coverage:
  checked: '2026-12-16'
  detail: No public API contract discovered; attempts to fetch OpenAPI spec at https://api.murfy.fr/openapi.json returned empty.
  evidence:
  - status: 0
    url: https://api.murfy.fr/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Murfy provides home appliance repair, heating and air‑conditioning maintenance, and solar installation services across France. With over 500 000 households supported, they promise same‑day appointments and employ salaried technicians to ensure reliable, professional service. Their platform connects customers with qualified specialists for quick, trustworthy repairs and installations.
image: https://cdn.prod.website-files.com/68c196413a3490911c5220ef/6acf86b85da195f3a196aa6a_Cover_Metadata_Multi.png
layout: provider
modified: '2026-12-16'
name: Murfy
nav: Providers
network: true
overview: 'Murfy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Repair, Heating, Air Conditioning, Solar Installation, and France.


  Murfy''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Murfy Domain Security
  slug: murfy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: murfy
tags:
- Home Repair
- Heating
- Air Conditioning
- Solar Installation
- France
website: https://www.murfy.fr
---
