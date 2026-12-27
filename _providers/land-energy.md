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
  href: https://artifacts.apis.io/land-energy/hosts/land-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/land-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/land-energy/vendors/land-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/land-energy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.land-energy.com/news/
- group: auth
  href: https://artifacts.apis.io/land-energy/security/land-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/land-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.land-energy.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landenergy-cdn-1.s3.eu-west-2.amazonaws.com/wp-content/uploads/2026/04/28104009/New-2026-Privacy-Cookies-Policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landenergy-cdn-1.s3.eu-west-2.amazonaws.com/wp-content/uploads/2023/09/08072939/new-terms-and-conditions.pdf
- group: other
  title: ''
  type: ReturnsPolicy
  url: https://landenergy-cdn-1.s3.eu-west-2.amazonaws.com/wp-content/uploads/2019/02/14151449/Returns-Policy.pdf
- group: operate
  title: ''
  type: ModernSlaveryStatement
  url: https://www.land-energy.com/modern-slavery-and-human-trafficking/
coverage:
  checked: '2026-12-05'
  detail: The provider's website provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.land-energy.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Land Energy is the UK’s largest manufacturer of sustainably produced wood pellets, briquettes and natural fungi‑filled fertilisers. Founded in 2006, the company turns responsibly sourced British timber into clean heat, healthy soil and natural animal care products for homes, businesses and farms across the country. Their closed‑loop supply chain emphasizes ultra‑low carbon footprints, forest replanting and compliance with ENplus A1, BSL and RHI standards, delivering sustainable energy solutions and supporting environmental stewardship.
image: https://www.land-energy.com/wp-content/uploads/2020/01/Truck-wide-4.jpg
layout: provider
modified: '2026-12-05'
name: LAND Energy
nav: Providers
network: true
overview: LAND Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Cleantech, Manufacturing, and Sustainability.
random_paper: 30
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 9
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/land-energy/land-energy-2026-12-08T223902.png
security:
- kind: domain-security
  name: LAND Energy Domain Security
  slug: land-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: land-energy
tags:
- Company
- Energy
- Cleantech
- Manufacturing
- Sustainability
website: https://www.land-energy.com/
---
