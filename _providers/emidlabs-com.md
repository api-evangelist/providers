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
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides endpoints for backtesting quantitative trading strategies, including data retrieval, execution, and result analysis.
  name: Backtesting API
  slug: backtesting-api
- baseURL: https://backtest.emidlabs.com/api/public/v1
  baseurl_source: declared
  description: 'EmidLabs API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: EmidLabs API
  slug: emidlabs-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/emidlabs-com/rules/emidlabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/emidlabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/emidlabs-com/json-ld/emidlabs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emidlabs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/emidlabs-com/vocabulary/emidlabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emidlabs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emidlabs-com/data-model/emidlabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emidlabs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/emidlabs-com/conventions/emidlabs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emidlabs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/emidlabs-com/authentication/emidlabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emidlabs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/emidlabs-com/conformance/emidlabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emidlabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emidlabs-com/llms/emidlabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emidlabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/emidlabs-com/hosts/emidlabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emidlabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emidlabs-com/vendors/emidlabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emidlabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emidlabs.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://emidlabs.com/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emidlabs.com/en/privacy
- group: auth
  href: https://artifacts.apis.io/emidlabs-com/security/emidlabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emidlabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emidlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://emidlabs.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://emidlabs.com/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://emidlabs.com/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://emidlabs.com/en#pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.emidlabs.com/login
created: '2026-11-06'
description: EmidLabs provides API‑first infrastructure for quantitative intelligence and market execution. It enables dev‑traders, independent quants, and systematic traders to run backtests at scale, iterate strategies programmatically, and build quantitative workflows without building their own back‑testing infrastructure.
json_schemas:
- name: GetBacktestBatchBatchidResultsResponse
  property_count: 9
  slug: emidlabs-com-get-backtest-batch-batchid-results-response
- name: GetBacktestIdResponse
  property_count: 14
  slug: emidlabs-com-get-backtest-id-response
- name: GetConfirmationSourcesIdResponse
  property_count: 11
  slug: emidlabs-com-get-confirmation-sources-id-response
- name: GetSubscriptionsIdResponse
  property_count: 10
  slug: emidlabs-com-get-subscriptions-id-response
- name: GetSubscriptionsIdSignalsResponse
  property_count: 13
  slug: emidlabs-com-get-subscriptions-id-signals-response
- name: PostSubscriptionsRequest
  property_count: 6
  slug: emidlabs-com-post-subscriptions-request
jsonld:
- class_count: 36
  name: Emidlabs Com Context
  property_count: 42
  slug: emidlabs-com-context
layout: provider
modified: '2026-11-06'
name: EmidLabs
nav: Providers
network: true
overview: 'EmidLabs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantitative, Trading, and Infrastructure.


  The EmidLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EmidLabs'' developer surface includes authentication, support, documentation, API reference, getting-started guide, pricing, signup flow, and 13 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: EmidLabs API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 3
  slug: emidlabs-com-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 20.6
      score: 17.7
      weight: 0.15
    base: 33.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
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
  name: EmidLabs Authentication
  slug: emidlabs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EmidLabs Domain Security
  slug: emidlabs-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: emidlabs-com
tags:
- Company
- Quantitative
- Trading
- Infrastructure
website: https://emidlabs.com/
---
