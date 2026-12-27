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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public HTTP API for partners, providing swaps, bridge, and data endpoints.
  name: SODAX HTTP API
  slug: sodax-http-api
- baseURL: https://api.sodax.com
  baseurl_source: declared
  description: 'sodax-com API as documented publicly: 72 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: sodax-com API
  slug: sodax-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/sodax-com/capabilities/sodax-com-capability-edges.yml
  title: sodax-com Business Capability Map
  type: CapabilityMap
  url: capabilities/sodax-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sodax-com/well-known/sodax-com-sodax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sodax-com-sodax-security.txt
- group: design
  href: https://artifacts.apis.io/sodax-com/rules/sodax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sodax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sodax-com/json-ld/sodax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sodax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sodax-com/vocabulary/sodax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sodax-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sodax-com/data-model/sodax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sodax-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sodax-com/security/sodax-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sodax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sodax-com/authentication/sodax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sodax-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sodax-com/conformance/sodax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sodax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sodax-com/llms/sodax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sodax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sodax-com/a2a/sodax-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sodax-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sodax-com/well-known/sodax-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sodax-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/sodax-com/well-known/sodax-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sodax-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sodax-com/well-known/sodax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sodax-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sodax-com/well-known/sodax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sodax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sodax-com/hosts/sodax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sodax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sodax-com/vendors/sodax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sodax-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sodax.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.sodax.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sodax.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sodax.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.sodax.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sodax.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sodax.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sodax.com`
- group: auth
  href: https://artifacts.apis.io/sodax-com/security/sodax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sodax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sodax-com/security/sodax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sodax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sodax.com/
coverage:
  detail: The provider's documentation lists base URLs and routes but does not publish any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.sodax.com/developers/http-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SODAX offers an API that lets developers of decentralized finance products integrate cross‑network trading, yield and lending across 21 blockchains with a single API key. The service provides unified liquidity, instant pricing and execution without building bridges or managing per‑network pools. It is aimed at wallets, DEXs, aggregators, lending platforms and other DeFi applications that need to offer users cross‑chain asset exposure.
image: https://sodax-cludpybq0-icon-foundation.vercel.app/link-preview.png
json_schemas:
- name: GetSolverVolumeResponse
  property_count: 3
  slug: sodax-com-get-solver-volume-response
- name: GetSubmitTxStatusResponse
  property_count: 5
  slug: sodax-com-get-submit-tx-status-response
- name: GetV1BeOracleCandlesResponse
  property_count: 4
  slug: sodax-com-get-v1-be-oracle-candles-response
- name: GetV1SwapsSubmitTxStatusResponse
  property_count: 5
  slug: sodax-com-get-v1-swaps-submit-tx-status-response
- name: PostSubmitTxRequest
  property_count: 5
  slug: sodax-com-post-submit-tx-request
- name: PostV1SwapsSubmitTxRequest
  property_count: 5
  slug: sodax-com-post-v1-swaps-submit-tx-request
jsonld:
- class_count: 41
  name: Sodax Com Context
  property_count: 39
  slug: sodax-com-context
layout: provider
modified: '2026-11-24'
name: sodax-com
nav: Providers
network: true
overview: 'sodax-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Cross-Chain, Liquidity, Trading, and Lending.


  The sodax-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  sodax-com''s developer surface includes authentication, support, pricing, getting-started guide, documentation, and 23 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: sodax-com API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: sodax-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 33.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.9
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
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
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: sodax-com Authentication
  slug: sodax-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sodax-com Domain Security
  slug: sodax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: sodax-com Vulnerability Disclosure
  slug: sodax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sodax-com
tags:
- DeFi
- Cross-Chain
- Liquidity
- Trading
- Lending
- Wallets
website: https://sodax.com/
---
