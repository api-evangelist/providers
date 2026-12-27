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
- group: auth
  href: https://artifacts.apis.io/beach-energy/well-known/beach-energy-engage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beach-energy-engage-security.txt
- group: agent
  href: https://artifacts.apis.io/beach-energy/well-known/beach-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beach-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/beach-energy/hosts/beach-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beach-energy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/beach-energy/security/beach-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beach-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beachenergy.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beachenergy.com.au/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://beachenergy.com.au/media/
- group: operate
  title: ''
  type: Support
  url: https://beachenergy.com.au/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://beachenergy.com.au/work-at-beach-energy/
- group: operate
  title: ''
  type: Community
  url: https://engage.beachenergy.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/beach-energy-ltd
- group: other
  href: https://artifacts.apis.io/beach-energy/privacy/beach-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beach-energy-privacy-policy.yml
created: '2026-10-21'
description: Beach Energy is an ASX-listed oil and natural gas exploration and production company headquartered in Adelaide, South Australia, with operations in the Cooper Basin, Perth Basin, Bass Basin, Otway Basin and Taranaki Basin (New Zealand). Its public website, beachenergy.com.au, covers its operations, key projects (such as Waitsia Gas Project Stage 2 and Moomba CCS), investor information, sustainability reporting and media releases, and it runs a community engagement site at engage.beachenergy.com.au. No public developer portal or API documentation was found on its own site.
image: https://beachenergy.com.au/wp-content/uploads/2018/10/cropped-Kupe-Aerial-from-Sea.jpg
layout: provider
modified: '2026-10-21'
name: Beach Energy
nav: Providers
network: true
overview: 'Beach Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Oil and Gas, Natural Gas, and Exploration and Production.


  Beach Energy''s developer surface includes support and 11 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.2
      score: 10.6
      weight: 0.15
    base: 10.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 60.7
    operational_transparency: 9.5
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
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beach-energy/beach-energy-2026-11-03T121615.png
security:
- kind: domain-security
  name: Beach Energy Domain Security
  slug: beach-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beach-energy
tags:
- Company
- Energy
- Oil and Gas
- Natural Gas
- Exploration and Production
- Australia
- ASX Listed
- Carbon Capture and Storage
website: https://beachenergy.com.au/
---
