---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated REST API for the Growatt ShineServer monitoring platform. Exposes plant lists and details, plant energy overview and history, device lists, and per-device energy, detail, history a
  name: Growatt Open API V1
  slug: growatt-open-api-v1
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://growatt.com/
- group: start
  title: ''
  type: Portal
  url: https://openapi.growatt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.showdoc.com.cn/262556420217021/0
- group: docs
  title: ''
  type: APIReference
  url: https://www.showdoc.com.cn/262556420217021/0
- group: build
  href: https://artifacts.apis.io/growatt/packages/growatt-packages.yml
  title: ''
  type: Packages
  url: packages/growatt-packages.yml
- group: agent
  href: https://artifacts.apis.io/growatt/well-known/growatt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/growatt-well-known.yml
- group: auth
  href: https://artifacts.apis.io/growatt/authentication/growatt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/growatt-authentication.yml
- group: design
  href: https://artifacts.apis.io/growatt/conventions/growatt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/growatt-conventions.yml
- group: design
  href: https://artifacts.apis.io/growatt/lifecycle/growatt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/growatt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/growatt/conformance/growatt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growatt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/growatt/mcp/growatt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/growatt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/growatt/llms/growatt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growatt-llms.txt
- group: auth
  href: https://artifacts.apis.io/growatt/security/growatt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growatt-domain-security.yml
created: '2026-07-17'
description: Growatt New Energy is a global manufacturer of solar PV inverters, energy storage systems, and smart energy management products for residential, commercial, and utility-scale installations. Growatt operates the ShineServer / ShinePhone cloud monitoring platform and publishes a token-authenticated Open API (V1) that lets third-party systems read plant and device telemetry, retrieve historical energy data, and read or write inverter parameters for MIN (TLX) string inverters and SPH (MIX) hybrid inverters across regional endpoints. Originally surfaced as a portfolio company of IDG Capital; enriched from Growatt's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/growatt.png
layout: provider
modified: '2026-07-19'
name: Growatt
nav: Providers
network: true
overview: 'Growatt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Technology, Solar, Energy, and Photovoltaics.


  Growatt''s developer surface includes developer portal, documentation, API reference, authentication, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growatt/growatt-2026-07-25T220401.png
security:
- kind: authentication
  name: Growatt Authentication
  slug: growatt-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Growatt Domain Security
  slug: growatt-domain-security
  summary_line: TLSv1.2 · DMARC
slug: growatt
tags:
- Company
- Consumer Technology
- Solar
- Energy
- Photovoltaics
- Inverters
- Energy Storage
- IoT
- Monitoring
website: https://growatt.com/
---
