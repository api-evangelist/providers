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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/paladin-energy/hosts/paladin-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paladin-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/paladin-energy/vendors/paladin-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paladin-energy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paladin-energy/security/paladin-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paladin-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paladinenergy.com/
- group: company
  title: ''
  type: Investors
  url: https://www.paladinenergy.com/investors/
- group: company
  title: ''
  type: Newsroom
  url: https://www.paladinenergy.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.paladinenergy.com/about-paladin/leadership/
- group: operate
  title: ''
  type: Contact
  url: https://www.paladinenergy.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paladinenergy.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paladin-energy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Paladin_Energy
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/PaladinEnergy
- group: other
  href: https://artifacts.apis.io/paladin-energy/privacy/paladin-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paladin-energy-privacy-policy.yml
created: '2026-10-22'
description: Paladin Energy Limited is a global uranium producer listed on the ASX and TSX (PDN) and headquartered in Perth, Western Australia. It operates the Langer Heinrich Mine in Namibia, is developing the Patterson Lake South Project and Michelin Project in Canada (with early-stage exploration in the Athabasca Basin), and holds advanced exploration assets in Queensland and Western Australia, including Mt Isa and Manyingee. Its public website is investor and corporate information; no public developer API is published.
image: https://www.paladinenergy.com/wp-content/uploads/2025/07/logo1.svg
layout: provider
modified: '2026-10-22'
name: Paladin Energy
nav: Providers
network: true
overview: Paladin Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Mining, Uranium, and Nuclear Energy.
random_paper: 24
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paladin-energy/paladin-energy-2026-11-03T140900.png
security:
- kind: domain-security
  name: Paladin Energy Domain Security
  slug: paladin-energy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: paladin-energy
tags:
- Company
- Energy
- Mining
- Uranium
- Nuclear Energy
- Australia
- ASX
website: https://www.paladinenergy.com/
---
