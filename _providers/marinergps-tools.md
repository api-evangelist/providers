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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Marine navigation calculators API providing speed, coordinate conversion, distance, bearing, and cross‑track error calculations.
  name: Mariner GPS API
  slug: mariner-gps-api
- description: 'Mariner GPS Tools API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Mariner GPS Tools API
  slug: marinergps-tools-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/marinergps-tools/rate-limits/marinergps-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marinergps-tools-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/marinergps-tools/rules/marinergps-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/marinergps-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/marinergps-tools/json-ld/marinergps-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marinergps-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/marinergps-tools/vocabulary/marinergps-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marinergps-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marinergps-tools/data-model/marinergps-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marinergps-tools-data-model.yml
- group: auth
  href: https://artifacts.apis.io/marinergps-tools/authentication/marinergps-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marinergps-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/marinergps-tools/conformance/marinergps-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marinergps-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marinergps-tools/well-known/marinergps-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marinergps-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/marinergps-tools/hosts/marinergps-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marinergps-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/marinergps-tools/vendors/marinergps-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marinergps-tools-vendors.yml
- group: auth
  href: https://artifacts.apis.io/marinergps-tools/security/marinergps-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marinergps-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marinergps.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://marinergps.tools/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://marinergps.tools/api-mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://marinergps.tools/api/docs/
- group: operate
  title: ''
  type: Support
  url: https://marinergps.tools/account/
- group: company
  title: ''
  type: Blog
  url: https://watchandnavy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marinergps.tools/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marinergps.tools/terms/
coverage:
  checked: '2026-11-17'
  detail: Documentation is HTML without a discoverable OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://marinergps.tools/api/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Mariner GPS Tools provides marine navigation calculators and a JSON REST API for speed, coordinate conversion, distance, bearing, and cross‑track error calculations. Built by Watch & Navy, the service offers multilingual support, privacy‑friendly data handling, and integration via Model Context Protocol. It powers the Mariner GPS Dashboard app for sailors and boaters, available on Android and Wear OS.
image: https://marinergps.tools/marinertools-preview.webp
json_schemas:
- name: PostApiV1BearingRequest
  property_count: 2
  slug: marinergps-tools-post-api-v1-bearing-request
- name: PostApiV1BearingResponse
  property_count: 2
  slug: marinergps-tools-post-api-v1-bearing-response
jsonld:
- class_count: 2
  name: Marinergps Tools Context
  property_count: 4
  slug: marinergps-tools-context
layout: provider
modified: '2026-11-17'
name: Mariner GPS Tools
nav: Providers
network: true
overview: 'Mariner GPS Tools is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marine, Navigation, GPS, and Calculators.


  The Mariner GPS Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mariner GPS Tools'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 2
  name: Mariner GPS Tools Rate Limits
  slug: marinergps-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Mariner GPS Tools API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: marinergps-tools-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 28.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 8.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 46.5
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marinergps-tools/marinergps-tools-2026-12-08T230118.png
security:
- kind: authentication
  name: Mariner GPS Tools Authentication
  slug: marinergps-tools-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mariner GPS Tools Domain Security
  slug: marinergps-tools-domain-security
  summary_line: TLSv1.3 · HSTS
slug: marinergps-tools
tags:
- Marine
- Navigation
- GPS
- Calculators
website: https://marinergps.tools/
---
