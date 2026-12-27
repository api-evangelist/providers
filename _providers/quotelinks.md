---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Standardized financial statements, company profiles and SEC filings for over 21,000 public companies by ticker or CIK.
  name: SEC Fundamentals API
  slug: sec-fundamentals-api
- baseURL: https://api.quotelinks.com
  baseurl_source: declared
  description: 'Quotelinks API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Quotelinks API
  slug: quotelinks-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/quotelinks/capabilities/quotelinks-capability-edges.yml
  title: Quotelinks Business Capability Map
  type: CapabilityMap
  url: capabilities/quotelinks-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/quotelinks/rules/quotelinks-rules.yml
  title: ''
  type: Spectral
  url: rules/quotelinks-rules.yml
- group: design
  href: https://artifacts.apis.io/quotelinks/json-ld/quotelinks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quotelinks-context.jsonld
- group: design
  href: https://artifacts.apis.io/quotelinks/vocabulary/quotelinks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quotelinks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quotelinks/data-model/quotelinks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quotelinks-data-model.yml
- group: auth
  href: https://artifacts.apis.io/quotelinks/authentication/quotelinks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quotelinks-authentication.yml
- group: design
  href: https://artifacts.apis.io/quotelinks/conformance/quotelinks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotelinks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quotelinks/llms/quotelinks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotelinks-llms.txt
- group: agent
  href: https://artifacts.apis.io/quotelinks/well-known/quotelinks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quotelinks-well-known.yml
- group: other
  href: https://artifacts.apis.io/quotelinks/hosts/quotelinks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quotelinks-hosts.yml
- group: auth
  href: https://artifacts.apis.io/quotelinks/security/quotelinks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotelinks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quotelinks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quotelinks.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.quotelinks.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.quotelinks.com/api/sec-fundamentals/#quick-start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quotelinks.com/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quotelinks.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://www.quotelinks.com/contact.html
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/quotelinks/quotelinks-apis
coverage:
  checked: '2026-11-08'
  detail: The SEC Fundamentals API documentation is HTML only and provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.quotelinks.com/api/sec-fundamentals/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Quotelinks provides free JSON APIs delivering standardized SEC financial statements, company profiles, and filings for over 21,000 public companies, as well as European Central Bank exchange rates since 1999. All endpoints are open, require no API key, and support CORS, enabling developers to integrate financial and currency data easily into applications.
image: https://www.quotelinks.com/images/quotelinks-card.png
json_schemas:
- name: GetV1CompanyIdResponse
  property_count: 18
  slug: quotelinks-get-v1-company-id-response
- name: GetV1FilingsIdResponse
  property_count: 8
  slug: quotelinks-get-v1-filings-id-response
- name: GetV1FinancialsIdResponse
  property_count: 8
  slug: quotelinks-get-v1-financials-id-response
- name: GetV1FxHistoryCurrencyResponse
  property_count: 5
  slug: quotelinks-get-v1-fx-history-currency-response
- name: GetV1IndustriesSicResponse
  property_count: 7
  slug: quotelinks-get-v1-industries-sic-response
- name: GetV1StatusResponse
  property_count: 8
  slug: quotelinks-get-v1-status-response
jsonld:
- class_count: 7
  name: Quotelinks Context
  property_count: 47
  slug: quotelinks-context
layout: provider
modified: '2026-11-08'
name: Quotelinks
nav: Providers
network: true
overview: 'Quotelinks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Financial Data, Stocks, SEC, and Exchange Rates.


  The Quotelinks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quotelinks'' developer surface includes authentication, documentation, API reference, getting-started guide, support, and 14 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Quotelinks API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: quotelinks-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 20.6
      score: 17.7
      weight: 0.15
    base: 30.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 48.8
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Quotelinks Authentication
  slug: quotelinks-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Quotelinks Domain Security
  slug: quotelinks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quotelinks
tags:
- Finance
- Financial Data
- Stocks
- SEC
- Exchange Rates
- Free
- No API Key
website: https://www.quotelinks.com/
---
