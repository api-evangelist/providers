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
  href: https://artifacts.apis.io/cellcentric/hosts/cellcentric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellcentric-hosts.yml
- group: other
  href: https://artifacts.apis.io/cellcentric/vendors/cellcentric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellcentric-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cellcentric.net/en-us/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cellcentric.net/en-us/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cellcentric.net/en-us/news
- group: auth
  href: https://artifacts.apis.io/cellcentric/security/cellcentric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellcentric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cellcentric.net/en-us
- group: other
  href: https://artifacts.apis.io/cellcentric/privacy/cellcentric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cellcentric-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cellcentric/data-license/cellcentric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cellcentric-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: Cellcentric's website provides no developer program or API documentation, and no machine-readable contracts were discovered.
  evidence:
  - status: 0
    url: https://api.cellcentric.net/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Cellcentric is a joint venture between Daimler Truck AG and Volvo Group, founded in 2021 to develop, produce, and commercialize hydrogen fuel cell systems for heavy‑duty vehicles. The company supplies Tier‑1 fuel cell modules, aiming for climate‑neutral transport by 2050, and operates globally with sites in Germany, Canada, and beyond. It offers advanced fuel cell products such as the BZA375, supports OEMs and fleet operators, and maintains a strong portfolio of patents and partnerships across the hydrogen ecosystem.
image: https://images.prismic.io/cellcentric/ZemRSHUurf2G3Luo_cellcentric-ogImage.jpg?auto=format,compress&rect=0,18,960,504&w=2400&h=1260
layout: provider
modified: '2026-10-07'
name: Cellcentric
nav: Providers
network: true
overview: Cellcentric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fuel Cells, Heavy‑Duty Trucks, Hydrogen Powertrain, OEMS, and Fleet Operators.
random_paper: 0
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cellcentric/cellcentric-2026-11-03T123607.png
security:
- kind: domain-security
  name: Cellcentric Domain Security
  slug: cellcentric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellcentric
tags:
- Fuel Cells
- Heavy‑Duty Trucks
- Hydrogen Powertrain
- OEMS
- Fleet Operators
- Stationary Power
website: https://www.cellcentric.net/en-us
---
