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
  href: https://artifacts.apis.io/natel-energy/hosts/natel-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/natel-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/natel-energy/vendors/natel-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/natel-energy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.natelenergy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.natelenergy.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.natelenergy.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.natelenergy.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NatelEnergy
- group: auth
  href: https://artifacts.apis.io/natel-energy/security/natel-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natel-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.natelenergy.com
coverage:
  checked: '2026-12-16'
  detail: Natel Energy provides hardware hydropower turbines and does not expose a public software API.
  evidence:
  - status: 200
    url: https://www.natelenergy.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Natel Energy designs and manufactures high‑performance, fish‑safe hydropower turbines and provides engineering services for renewable energy projects. Based in Alameda, California, the company focuses on sustainable power generation that minimizes environmental impact, offering turbine design, fish passage testing, and consulting to help utilities and developers integrate clean energy solutions. Natel Energy’s technology aims to increase clean megawatt capacity while protecting aquatic ecosystems, and the firm engages with industry partners, research institutions, and regulatory bodies to advance fish‑safe hydropower.
image: https://cdn.prod.website-files.com/660c637d4bb1ef487b6ff473/660c637d4bb1ef487b6ff790_20230929-DSC00206_web.jpg
layout: provider
modified: '2026-12-16'
name: Natel Energy
nav: Providers
network: true
overview: Natel Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Hydro Power, Renewables, Fish Safe, and Engineering.
random_paper: 27
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 9.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Natel Energy Domain Security
  slug: natel-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: natel-energy
tags:
- Energy
- Hydro Power
- Renewables
- Fish Safe
- Engineering
website: https://www.natelenergy.com
---
