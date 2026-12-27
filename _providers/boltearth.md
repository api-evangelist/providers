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
  href: https://artifacts.apis.io/boltearth/security/boltearth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boltearth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bolt.earth
- group: company
  title: ''
  type: Blog
  url: https://bolt.earth/blog
- group: operate
  title: ''
  type: Support
  url: https://bolt.earth/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bolt.earth/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bolt.earth/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/boltearth/terms/boltearth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boltearth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boltearth/privacy/boltearth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boltearth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boltearth/eligibility/boltearth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boltearth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/boltearth/data-license/boltearth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boltearth-data-license.yml
created: '2026-07-17'
description: Bolt.Earth operates what it describes as India's largest EV charging network, with more than 100,000 charging points deployed across 2,100+ cities. The company sells EV charging hardware (3.3kW smart sockets for 2/3/4-wheelers, AC chargers from 7.4kW to 22kW, and DC fast chargers from 30kW to 240kW) alongside a Charging Management System (CMS) for operators and a consumer mobile app for locating, booking, and paying for charging sessions. Services span site assessment, installation, KYC onboarding, charger activation, remote firmware updates, and 24/7 support for individuals, RWAs, enterprises, fleet operators, hospitality venues, highways, and government agencies. Bolt.Earth is backed by Version One Ventures and is tracked in the API Evangelist network as an energy-sector company profile. No public developer API portal or OpenAPI definition was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boltearth.png
layout: provider
modified: '2026-07-18'
name: Bolt.Earth
nav: Providers
network: true
overview: 'Bolt.Earth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Vehicles, EV Charging, and Charging Infrastructure.


  Bolt.Earth''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 13.2
      score: 10.9
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boltearth/boltearth-2026-07-25T203543.png
security:
- kind: domain-security
  name: Bolt.Earth Domain Security
  slug: boltearth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: boltearth
tags:
- Company
- Energy
- Electric Vehicles
- EV Charging
- Charging Infrastructure
- Clean Energy
- Mobility
- India
website: https://bolt.earth
---
