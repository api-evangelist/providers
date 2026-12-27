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
  href: https://artifacts.apis.io/mesodyne/security/mesodyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesodyne-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mesodyne.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mesodyne.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.mesodyne.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mesodyne.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mesodyne.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/mesodyne/terms/mesodyne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mesodyne-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mesodyne/privacy/mesodyne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mesodyne-privacy-policy.yml
created: '2026-07-17'
description: Mesodyne is an MIT-founded engineering and manufacturing company (established 2018) that builds the LightCell, a patented thermophotovoltaic power generator which converts liquid and gaseous fuels — gasoline, diesel, propane, jet fuel, and hydrogen — directly into silent electricity with more than ten times the energy density of batteries. Designed for military, tactical, drone, and off-grid use, it operates day or night across extreme environments with low heat and emissions signatures and no routine maintenance. Mesodyne publishes no public developer API, SDK, or documentation surface; this profile captures the company identity and its domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mesodyne.png
layout: provider
modified: '2026-07-20'
name: Mesodyne
nav: Providers
network: true
overview: 'Mesodyne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Generation, Hardware, and Defense.


  Mesodyne''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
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
screenshot: https://apis.io/screenshots/mesodyne/mesodyne-2026-08-07T172628.png
security:
- kind: domain-security
  name: Mesodyne Domain Security
  slug: mesodyne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mesodyne
tags:
- Company
- Energy
- Power Generation
- Hardware
- Defense
- Cleantech
website: https://mesodyne.com/
---
