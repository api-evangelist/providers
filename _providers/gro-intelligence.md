---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only REST API over the Gro ontology and its agricultural, climate and trade time series. Every operation was an HTTP GET under /v2/, authenticated with a bearer token issued from the Gro web appl
  name: Gro Intelligence API (retired)
  slug: gro-intelligence-api-retired
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/gro-intelligence/hosts/gro-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gro-intelligence-hosts.yml
- group: build
  href: https://artifacts.apis.io/gro-intelligence/integrations/gro-intelligence-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gro-intelligence-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gro-intelligence/vendors/gro-intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gro-intelligence-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://gro-intelligence.com
- group: docs
  title: ''
  type: Documentation
  url: https://gro.readthedocs.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gro-intelligence
- group: build
  href: https://artifacts.apis.io/gro-intelligence/packages/gro-intelligence-packages.yml
  title: ''
  type: Packages
  url: packages/gro-intelligence-packages.yml
- group: build
  href: https://artifacts.apis.io/gro-intelligence/packages/gro-intelligence-packages.yml
  title: ''
  type: SDKs
  url: packages/gro-intelligence-packages.yml
- group: build
  href: https://artifacts.apis.io/gro-intelligence/cli/gro-intelligence-cli.yml
  title: ''
  type: CLI
  url: cli/gro-intelligence-cli.yml
- group: auth
  href: https://artifacts.apis.io/gro-intelligence/authentication/gro-intelligence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gro-intelligence-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gro-intelligence/rate-limits/gro-intelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gro-intelligence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gro-intelligence/plans/gro-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gro-intelligence-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gro-intelligence/errors/gro-intelligence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gro-intelligence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gro-intelligence/lifecycle/gro-intelligence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gro-intelligence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gro-intelligence/conventions/gro-intelligence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gro-intelligence-conventions.yml
- group: design
  href: https://artifacts.apis.io/gro-intelligence/conformance/gro-intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gro-intelligence-conformance.yml
- group: design
  href: https://artifacts.apis.io/gro-intelligence/data-model/gro-intelligence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gro-intelligence-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gro-intelligence/changelog/gro-intelligence-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gro-intelligence-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gro-intelligence/security/gro-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gro-intelligence-domain-security.yml
coverage:
  checked: '2026-10-20'
  detail: Gro Intelligence ceased operations in spring 2024 and was liquidated (IP acquired by Almanac, November 2024); its API host api.gro-intelligence.com, developer portal developers.gro-intelligence.com and app host app.gro-intelligence.com all return NXDOMAIN, and gro-intelligence.com is now a parked GoDaddy lander that answers HTTP 200 with the same 114-byte redirect body for every path including /openapi.json and /.well-known/agent-card.json. STEP 0b contract discovery was still run in full; the profile is built from the surfaces that survive — the company's public GitHub organization, the first-party MIT-licensed groclient library, its dated GitHub releases, and the PyPI/conda-forge listings. No OpenAPI, GraphQL SDL, MCP server or A2A agent card was ever published by this company.
  evidence:
  - status: 0
    url: https://api.gro-intelligence.com/openapi.json
  - status: 0
    url: https://developers.gro-intelligence.com/
  - status: 200
    url: https://gro-intelligence.com/openapi.json
  - status: 200
    url: https://gro-intelligence.com/zzz-soft404-control
  - status: 200
    url: https://gro-intelligence.com/.well-known/agent-card.json
  - status: 200
    url: https://github.com/gro-intelligence/api-client
  - status: 200
    url: https://pypi.org/project/groclient/
  reason: defunct
  state: none
created: '2026-08-22'
description: 'Gro Intelligence was a New York- and Nairobi-based agricultural and climate data company, founded in 2014 by Sara Menker, that built a global food-and-climate intelligence platform on top of satellite imagery, weather models, government statistics and trade data. Its product was a normalized ontology — metrics, items, regions, frequencies, sources and units — over hundreds of trillions of data points, exposed through a read-only REST API and an official Python client used by traders, insurers, lenders and CPG procurement teams to forecast yield, price and climate risk. The company raised an $85M Series B in 2021 and was named to TIME''s 100 most influential companies, then ran out of money, laid off 60% of staff in March 2024 and ceased operations that spring; Almanac (formerly Semios) acquired its IP and AI models out of liquidation in November 2024. This profile is a historical record: the API host, developer portal and web application no longer resolve, and the primary domain
  is a parked registrar lander.'
image: https://avatars.githubusercontent.com/u/15130228?v=4
layout: provider
modified: '2026-09-16'
name: Gro Intelligence
nav: Providers
network: true
overview: 'Gro Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Climate, Data, and Analytics.


  Gro Intelligence''s developer surface includes documentation, CLI, authentication, changelog, and 15 more developer resources.'
plans:
- name: Gro Intelligence Plans Pricing
  plan_count: 0
  slug: gro-intelligence-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Gro Intelligence Rate Limits
  slug: gro-intelligence-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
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
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gro-intelligence/gro-intelligence-2026-09-02T145635.png
security:
- kind: authentication
  name: Gro Intelligence Authentication
  slug: gro-intelligence-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gro Intelligence Domain Security
  slug: gro-intelligence-domain-security
  summary_line: TLSv1.3
slug: gro-intelligence
tags:
- Company
- Agriculture
- Climate
- Data
- Analytics
- Satellite Imagery
- Commodities
- Weather
- Food Security
- Time Series
- Defunct
website: https://gro-intelligence.com
---
