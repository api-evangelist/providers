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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sentimentfx.org
  baseurl_source: declared
  description: 'SentimentFX Ltd API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SentimentFX Ltd API
  slug: sentimentfx-org-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/sentimentfx-org/capabilities/sentimentfx-org-capability-edges.yml
  title: SentimentFX Ltd Business Capability Map
  type: CapabilityMap
  url: capabilities/sentimentfx-org-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sentimentfx-org/rules/sentimentfx-org-rules.yml
  title: ''
  type: Spectral
  url: rules/sentimentfx-org-rules.yml
- group: design
  href: https://artifacts.apis.io/sentimentfx-org/json-ld/sentimentfx-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sentimentfx-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/sentimentfx-org/vocabulary/sentimentfx-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sentimentfx-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sentimentfx-org/data-model/sentimentfx-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentimentfx-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentimentfx-org/conformance/sentimentfx-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentimentfx-org-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sentimentfx-org/well-known/sentimentfx-org-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sentimentfx-org-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sentimentfx-org/well-known/sentimentfx-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentimentfx-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/sentimentfx-org/hosts/sentimentfx-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentimentfx-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentimentfx-org/vendors/sentimentfx-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentimentfx-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sentimentfx-org/security/sentimentfx-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentimentfx-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentimentfx.org/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sentimentfx.org
- group: docs
  title: ''
  type: APIReference
  url: https://developers.sentimentfx.org
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sentimentfx.org
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentimentfx.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentimentfx.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentimentfx.org/privacy
- group: operate
  title: ''
  type: Status
  url: https://status.sentimentfx.org
created: '2026-11-24'
description: SentimentFX Ltd provides AI‑driven news sentiment scores, price history and correlation data for 42 crypto, FX, stock and commodity tickers. The service offers a free tier with 1,000 calls per month and paid plans up to 200,000 calls, delivering hourly OHLCV bars and daily sentiment metrics via REST and MCP endpoints. It is registered in Scotland (company number SC886719) and operates the sentimentfx.org domain.
image: https://sentimentfx.org/dashboard.jpeg
json_schemas:
- name: GetV1CorrelationTickerResponse
  property_count: 6
  slug: sentimentfx-org-get-v1-correlation-ticker-response
- name: GetV1PricesTickerResponse
  property_count: 5
  slug: sentimentfx-org-get-v1-prices-ticker-response
- name: GetV1SentimentTickerResponse
  property_count: 5
  slug: sentimentfx-org-get-v1-sentiment-ticker-response
- name: GetV1SummaryTickerResponse
  property_count: 5
  slug: sentimentfx-org-get-v1-summary-ticker-response
- name: GetV1UsageResponse
  property_count: 4
  slug: sentimentfx-org-get-v1-usage-response
jsonld:
- class_count: 5
  name: Sentimentfx Org Context
  property_count: 14
  slug: sentimentfx-org-context
layout: provider
modified: '2026-11-24'
name: SentimentFX Ltd
nav: Providers
network: true
overview: 'SentimentFX Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Sentiment, and Data.


  The SentimentFX Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SentimentFX Ltd''s developer surface includes documentation, API reference, getting-started guide, pricing, status page, and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SentimentFX Ltd API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: sentimentfx-org-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SentimentFX Ltd Domain Security
  slug: sentimentfx-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentimentfx-org
tags:
- Company
- Artificial Intelligence
- Finance
- Sentiment
- Data
website: https://sentimentfx.org/
---
