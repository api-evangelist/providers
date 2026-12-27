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
  href: https://artifacts.apis.io/bouygues-construction/hosts/bouygues-construction-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bouygues-construction-hosts.yml
- group: other
  href: https://artifacts.apis.io/bouygues-construction/vendors/bouygues-construction-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bouygues-construction-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.bouygues-construction.com/en
- group: company
  title: ''
  type: About
  url: https://www.bouygues-construction.com/en/about-us/who-we-are
- group: company
  title: ''
  type: Careers
  url: https://careers.bouygues-construction.com/?locale=en_GB
- group: operate
  title: ''
  type: Contact
  url: https://www.bouygues-construction.com/en/contact-us/you-have-a-project
- group: auth
  href: https://artifacts.apis.io/bouygues-construction/security/bouygues-construction-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bouygues-construction-domain-security.yml
coverage:
  checked: '2026-11-24'
  detail: Bouygues Construction is a building and civil-works contractor whose site lists sectors, projects and contact forms with no developer portal; api.bouygues-construction.com returns 404 and no OpenAPI/llms.txt is served.
  evidence:
  - status: 200
    url: https://www.bouygues-construction.com/en
  - status: 404
    url: https://api.bouygues-construction.com/
  reason: not-a-software-company
  state: none
created: '2026-11-24'
description: Bouygues Construction ("Building for life") is the building and civil works subsidiary of the French Bouygues group, designing, building and renovating projects worldwide including nuclear facilities, data centers, airports, university hospitals, luxury hotels and tunnels. It publishes no public developer program, API documentation or machine-readable contract; it was surfaced via the apidays Paris 2026 harvest.
image: https://img.uniform.global/p/8N2LaxYPRR2WhJJjXgEgCw/WAXY2Xu6SzKnZlCBN10-kA-Logo-BYCN.png
layout: provider
modified: '2026-11-24'
name: Bouygues Construction
nav: Providers
network: true
overview: Bouygues Construction is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Civil Engineering, Infrastructure, and France.
random_paper: 11
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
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
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bouygues Construction Domain Security
  slug: bouygues-construction-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bouygues-construction
tags:
- Company
- Construction
- Civil Engineering
- Infrastructure
- France
- Buildings
website: https://www.bouygues-construction.com/en
---
