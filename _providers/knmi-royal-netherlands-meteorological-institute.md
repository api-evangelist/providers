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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: KNMI Data Catalogue API
  name: KNMI Data Catalogue API
  slug: knmi-data-catalogue-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/knmi-royal-netherlands-meteorological-institute/hosts/knmi-royal-netherlands-meteorological-institute-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knmi-royal-netherlands-meteorological-institute-hosts.yml
- group: other
  href: https://artifacts.apis.io/knmi-royal-netherlands-meteorological-institute/vendors/knmi-royal-netherlands-meteorological-institute-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knmi-royal-netherlands-meteorological-institute-vendors.yml
- group: build
  href: https://artifacts.apis.io/knmi-royal-netherlands-meteorological-institute/packages/knmi-royal-netherlands-meteorological-institute-packages.yml
  title: ''
  type: SDKs
  url: packages/knmi-royal-netherlands-meteorological-institute-packages.yml
- group: build
  href: https://artifacts.apis.io/knmi-royal-netherlands-meteorological-institute/packages/knmi-royal-netherlands-meteorological-institute-packages.yml
  title: ''
  type: Packages
  url: packages/knmi-royal-netherlands-meteorological-institute-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knmi.nl/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KNMI
- group: auth
  href: https://artifacts.apis.io/knmi-royal-netherlands-meteorological-institute/security/knmi-royal-netherlands-meteorological-institute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knmi-royal-netherlands-meteorological-institute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.knmi.nl/
- group: other
  href: https://artifacts.apis.io/knmi-royal-netherlands-meteorological-institute/privacy/knmi-royal-netherlands-meteorological-institute-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knmi-royal-netherlands-meteorological-institute-privacy-policy.yml
created: '2026-10-26'
description: The Royal Netherlands Meteorological Institute (KNMI) is the Dutch national weather service, providing weather forecasts, climate data, and seismology information. It operates as a public research institute, delivering data and expertise to government, businesses, and the public. The KNMI offers APIs for weather observations, forecasts, climate statistics, and earthquake data, supporting applications in agriculture, aviation, emergency management, and scientific research.
layout: provider
modified: '2026-10-26'
name: KNMI Royal Netherlands Meteorological Institute
nav: Providers
network: true
overview: 'KNMI Royal Netherlands Meteorological Institute is listed with 1 API on the [APIs.io](https://apis.io/) network: KNMI Data Catalogue API. Tagged areas include Company, Weather, Climate, Seismology, and Data.'
random_paper: 33
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 27.1
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knmi-royal-netherlands-meteorological-institute/knmi-royal-netherlands-meteorological-institute-2026-11-03T134451.png
security:
- kind: domain-security
  name: KNMI Royal Netherlands Meteorological Institute Domain Security
  slug: knmi-royal-netherlands-meteorological-institute-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: knmi-royal-netherlands-meteorological-institute
tags:
- Company
- Weather
- Climate
- Seismology
- Data
website: http://www.knmi.nl/
---
