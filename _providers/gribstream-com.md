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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: gribstream-com Agentic Access
  operation_count: 13
  slug: gribstream-com-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://gribstream.com
  baseurl_source: declared
  description: Token-scoped quota and access status.
  name: gribstream-com Account API
  phrasing_intents:
  - id: getQuota
    intent: Check my daily credit quota and status
    question: How many forecast credits do I have left today?
  phrasing_ops: 1
  slug: gribstream-com-account-api
- baseURL: https://gribstream.com
  baseurl_source: declared
  conformant_ops: 1
  description: Free public dataset, parameter and selector discovery endpoints.
  name: gribstream-com Catalog API
  phrasing_intents:
  - id: getCatalogDatasets
    intent: Browse the public dataset catalog
    question: Which public weather datasets are available for discovery?
  - id: getCatalogDataset
    intent: Get metadata for one dataset
    question: What metadata is available for a single weather dataset?
  - id: getCatalogDatasetSelectors
    intent: List every exact selector for a dataset
    question: What exact selector variants does a dataset support?
  - id: getCatalogDatasetParameters
    intent: List parameter groups for a dataset
    question: Which parameter short names does a dataset expose?
  - id: getCatalogDatasetParameter
    intent: Get one parameter's selector variants
    question: What selector variants exist for a single parameter in a dataset?
  - id: getCatalogSharedParameters
    intent: Browse curated cross-dataset parameters
    question: What shared parameter presets exist for multi-model dashboards?
  - id: getCatalogSharedParameter
    intent: Get one shared parameter preset
    question: How do I resolve a shared parameter preset for one dataset?
  phrasing_ops: 7
  slug: gribstream-com-catalog-api
- baseURL: https://gribstream.com
  baseurl_source: declared
  description: Authenticated, metered native coordinate inventories.
  name: gribstream-com Grid coordinates API
  phrasing_intents:
  - id: getDatasetNativeCoordinates
    intent: Get native grid cell centers for a dataset
    question: How do I get the exact native grid cell centers for a weather model?
  phrasing_ops: 1
  slug: gribstream-com-grid-coordinates-api
- baseURL: https://gribstream.com
  baseurl_source: declared
  description: Historical and forecast-run extraction endpoints.
  name: gribstream-com Weather data API
  phrasing_intents:
  - id: postDatasetRuns
    intent: Get every forecast run for a time window
    question: Can I retrieve every model run for a given valid-time window, not just the latest?
  - id: postDatasetForecastsAlias
    intent: Get all forecast runs (legacy alias)
    question: Does the old /forecasts endpoint still return every model run for a window?
  - id: postDatasetTimeseries
    intent: Get the latest run for each valid time
    question: How do I get the most recent model run for each valid time?
  - id: postDatasetHistoryAlias
    intent: Get the latest run for each valid time (legacy alias)
    question: Is there a legacy alias for /timeseries that returns the latest run per valid time?
  phrasing_ops: 4
  slug: gribstream-com-weather-data-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/gribstream-com/capabilities/gribstream-com-capability-edges.yml
  title: gribstream-com Business Capability Map
  type: CapabilityMap
  url: capabilities/gribstream-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gribstream-com/agentic-access/gribstream-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gribstream-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gribstream-com/rules/gribstream-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gribstream-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gribstream-com/json-ld/gribstream-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gribstream-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gribstream-com/vocabulary/gribstream-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gribstream-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gribstream-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gribstream-com/data-model/gribstream-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gribstream-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gribstream-com/errors/gribstream-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gribstream-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gribstream-com/conformance/gribstream-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gribstream-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gribstream-com/well-known/gribstream-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gribstream-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gribstream-com/hosts/gribstream-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gribstream-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/gribstream-com/packages/gribstream-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gribstream-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gribstream-com/packages/gribstream-com-packages.yml
  title: ''
  type: Packages
  url: packages/gribstream-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://gribstream.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GribStream
- group: auth
  href: https://artifacts.apis.io/gribstream-com/authentication/gribstream-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gribstream-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gribstream-com/security/gribstream-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gribstream-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gribstream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gribstream.com/docs
- group: company
  title: ''
  type: Blog
  url: https://gribstream.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gribstream.com/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gribstream.com/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gribstream.com/privacy_policy.html
- group: commercial
  href: https://artifacts.apis.io/gribstream-com/terms/gribstream-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gribstream-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gribstream-com/privacy/gribstream-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gribstream-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gribstream-com/eligibility/gribstream-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gribstream-com-eligibility.yml
created: '2026-10-30'
description: GribStream provides a live forecasts and historical weather API, offering access to global and regional forecast models, satellite and radar data, and atmospheric composition. Developers can query by coordinates, time ranges, and variables, integrating weather data into applications, AI tools, and databases. The service includes a Python client, MySQL-compatible endpoint, and extensive documentation for quick integration.
image: https://gribstream.com/favicon.ico
json_schemas:
- name: CatalogDataset
  property_count: 34
  slug: gribstream-com-catalog-dataset
- name: CatalogParameter
  property_count: 11
  slug: gribstream-com-catalog-parameter
- name: CatalogSharedParameter
  property_count: 17
  slug: gribstream-com-catalog-shared-parameter
- name: NativeCoordinateArray
  property_count: 0
  slug: gribstream-com-native-coordinate-array
- name: QuotaSnapshot
  property_count: 14
  slug: gribstream-com-quota-snapshot
- name: RunsPostRequest
  property_count: 14
  slug: gribstream-com-runs-post-request
- name: TimeseriesPostRequest
  property_count: 15
  slug: gribstream-com-timeseries-post-request
jsonld:
- class_count: 31
  name: Gribstream Com Context
  property_count: 151
  slug: gribstream-com-context
layout: provider
modified: '2026-10-30'
name: gribstream-com
nav: Providers
network: true
overview: 'gribstream-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Catalog API, Grid coordinates API, and 1 more. Tagged areas include Company, Weather, Forecast, and Data.


  The gribstream-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gribstream-com''s developer surface includes authentication, documentation, engineering blog, getting-started guide, and 22 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: gribstream-com API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: gribstream-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 19.7
    contract_quality: 70.5
    developer_ergonomics: 43.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gribstream-com/gribstream-com-2026-11-03T133049.png
security:
- kind: authentication
  name: gribstream-com Authentication
  slug: gribstream-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: gribstream-com Domain Security
  slug: gribstream-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: gribstream-com-get-latest-forecasts
  slug: gribstream-com-get-latest-forecasts
  url: https://artifacts.apis.io/gribstream-com/skills/gribstream-com-get-latest-forecasts.md
slug: gribstream-com
tags:
- Company
- Weather
- Forecast
- Data
website: https://gribstream.com/
---
