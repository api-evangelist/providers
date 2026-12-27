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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hvrcardio provides a developer API for its cardiac device data and services.
  name: Hvrcardio API
  slug: hvrcardio-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hvrcardio/llms/hvrcardio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hvrcardio-llms.txt
- group: agent
  href: https://artifacts.apis.io/hvrcardio/well-known/hvrcardio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hvrcardio-well-known.yml
- group: other
  href: https://artifacts.apis.io/hvrcardio/hosts/hvrcardio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hvrcardio-hosts.yml
- group: other
  href: https://artifacts.apis.io/hvrcardio/vendors/hvrcardio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hvrcardio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hvrcardio.com/news
- group: auth
  href: https://artifacts.apis.io/hvrcardio/security/hvrcardio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hvrcardio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hvrcardio.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.hvrcardio.com/about-us
- group: operate
  title: ''
  type: ContactUs
  url: https://www.hvrcardio.com/contact-us
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.hvrcardio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hvrcardio (HVR Cardio Oy) develops transcatheter mitral valve repair technology, including the CathHELIX system, to provide minimally invasive solutions for mitral regurgitation. The company, based in Espoo, Finland, offers clinical advisory teams, research publications, and a pipeline of cardiovascular devices aimed at improving patient outcomes through innovative annular stabilization and valve repair techniques.
layout: provider
modified: '2026-12-03'
name: Hvrcardio
nav: Providers
network: true
overview: Hvrcardio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cardiology, Medical Devices, Transcatheter, Mitral Valve, and Healthcare.
random_paper: 2
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hvrcardio/hvrcardio-2026-12-08T215536.png
security:
- kind: domain-security
  name: Hvrcardio Domain Security
  slug: hvrcardio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: hvrcardio
tags:
- Cardiology
- Medical Devices
- Transcatheter
- Mitral Valve
- Healthcare
website: https://www.hvrcardio.com
---
