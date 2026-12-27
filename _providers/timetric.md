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
  href: https://artifacts.apis.io/timetric/security/timetric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timetric-domain-security.yml
- group: company
  title: Website (historical, redirects to GlobalData)
  type: Website
  url: https://www.timetric.com
- group: build
  href: https://artifacts.apis.io/timetric/packages/timetric-packages.yml
  title: Timetric Packages
  type: Packages
  url: packages/timetric-packages.yml
- group: agent
  href: https://artifacts.apis.io/timetric/well-known/timetric-well-known.yml
  title: Timetric Well-Known Endpoints
  type: WellKnown
  url: well-known/timetric-well-known.yml
- group: agent
  href: https://artifacts.apis.io/timetric/llms/timetric-llms.txt
  title: Timetric llms.txt
  type: LLMsTxt
  url: llms/timetric-llms.txt
- group: build
  title: Timetric on GitHub (historical open source)
  type: GitHubOrganization
  url: https://github.com/timetric
created: '2026-07-17'
description: Timetric was a London-based data platform founded in 2008 for publishing, analysing, and performing calculations on large quantities of time-varying statistical data, later providing online market data, analysis, and advisory services to the insurance, construction, and infrastructure sectors. The Timetric Platform exposed an API with OAuth and API-token authentication for creating and updating time series. Timetric was acquired by GlobalData in March 2018 and timetric.com now redirects to globaldata.com; the company no longer operates independently.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/timetric.png
layout: provider
modified: '2026-09-15'
name: Timetric
nav: Providers
network: true
overview: Timetric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Time Series, Analytics, and Market Research.
random_paper: 25
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/timetric/timetric-2026-09-02T163801.png
security:
- kind: domain-security
  name: Timetric Domain Security
  slug: timetric-domain-security
  summary_line: TLSv1.3 · HSTS
slug: timetric
tags:
- Company
- Data
- Time Series
- Analytics
- Market Research
- Financial Data
- Defunct
website: https://www.timetric.com
---
