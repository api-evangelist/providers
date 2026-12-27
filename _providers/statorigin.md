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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StatOrigin Agentic Access
  operation_count: 17
  slug: statorigin-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://statorigin.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Indicator definitions and time series
  name: StatOrigin Indicators API
  slug: statorigin-indicators-api
- baseURL: https://statorigin.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: ISIC Rev.4 classification
  name: StatOrigin Industries API
  slug: statorigin-industries-api
- baseURL: https://statorigin.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Countries and supranational groupings
  name: StatOrigin Regions API
  slug: statorigin-regions-api
- baseURL: https://statorigin.org/api/v1
  baseurl_source: declared
  description: Full-text search
  name: StatOrigin Search API
  slug: statorigin-search-api
- baseURL: https://statorigin.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Publishing organisations and their documents
  name: StatOrigin Sources API
  slug: statorigin-sources-api
- baseURL: https://statorigin.org/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Data points with full provenance
  name: StatOrigin Statistics API
  slug: statorigin-statistics-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/statorigin/capabilities/statorigin-capability-edges.yml
  title: StatOrigin Business Capability Map
  type: CapabilityMap
  url: capabilities/statorigin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/statorigin/mcp/statorigin-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/statorigin-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/statorigin/agentic-access/statorigin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statorigin-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/statorigin/rules/statorigin-rules.yml
  title: ''
  type: Spectral
  url: rules/statorigin-rules.yml
- group: design
  href: https://artifacts.apis.io/statorigin/json-ld/statorigin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statorigin-context.jsonld
- group: design
  href: https://artifacts.apis.io/statorigin/vocabulary/statorigin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statorigin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statorigin/data-model/statorigin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statorigin-data-model.yml
- group: design
  href: https://artifacts.apis.io/statorigin/errors/statorigin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statorigin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/statorigin/conformance/statorigin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statorigin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statorigin/llms/statorigin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statorigin-llms.txt
- group: agent
  href: https://artifacts.apis.io/statorigin/well-known/statorigin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statorigin-well-known.yml
- group: other
  href: https://artifacts.apis.io/statorigin/hosts/statorigin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statorigin-hosts.yml
- group: other
  href: https://artifacts.apis.io/statorigin/vendors/statorigin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statorigin-vendors.yml
- group: auth
  href: https://artifacts.apis.io/statorigin/security/statorigin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statorigin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statorigin.org
- group: docs
  title: ''
  type: Documentation
  url: https://statorigin.org/docs/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statorigin.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statorigin.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://statorigin.org/about
- group: commercial
  href: https://artifacts.apis.io/statorigin/terms/statorigin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/statorigin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/statorigin/privacy/statorigin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/statorigin-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/statorigin/ai-preferences/statorigin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/statorigin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/statorigin/data-license/statorigin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/statorigin-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://statorigin.org/mcp
  - status: 200
    url: https://statorigin.org
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: StatOrigin provides free, sourced industry statistics via a REST API. It aggregates data from 157 primary publishers across 32 industries, offering over 232,938 verified statistics with full provenance and citation. The platform enables searching, comparing, and downloading data without authentication, supporting open data initiatives.
image: https://statorigin.org/og-default.png
json_schemas:
- name: Meta
  property_count: 6
  slug: statorigin-meta
- name: Statistic
  property_count: 23
  slug: statorigin-statistic
jsonld:
- class_count: 3
  name: Statorigin Context
  property_count: 30
  slug: statorigin-context
layout: provider
modified: '2026-10-14'
name: StatOrigin
nav: Providers
network: true
overview: 'StatOrigin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Indicators API, Industries API, Regions API, and 3 more. Tagged areas include Company, Data, Statistics, OpenAPI, and Free.


  The StatOrigin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StatOrigin''s developer surface includes documentation, support, and 21 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: StatOrigin API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: statorigin-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/statorigin/statorigin-2026-11-03T143754.png
security:
- kind: domain-security
  name: StatOrigin Domain Security
  slug: statorigin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: statorigin
tags:
- Company
- Data
- Statistics
- OpenAPI
- Free
website: https://statorigin.org
---
