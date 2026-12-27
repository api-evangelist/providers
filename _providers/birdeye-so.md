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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Birdeye Data provides market data APIs for Solana blockchain assets.
  name: Birdeye Data API
  slug: birdeye-data-api
- baseURL: https://public-api.birdeye.so
  baseurl_source: declared
  description: 'Birdeye (Solana data) data API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-10-27); not the provider''s own document.'
  name: Birdeye (Solana data) data API
  slug: data-api
- baseURL: https://public-api.birdeye.so
  baseurl_source: declared
  description: 'Birdeye (Solana data) resources API as documented publicly: 66 operations. Contract generated from the documentation by API Evangelist (2026-10-27); not the provider''s own document.'
  name: Birdeye (Solana data) resources API
  slug: resources-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/birdeye-so/capabilities/birdeye-so-capability-edges.yml
  title: Birdeye (Solana data) Business Capability Map
  type: CapabilityMap
  url: capabilities/birdeye-so-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/birdeye-so/rules/birdeye-so-rules.yml
  title: ''
  type: Spectral
  url: rules/birdeye-so-rules.yml
- group: design
  href: https://artifacts.apis.io/birdeye-so/json-ld/birdeye-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/birdeye-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/birdeye-so/vocabulary/birdeye-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/birdeye-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/birdeye-so/data-model/birdeye-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/birdeye-so-data-model.yml
- group: operate
  href: https://artifacts.apis.io/birdeye-so/changelog/birdeye-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/birdeye-so-changelog.yml
- group: auth
  href: https://artifacts.apis.io/birdeye-so/authentication/birdeye-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/birdeye-so-authentication.yml
- group: design
  href: https://artifacts.apis.io/birdeye-so/conformance/birdeye-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/birdeye-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/birdeye-so/llms/birdeye-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/birdeye-so-llms.txt
- group: other
  href: https://artifacts.apis.io/birdeye-so/a2a/birdeye-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/birdeye-so-a2a.yml
- group: other
  href: https://artifacts.apis.io/birdeye-so/hosts/birdeye-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/birdeye-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/birdeye-so/vendors/birdeye-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/birdeye-so-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.birdeye.so/docs/resources/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.birdeye.so/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://birdeye.so/data-api/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://data.birdeye.so/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://data.birdeye.so/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.birdeye.so/
- group: auth
  href: https://artifacts.apis.io/birdeye-so/security/birdeye-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birdeye-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://birdeye.so/
- group: commercial
  href: https://artifacts.apis.io/birdeye-so/terms/birdeye-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/birdeye-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/birdeye-so/privacy/birdeye-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/birdeye-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/birdeye-so/eligibility/birdeye-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/birdeye-so-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/birdeye-so/ai-preferences/birdeye-so-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/birdeye-so-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/birdeye-so/data-license/birdeye-so-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/birdeye-so-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://data.birdeye.so/docs/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Birdeye (Solana data) provides a comprehensive token tracking and analytics platform for Solana and other blockchain ecosystems. It offers live price data, charts, trade histories, and advanced metrics such as supercharts and perps. Users can explore trending tokens, discover market trends, and access detailed token information through an intuitive web interface and API. The service aims to empower traders, developers, and analysts with real-time on-chain data and insights across multiple chains including Solana, BNB Chain, Ethereum, and more.
image: https://birdeye.so/opengraph-image.png
json_schemas:
- name: GetDefiHistoryPriceResponse
  property_count: 2
  slug: birdeye-so-get-defi-history-price-response
- name: GetDefiMultiPriceResponse
  property_count: 2
  slug: birdeye-so-get-defi-multi-price-response
- name: GetDefiOhlcvPairResponse
  property_count: 2
  slug: birdeye-so-get-defi-ohlcv-pair-response
- name: GetDefiOhlcvResponse
  property_count: 2
  slug: birdeye-so-get-defi-ohlcv-response
- name: GetDefiPriceResponse
  property_count: 2
  slug: birdeye-so-get-defi-price-response
- name: PostDefiMultiPriceResponse
  property_count: 2
  slug: birdeye-so-post-defi-multi-price-response
jsonld:
- class_count: 10
  name: Birdeye So Context
  property_count: 4
  slug: birdeye-so-context
layout: provider
modified: '2026-10-27'
name: Birdeye (Solana data)
nav: Providers
network: true
overview: 'Birdeye (Solana data) is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including data API, resources API, and 1 more. Tagged areas include Company, Blockchain, Data, Analytics, and Tokens.


  The Birdeye (Solana data) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Birdeye (Solana data)''s developer surface includes changelog, authentication, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Birdeye (Solana data) API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: birdeye-so-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 26.4
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/birdeye-so/birdeye-so-2026-11-03T121742.png
security:
- kind: authentication
  name: Birdeye (Solana data) Authentication
  slug: birdeye-so-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Birdeye (Solana data) Domain Security
  slug: birdeye-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: birdeye-so
tags:
- Company
- Blockchain
- Data
- Analytics
- Tokens
website: https://birdeye.so/
---
