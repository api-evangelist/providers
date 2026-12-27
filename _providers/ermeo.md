---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.ermeo.com/en/'', ''status'': 301, ''note'': ''declared website redirects to https://www.causeway.com/ — a different registrable domain (ermeo.com -> causeway.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: 'REST API for the Ermeo connected-operator platform. Authenticated with OAuth 2.0 (Bearer access tokens), it lets external systems read and write equipment, forms, reports, and field data so customers '
  name: Ermeo API
  slug: ermeo-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.ermeo.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://ermeo.stoplight.io/
- group: docs
  title: ''
  type: Documentation
  url: https://support.en.ermeo.com/login-to-ermeo-api-and-send-requests
- group: start
  title: ''
  type: GettingStarted
  url: https://support.en.ermeo.com/getting-started-with-ermeo
- group: operate
  title: ''
  type: Support
  url: https://support.en.ermeo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ermeo.com/en/blog/
- group: auth
  href: https://artifacts.apis.io/ermeo/authentication/ermeo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ermeo-authentication.yml
- group: design
  href: https://artifacts.apis.io/ermeo/conventions/ermeo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ermeo-conventions.yml
- group: design
  href: https://artifacts.apis.io/ermeo/lifecycle/ermeo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ermeo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ermeo/conformance/ermeo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ermeo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ermeo/well-known/ermeo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ermeo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ermeo/security/ermeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ermeo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ermeo/llms/ermeo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ermeo-llms.txt
created: '2026-07-17'
description: Ermeo (rebranded Causeway Field) is a French connected-operator / field-operations SaaS platform that lets industrial and field teams digitize paper procedures into dynamic, interactive workflows for inspections, maintenance, and interventions. Operators complete pre-built interactive forms on mobile, capture equipment and report data in the field in real time, and operational managers monitor all field work from a central console. Ermeo exposes a REST API secured with OAuth 2.0 so customers can connect their information systems (CMMS, MES, EDM) to import and synchronize equipment, forms, and reports and enrich the data collected in the field.
image: https://www.ermeo.com/en/
layout: provider
modified: '2026-07-19'
name: Ermeo
nav: Providers
network: true
overview: 'Ermeo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Field Service Management, Connected Operator, Field Operations, and Industrial.


  Ermeo''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, authentication, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ermeo/ermeo-2026-07-25T213610.png
security:
- kind: authentication
  name: Ermeo Authentication
  slug: ermeo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ermeo Domain Security
  slug: ermeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ermeo
tags:
- Company
- Field Service Management
- Connected Operator
- Field Operations
- Industrial
- Maintenance
- Inspection
- Software-as-a-Service
website: https://www.ermeo.com/en/
---
