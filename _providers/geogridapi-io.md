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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: GeoGridAPI Agentic Access
  operation_count: 14
  slug: geogridapi-io-agentic-access
  summary_line: 14 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.geogridapi.io
  baseurl_source: declared
  description: Credits.
  name: GeoGridAPI Account API
  slug: geogridapi-io-account-api
- baseURL: https://api.geogridapi.io
  baseurl_source: declared
  description: Several grids in one call.
  name: GeoGridAPI Batches API
  slug: geogridapi-io-batches-api
- baseURL: https://api.geogridapi.io
  baseurl_source: declared
  description: Run and read geo-grids.
  name: GeoGridAPI Grids API
  slug: geogridapi-io-grids-api
- baseURL: https://api.geogridapi.io
  baseurl_source: declared
  description: Find a Google Business Profile.
  name: GeoGridAPI Listings API
  slug: geogridapi-io-listings-api
- baseURL: https://api.geogridapi.io
  baseurl_source: declared
  description: Repeated grids.
  name: GeoGridAPI Schedules API
  slug: geogridapi-io-schedules-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/geogridapi-io/capabilities/geogridapi-io-capability-edges.yml
  title: GeoGridAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/geogridapi-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geogridapi-io/agentic-access/geogridapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geogridapi-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/rules/geogridapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/geogridapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/json-ld/geogridapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geogridapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/geogridapi-io/vocabulary/geogridapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geogridapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geogridapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/data-model/geogridapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geogridapi-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/geogridapi-io/cli/geogridapi-io-cli.yml
  title: ''
  type: CLI
  url: cli/geogridapi-io-cli.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/conventions/geogridapi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/geogridapi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/conventions/geogridapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geogridapi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/errors/geogridapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geogridapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geogridapi-io/conformance/geogridapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geogridapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geogridapi-io/llms/geogridapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geogridapi-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/geogridapi-io/well-known/geogridapi-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geogridapi-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/geogridapi-io/well-known/geogridapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geogridapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/geogridapi-io/hosts/geogridapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geogridapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/geogridapi-io/vendors/geogridapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geogridapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/geogridapi-io/packages/geogridapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/geogridapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/geogridapi-io/packages/geogridapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/geogridapi-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geogridapi.io/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geogridapi.io/en/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://geogridapi.io/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/geogridapi
- group: docs
  title: ''
  type: Documentation
  url: https://geogridapi.io/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://geogridapi.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/geogridapi-io/authentication/geogridapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geogridapi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/geogridapi-io/security/geogridapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geogridapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geogridapi.io/
created: '2026-11-09'
description: GeoGridAPI provides a Geo‑grid rank tracking API and MCP for Google Maps. It returns the Google Business Profile rank for any point on the map in a single REST call, supporting webhooks and a credit‑based pricing model starting at €20. The service helps businesses monitor and improve their local search visibility across all map points.
image: https://geogridapi.io/en/opengraph-image?5b44f2500277d763
json_schemas:
- name: Balance
  property_count: 3
  slug: geogridapi-io-balance
- name: Batch
  property_count: 16
  slug: geogridapi-io-batch
- name: CreateScheduleRequest
  property_count: 4
  slug: geogridapi-io-create-schedule-request
- name: Estimate
  property_count: 15
  slug: geogridapi-io-estimate
- name: Grid
  property_count: 27
  slug: geogridapi-io-grid
- name: History
  property_count: 14
  slug: geogridapi-io-history
- name: PlaceList
  property_count: 2
  slug: geogridapi-io-place-list
- name: Schedule
  property_count: 22
  slug: geogridapi-io-schedule
jsonld:
- class_count: 23
  name: Geogridapi Io Context
  property_count: 79
  slug: geogridapi-io-context
layout: provider
modified: '2026-11-09'
name: GeoGridAPI
nav: Providers
network: true
overview: 'GeoGridAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Batches API, Grids API, and 2 more. Tagged areas include GeoGridAPI, Mapping, SEO, and Business.


  The GeoGridAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GeoGridAPI''s developer surface includes CLI, documentation, API reference, authentication, and 24 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: GeoGridAPI API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: geogridapi-io-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.99
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geogridapi-io/geogridapi-io-2026-12-08T211759.png
security:
- kind: authentication
  name: GeoGridAPI Authentication
  slug: geogridapi-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GeoGridAPI Domain Security
  slug: geogridapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: geogridapi-io-main
  slug: geogridapi-io-main
  url: https://artifacts.apis.io/geogridapi-io/skills/geogridapi-io-main.md
slug: geogridapi-io
tags:
- GeoGridAPI
- Mapping
- SEO
- Business
website: https://geogridapi.io/
---
