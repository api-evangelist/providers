---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WeaveGrid markets a partner API that lets aggregators, OEMs and device manufacturers align their software stack with electric utilities and participate in WeaveGrid-operated grid programs. The product
  name: WeaveGrid Partner API
  slug: weavegrid-partner-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/weavegrid/rate-limits/weavegrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weavegrid-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.weavegrid.com/
- group: company
  title: ''
  type: Blog
  url: https://www.weavegrid.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.weavegrid.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weavegrid.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://charge.weavegrid.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weavegrid
- group: auth
  href: https://artifacts.apis.io/weavegrid/security/weavegrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weavegrid-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/weavegrid/plans/weavegrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weavegrid-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/weavegrid/llms/weavegrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weavegrid-llms.txt
- group: other
  href: https://artifacts.apis.io/weavegrid/privacy/weavegrid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weavegrid-privacy-policy.yml
coverage:
  checked: '2026-09-04'
  detail: 'WeaveGrid markets a partner API for aggregators on its partners page but publishes no reference or portal — the only route is the "Become a partner" contact form — and the FastAPI app on api.weavegrid.com keeps its own auto-generated OpenAPI document at /openapi.json and its Swagger UI at /docs behind an HTTP 401 "WWW-Authenticate: Basic" challenge, so the machine-readable contract provably exists and is simply not published.'
  evidence:
  - status: 401
    url: https://api.weavegrid.com/openapi.json
  - status: 401
    url: https://api.weavegrid.com/docs
  - status: 200
    url: https://www.weavegrid.com/partners
  - status: 404
    url: https://www.weavegrid.com/pricing
  reason: sales-gate
  state: gated
created: '2026-09-04'
description: WeaveGrid builds grid-orchestration software that lets electric utilities absorb rapid EV and distributed-energy load growth without overbuilding the distribution system. Its DISCO (Distribution-Integrated System Capacity Orchestration) platform ingests vehicle telematics and cloud-connected device data, then sends hyper-local, individualized charging and dispatch signals to EVs, home batteries, smart thermostats and other flexible loads so they respond to real constraints at the transformer, feeder and substation level. The company runs managed-charging and time-of-use programs for utilities including Pacific Gas and Electric, Dominion Energy, DTE, Xcel Energy, Baltimore Gas and Electric, Alabama Power, Ameren Illinois and Portland General Electric, and integrates directly with OEM and device partners such as Toyota, Lexus, Rivian, Hyundai, Kia, ChargePoint, Wallbox, Emporia, SolarEdge, FranklinWH and ecobee. WeaveGrid markets a partner API for aggregators, but publishes no
  public developer portal, reference or machine-readable specification.
image: https://cdn.prod.website-files.com/62c71c576987c5a343e57279/6303119bf01cad6a5d8540af_wg-meta-image.png
layout: provider
modified: '2026-09-04'
name: WeaveGrid
nav: Providers
network: true
overview: 'WeaveGrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electric Utilities, Electric Vehicles, EV Charging, and Smart Grid.


  WeaveGrid''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: WeaveGrid Plans Pricing
  plan_count: 0
  slug: weavegrid-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: WeaveGrid Rate Limits
  slug: weavegrid-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.2
      score: 10.6
      weight: 0.15
    base: 16.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance: null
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
screenshot: https://apis.io/screenshots/weavegrid/weavegrid-2026-10-11T194619.png
security:
- kind: authentication
  name: WeaveGrid Authentication
  slug: weavegrid-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WeaveGrid Domain Security
  slug: weavegrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weavegrid
tags:
- Energy
- Electric Utilities
- Electric Vehicles
- EV Charging
- Smart Grid
- Managed Charging
- Distributed Energy Resources
- Demand Response
- Grid Orchestration
- Vehicle Telematics
- Climate Tech
- Company
website: https://www.weavegrid.com/
---
