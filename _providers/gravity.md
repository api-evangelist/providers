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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://gravitytechnologies.com/blog/
- group: auth
  href: https://artifacts.apis.io/gravity/security/gravity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gravity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gravity/security/gravity-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gravity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gravity/security/gravity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gravitytechnologies.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gravitytechnologies.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://gravitytechnologies.com/forms/contact
- group: auth
  href: https://artifacts.apis.io/gravity/well-known/gravity-well-known.yml
  title: ''
  type: SecurityTxt
  url: well-known/gravity-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gravity/well-known/gravity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gravity-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/gravity/terms/gravity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gravity-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/gravity/data-license/gravity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gravity-data-license.yml
created: '2026-07-17'
description: Gravity (Gravity Technologies) builds and deploys ultra-fast DC electric-vehicle charging infrastructure for dense urban environments. Its Distributed Energy Access Points (DEAPs) deliver up to five-minute charges from compact, modular hardware that requires minimal real estate and no dedicated utility upgrade, letting operators place high-power charging in garages, curbside, and fleet depots. The company was surfaced as a portfolio company of GV and Redpoint Ventures and added to the API Evangelist network for enrichment; it publishes no public developer portal, API, or SDKs at this time, so this profile captures company identity and the domain security surface rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gravity.png
layout: provider
modified: '2026-10-06'
name: Gravity
nav: Providers
network: true
overview: 'Gravity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Electric Vehicles, EV Charging, and Energy.


  Gravity''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 13.2
      score: 15.3
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravity/gravity-2026-07-25T220252.png
security:
- kind: domain-security
  name: Gravity Domain Security
  slug: gravity-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gravity Vulnerability Disclosure
  slug: gravity-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gravity
tags:
- Company
- Frontier Tech
- Electric Vehicles
- EV Charging
- Energy
- Charging Infrastructure
- Mobility
- Clean Energy
- Infrastructure
- Technology
website: https://gravitytechnologies.com
---
