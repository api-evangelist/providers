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
  href: https://artifacts.apis.io/intramotev/hosts/intramotev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intramotev-hosts.yml
- group: other
  href: https://artifacts.apis.io/intramotev/vendors/intramotev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intramotev-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://intramotev.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intramotev
- group: auth
  href: https://artifacts.apis.io/intramotev/security/intramotev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intramotev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intramotev.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://intramotev.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Intramotev is a technology company building autonomous battery‑electric freight railcars using its TugVolt retrofit kits. The kits transform existing railcars into self‑driving, zero‑emission assets, eliminating the need for locomotives in yard switching and long‑haul operations. Based in St. Louis, Missouri, Intramotev focuses on sustainable freight solutions, offering engineering, integration, and support services to rail operators worldwide.
image: https://cdn.prod.website-files.com/6a5e6f873cf14fa6553942b3/6ac3e848a272cdeb694c7759_Slide%2016_9%20-%2094%20(4).png
layout: provider
modified: '2026-12-04'
name: Intramotev
nav: Providers
network: true
overview: Intramotev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous, Freight, Battery Electric, and Rail.
random_paper: 17
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/intramotev/intramotev-2026-12-08T221019.png
security:
- kind: domain-security
  name: Intramotev Domain Security
  slug: intramotev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intramotev
tags:
- Company
- Autonomous
- Freight
- Battery Electric
- Rail
website: https://intramotev.com/
---
