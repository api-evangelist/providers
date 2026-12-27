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
  href: https://artifacts.apis.io/morphotonics/hosts/morphotonics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morphotonics-hosts.yml
- group: other
  href: https://artifacts.apis.io/morphotonics/vendors/morphotonics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morphotonics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morphotonics.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Morphotonics
- group: auth
  href: https://artifacts.apis.io/morphotonics/security/morphotonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morphotonics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morphotonics.com/
coverage:
  checked: '2026-12-16'
  detail: Morphotonics provides hardware manufacturing services and does not expose a public API.
  evidence:
  - status: 200
    url: https://morphotonics.com/
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Morphotonics is a Dutch technology company specializing in large-area nanoimprint lithography. Founded in Veldhoven, the Netherlands, it develops and manufactures nanoimprinted components for smart glasses, displays, AR waveguides, and lenticular lenses. The company partners with global customers and suppliers, leveraging advanced NIL processes to produce nanoscale features across square‑meter scales. Morphotonics is funded in part by the European Union and aims to bring nanoimprinted products into everyday devices.
image: https://morphotonics.com/wp-content/uploads/2023/05/Morphotonics-Website.png
layout: provider
modified: '2026-12-16'
name: Morphotonics
nav: Providers
network: true
overview: Morphotonics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nanoimprint, Lithography, Augmented Reality, and Smart Glass.
random_paper: 37
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.64
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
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
  name: Morphotonics Domain Security
  slug: morphotonics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: morphotonics
tags:
- Company
- Nanoimprint
- Lithography
- Augmented Reality
- Smart Glass
website: https://morphotonics.com/
---
