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
  href: https://artifacts.apis.io/icontrol/security/icontrol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icontrol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icontrolapp.se
- group: commercial
  title: ''
  type: Pricing
  url: https://icontrolapp.se/pris/sv
- group: operate
  title: ''
  type: Support
  url: https://icontrolapp.se/kontakt/sv
- group: start
  title: ''
  type: SignUp
  url: https://app.icontrolapp.se/register?lang=sv
- group: start
  title: ''
  type: Login
  url: https://app.icontrolapp.se/login?lang=sv
created: '2026-07-17'
description: iControl is a Swedish construction-technology company whose mobile application digitalizes documentation on construction sites, replacing paper-based protocols and inspection records with real-time digital capture. Field personnel create, share, and manage project documentation from the job site, with offline capture that syncs when connectivity returns, drawing and blueprint uploads, and team collaboration. Marketed under the promise "Skriv aldrig ett protokoll igen" (never write a protocol again), iControl is used by leading Nordic contractors including NCC, JM, Veidekke, ARCONA, and In3prenor across infrastructure, residential, commercial, and public-facility projects. The company is headquartered in Stockholm and is a portfolio company of 500 Global. iControl exposes a consumer-facing web and mobile application; no public developer API, OpenAPI specification, or SDK was found during enrichment.
image: https://app.icontrolapp.se/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: iControl
nav: Providers
network: true
overview: 'iControl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Documentation, and Field Service Management.


  iControl''s developer surface includes pricing, support, signup flow, and 3 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icontrol/icontrol-2026-07-25T222018.png
security:
- kind: domain-security
  name: iControl Domain Security
  slug: icontrol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icontrol
tags:
- Company
- Construction
- Construction Technology
- Documentation
- Field Service Management
- Inspection
- Mobile
- Project Management
- Sweden
website: https://icontrolapp.se
---
