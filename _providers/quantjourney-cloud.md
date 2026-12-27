---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    operation_distinctiveness: mostly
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
  score: 35.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: QuantJourney API provides access to financial data and analytics services.
  name: QuantJourney API
  slug: quantjourney-api
- baseURL: https://agents.quantjourney.cloud
  baseurl_source: declared
  description: 'QuantJourney API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: QuantJourney API
  slug: quantjourney-cloud-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/quantjourney-cloud/capabilities/quantjourney-cloud-capability-edges.yml
  title: QuantJourney Business Capability Map
  type: CapabilityMap
  url: capabilities/quantjourney-cloud-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/quantjourney-cloud/plans/quantjourney-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantjourney-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quantjourney-cloud/rules/quantjourney-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/quantjourney-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/quantjourney-cloud/json-ld/quantjourney-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quantjourney-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/quantjourney-cloud/vocabulary/quantjourney-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quantjourney-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quantjourney-cloud/data-model/quantjourney-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quantjourney-cloud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/quantjourney-cloud/authentication/quantjourney-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantjourney-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/quantjourney-cloud/conformance/quantjourney-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantjourney-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quantjourney-cloud/llms/quantjourney-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantjourney-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/quantjourney-cloud/a2a/quantjourney-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/quantjourney-cloud-a2a.yml
- group: agent
  href: https://artifacts.apis.io/quantjourney-cloud/well-known/quantjourney-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantjourney-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantjourney-cloud/hosts/quantjourney-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantjourney-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantjourney-cloud/vendors/quantjourney-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quantjourney-cloud-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.quantjourney.cloud/status
- group: auth
  title: ''
  type: Security
  url: https://api.quantjourney.cloud/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantjourneyorg
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quantjourney.cloud/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.quantjourney.com/
- group: auth
  href: https://artifacts.apis.io/quantjourney-cloud/security/quantjourney-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantjourney-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantjourney.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://api.quantjourney.cloud/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.quantjourney.cloud/
- group: company
  title: ''
  type: Blog
  url: https://quantjourney.cloud/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantjourney.cloud/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantjourney.cloud/terms-of-usage/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.quantjourney.cloud/pricing
coverage:
  checked: '2026-11-22'
  detail: Documentation is rendered HTML with no OpenAPI/AsyncAPI/GraphQL spec discovered.
  evidence:
  - status: 302
    url: https://api.quantjourney.cloud/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QuantJourney provides investment technology and engineering solutions, building platforms, extending capabilities, and integrating systems for hedge funds, family offices, and fund managers. Their services include portfolio and risk tools, data pipelines, AI research environments, and dedicated private infrastructure, all tailored to modern investment firms.
image: https://quantjourney.cloud/og-institutional-v2.png
json_schemas:
- name: GetMarketDataStocksSymbolQuoteResponse
  property_count: 14
  slug: quantjourney-cloud-get-market-data-stocks-symbol-quote-response
- name: GetV2MarketDataCryptoBtcQuoteResponse
  property_count: 12
  slug: quantjourney-cloud-get-v2-market-data-crypto-btc-quote-response
- name: GetV2MarketDataOptionsAaplChainResponse
  property_count: 4
  slug: quantjourney-cloud-get-v2-market-data-options-aapl-chain-response
- name: GetV2MarketDataStocksAaplHistoryResponse
  property_count: 5
  slug: quantjourney-cloud-get-v2-market-data-stocks-aapl-history-response
- name: GetV2MarketDataStocksAaplIndicatorsResponse
  property_count: 3
  slug: quantjourney-cloud-get-v2-market-data-stocks-aapl-indicators-response
- name: GetV2MarketDataStocksAaplQuoteResponse
  property_count: 14
  slug: quantjourney-cloud-get-v2-market-data-stocks-aapl-quote-response
jsonld:
- class_count: 22
  name: Quantjourney Cloud Context
  property_count: 46
  slug: quantjourney-cloud-context
layout: provider
modified: '2026-11-22'
name: QuantJourney
nav: Providers
network: true
overview: 'QuantJourney is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Investment, Technology, Engineering, Finance, and Platform.


  The QuantJourney catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuantJourney''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: QuantJourney Plans Pricing
  plan_count: 2
  slug: quantjourney-cloud-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: QuantJourney API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 1
  slug: quantjourney-cloud-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 36.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: QuantJourney Authentication
  slug: quantjourney-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: QuantJourney Domain Security
  slug: quantjourney-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantjourney-cloud
tags:
- Investment
- Technology
- Engineering
- Finance
- Platform
website: https://quantjourney.cloud/
---
