---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UN Comtrade Agentic Access
  operation_count: 13
  slug: un-comtrade-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://comtradeapi.un.org
  baseurl_source: declared
  description: Premium endpoints for bulk file downloads (up to 2.5M records via async processing).
  name: UN Comtrade Bulk Download API
  slug: un-comtrade-bulk-download-api
- baseURL: https://comtradeapi.un.org
  baseurl_source: declared
  description: Endpoints for discovering which countries/periods have submitted data.
  name: UN Comtrade Data Availability API
  slug: un-comtrade-data-availability-api
- baseURL: https://comtradeapi.un.org
  baseurl_source: declared
  description: Authenticated endpoints for full final trade data extraction (up to 250,000 records per call).
  name: UN Comtrade Final Trade Data API
  slug: un-comtrade-final-trade-data-api
- baseURL: https://comtradeapi.un.org
  baseurl_source: declared
  description: Public endpoints requiring no authentication — limited to 500 records.
  name: UN Comtrade Public Preview API
  slug: un-comtrade-public-preview-api
- baseURL: https://comtradeapi.un.org
  baseurl_source: declared
  conformant_ops: 0
  description: Public reference data including country groups.
  name: UN Comtrade Reference Data API
  slug: un-comtrade-reference-data-api
- baseURL: https://comtradeapi.un.org
  baseurl_source: declared
  description: Tariffline-level trade data with 6-digit or national commodity code detail.
  name: UN Comtrade Tariffline Data API
  slug: un-comtrade-tariffline-data-api
artifact_total: 32
collections:
- collection_type: open
  name: UN Comtrade Data Bulk Download API
  slug: open-un-comtrade-bulk-download-api
- collection_type: open
  name: UN Comtrade Data Bulk Download Data Availability API
  slug: open-un-comtrade-data-availability-api
- collection_type: open
  name: UN Comtrade Data Bulk Download Final Trade Data API
  slug: open-un-comtrade-final-trade-data-api
- collection_type: open
  name: UN Comtrade Data Bulk Download Reference Data API
  slug: open-un-comtrade-reference-data-api
- collection_type: open
  name: UN Comtrade Data Bulk Download Tariffline Data API
  slug: open-un-comtrade-tariffline-data-api
common:
- group: commercial
  href: https://artifacts.apis.io/un-comtrade/plans/un-comtrade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/un-comtrade-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/un-comtrade/rules/un-comtrade-rules.yml
  title: ''
  type: Spectral
  url: rules/un-comtrade-rules.yml
- group: design
  href: https://artifacts.apis.io/un-comtrade/rules/un-comtrade-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/un-comtrade-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/un-comtrade/json-ld/un-comtrade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/un-comtrade-context.jsonld
- group: design
  href: https://artifacts.apis.io/un-comtrade/vocabulary/un-comtrade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/un-comtrade-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/un-comtrade/data-model/un-comtrade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/un-comtrade-data-model.yml
- group: operate
  href: https://artifacts.apis.io/un-comtrade/changelog/un-comtrade-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/un-comtrade-changelog.yml
- group: auth
  href: https://artifacts.apis.io/un-comtrade/authentication/un-comtrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/un-comtrade-authentication.yml
- group: design
  href: https://artifacts.apis.io/un-comtrade/errors/un-comtrade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/un-comtrade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/un-comtrade/conformance/un-comtrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/un-comtrade-conformance.yml
- group: other
  href: https://artifacts.apis.io/un-comtrade/hosts/un-comtrade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/un-comtrade-hosts.yml
- group: other
  href: https://artifacts.apis.io/un-comtrade/vendors/un-comtrade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/un-comtrade-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.un.org/en/sections/about-website/terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.un.org/en/sections/about-website/privacy-notice/
- group: operate
  title: ''
  type: ChangeLog
  url: https://comtrade.un.org/en/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.un.org/
- group: docs
  title: ''
  type: Documentation
  url: https://comtrade.un.org/en/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://comtrade.un.org/en/api-docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://comtradedeveloper.un.org
- group: auth
  href: https://artifacts.apis.io/un-comtrade/security/un-comtrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/un-comtrade-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/un-comtrade/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/un-comtrade/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/un-comtrade/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://comtrade.un.org
- group: agent
  href: https://artifacts.apis.io/un-comtrade/agentic-access/un-comtrade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/un-comtrade-agentic-access.yml
coverage:
  checked: '2026-12-13'
  detail: Documentation is served as JavaScript-rendered pages with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.un.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: United Nations international trade statistics database with a REST API for accessing import/export data, commodity trade flows, and bilateral trade statistics. Covers over 200 reporting countries and territories with data spanning goods and services trade classified by HS, SITC, and other commodity codes.
examples:
- key_count: 4
  name: Check Data Availability
  slug: check-data-availability
- key_count: 4
  name: Get Bilateral Trade
  slug: get-bilateral-trade
- key_count: 4
  name: Preview Goods Exports
  slug: preview-goods-exports
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://comtradeplus.un.org/favicon.ico
json_schemas:
- name: UN Comtrade API Response Envelope
  property_count: 6
  slug: api-response
- name: UN Comtrade Trade Record
  property_count: 47
  slug: trade-record
- name: ApiResponse
  property_count: 5
  slug: un-comtrade-api-response
- name: BulkFileRecord
  property_count: 10
  slug: un-comtrade-bulk-file-record
- name: CountryGroup
  property_count: 5
  slug: un-comtrade-country-group
- name: DataAvailabilityRecord
  property_count: 9
  slug: un-comtrade-data-availability-record
- name: LiveUpdateRecord
  property_count: 8
  slug: un-comtrade-live-update-record
- name: MetadataRecord
  property_count: 5
  slug: un-comtrade-metadata-record
jsonld:
- class_count: 8
  name: Un Comtrade Context
  property_count: 69
  slug: un-comtrade-context
layout: provider
modified: '2026-09-16'
name: UN Comtrade
nav: Providers
network: true
overview: 'UN Comtrade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bulk Download API, Data Availability API, Final Trade Data API, and 3 more. Tagged areas include Trade, International Trade, Import, Export, and Statistics.


  The UN Comtrade catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  UN Comtrade''s developer surface includes changelog, authentication, documentation, API reference, and 21 more developer resources.'
plans:
- name: Plans
  plan_count: 6
  slug: plans
- name: UN Comtrade Plans Pricing
  plan_count: 3
  slug: un-comtrade-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UN Comtrade — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: un-comtrade-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: UN Comtrade API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: un-comtrade-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 44.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.3
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 21.4
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/un-comtrade/un-comtrade-2026-06-20T200015.png
security:
- kind: authentication
  name: UN Comtrade Authentication
  slug: un-comtrade-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UN Comtrade Domain Security
  slug: un-comtrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: un-comtrade
tags:
- Trade
- International Trade
- Import
- Export
- Statistics
- United Nations
- Economics
- Commodities
- Bilateral Trade
- HS Codes
- SITC
website: https://comtrade.un.org
---
