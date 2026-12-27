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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PriceFeed Agentic Access
  operation_count: 11
  slug: pricefeed-online-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://pricefeed.online
  baseurl_source: declared
  description: Supported assets and pairs
  name: PriceFeed Catalog API
  slug: pricefeed-online-catalog-api
- baseURL: https://pricefeed.online
  baseurl_source: declared
  description: Drop-in replacement for the CryptoCompare /data API
  name: PriceFeed Crypto Compare Compatible API
  slug: pricefeed-online-cryptocompare-compatible-api
- baseURL: https://pricefeed.online
  baseurl_source: declared
  description: Per-source breakdown and service health
  name: PriceFeed Data quality API
  slug: pricefeed-online-data-quality-api
- baseURL: https://pricefeed.online
  baseurl_source: declared
  description: Latest, converted and historical rates
  name: PriceFeed Rates API
  slug: pricefeed-online-rates-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/pricefeed-online/capabilities/pricefeed-online-capability-edges.yml
  title: PriceFeed Business Capability Map
  type: CapabilityMap
  url: capabilities/pricefeed-online-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pricefeed-online/agentic-access/pricefeed-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pricefeed-online-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pricefeed-online/rules/pricefeed-online-rules.yml
  title: ''
  type: Spectral
  url: rules/pricefeed-online-rules.yml
- group: design
  href: https://artifacts.apis.io/pricefeed-online/json-ld/pricefeed-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pricefeed-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/pricefeed-online/vocabulary/pricefeed-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pricefeed-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pricefeed-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pricefeed-online/data-model/pricefeed-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pricefeed-online-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pricefeed-online/authentication/pricefeed-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pricefeed-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/pricefeed-online/errors/pricefeed-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pricefeed-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pricefeed-online/conformance/pricefeed-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pricefeed-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pricefeed-online/llms/pricefeed-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricefeed-online-llms.txt
- group: other
  href: https://artifacts.apis.io/pricefeed-online/hosts/pricefeed-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricefeed-online-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://pricefeed.online/sdk/pricefeed.js
- group: start
  title: ''
  type: Login
  url: https://pricefeed.online/login
- group: auth
  href: https://artifacts.apis.io/pricefeed-online/security/pricefeed-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricefeed-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricefeed.online/
- group: docs
  title: ''
  type: Documentation
  url: https://pricefeed.online/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pricefeed.online/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://pricefeed.online/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricefeed.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricefeed.online/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://pricefeed.online/status
created: '2026-11-21'
description: PriceFeed provides a reliable crypto and fiat price data API offering real‑time and historical exchange rates. It aggregates data from multiple sources, normalizes and caches it, and serves it via a clean REST interface. The service includes endpoints for latest rates, conversion, historical OHLC candles, and source information, all without requiring an API key. Documentation, SDKs and a Postman collection are publicly available.
json_schemas:
- name: Breakdown
  property_count: 9
  slug: pricefeed-online-breakdown
- name: History
  property_count: 6
  slug: pricefeed-online-history
- name: LatestAllPairs
  property_count: 2
  slug: pricefeed-online-latest-all-pairs
- name: LatestByBase
  property_count: 4
  slug: pricefeed-online-latest-by-base
- name: LatestBySource
  property_count: 13
  slug: pricefeed-online-latest-by-source
- name: Status
  property_count: 6
  slug: pricefeed-online-status
jsonld:
- class_count: 11
  name: Pricefeed Online Context
  property_count: 35
  slug: pricefeed-online-context
layout: provider
modified: '2026-11-21'
name: PriceFeed
nav: Providers
network: true
overview: 'PriceFeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Crypto Compare Compatible API, Data quality API, and 1 more. Tagged areas include Company, Cryptocurrency, Fiat, and Price Data.


  The PriceFeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PriceFeed''s developer surface includes authentication, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: PriceFeed API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: pricefeed-online-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 43.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.43
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 52.8
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PriceFeed Authentication
  slug: pricefeed-online-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PriceFeed Domain Security
  slug: pricefeed-online-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pricefeed-online
tags:
- Company
- Cryptocurrency
- Fiat
- Price Data
website: https://pricefeed.online/
---
