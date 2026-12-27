---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.innostic.com
- group: auth
  href: https://artifacts.apis.io/innostic/security/innostic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innostic-domain-security.yml
created: '2026-07-17'
description: Innostic is a China-based medical-device distribution and healthcare supply-chain company, established in 2015 and originally profiled as a portfolio company of Qiming Venture Partners. Its public web presence at www.innostic.com now resolves to the Shanghai Jianfa Zhixin Medical Technology group, which operates across medical-device distribution, in-vitro diagnostics (IVD), hospital supply-chain management (SPD and centralized distribution), and consumer healthcare supply-chain services for manufacturers, distributors, and hospitals. The company is a B2B healthcare logistics and distribution firm; its only online systems are internal, login-gated operational platforms (Zhixin, U9, OA). As of this enrichment pass it publishes no public developer portal, API documentation, OpenAPI/AsyncAPI specification, SDK, MCP server, or /.well-known discovery surface. This profile records verified company identity and a domain-security probe; there is no public API surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/innostic.png
layout: provider
modified: '2026-07-20'
name: innostic
nav: Providers
network: true
overview: innostic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Supply Chain, and Distribution.
random_paper: 31
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 12.1
      score: 1.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innostic/innostic-2026-07-25T222501.png
security:
- kind: domain-security
  name: innostic Domain Security
  slug: innostic-domain-security
  summary_line: no transport/DNS hardening detected
slug: innostic
tags:
- Company
- Healthcare
- Medical Devices
- Supply Chain
- Distribution
- In Vitro Diagnostics
- Hospitals
- China
website: https://www.innostic.com
---
