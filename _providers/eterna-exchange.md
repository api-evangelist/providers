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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public unauthenticated JSON endpoints for USDT‑margined perpetual markets, as documented in the API reference.
  name: Eterna Exchange API
  slug: eterna-exchange-api-2
- baseURL: https://api.eterna.exchange
  baseurl_source: declared
  description: 'Eterna Exchange API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Eterna Exchange API
  slug: eterna-exchange-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/eterna-exchange/capabilities/eterna-exchange-capability-edges.yml
  title: Eterna Exchange Business Capability Map
  type: CapabilityMap
  url: capabilities/eterna-exchange-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/eterna-exchange/rules/eterna-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/eterna-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/eterna-exchange/json-ld/eterna-exchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eterna-exchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/eterna-exchange/vocabulary/eterna-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eterna-exchange-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eterna-exchange/data-model/eterna-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eterna-exchange-data-model.yml
- group: design
  href: https://artifacts.apis.io/eterna-exchange/conformance/eterna-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eterna-exchange-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eterna-exchange/llms/eterna-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eterna-exchange-llms.txt
- group: agent
  href: https://artifacts.apis.io/eterna-exchange/well-known/eterna-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eterna-exchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/eterna-exchange/hosts/eterna-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eterna-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/eterna-exchange/vendors/eterna-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eterna-exchange-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eterna.exchange/terms-privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.eterna.exchange/category/changelog
- group: company
  title: ''
  type: Blog
  url: https://eterna.exchange/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eterna.exchange/category/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eterna.exchange/
- group: auth
  href: https://artifacts.apis.io/eterna-exchange/security/eterna-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eterna-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eterna.exchange/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://eterna.exchange/.well-known/agent-skills/index.json
created: '2026-11-07'
description: Eterna Exchange is a hybrid cryptocurrency exchange offering perpetual futures trading with the performance of centralized exchanges (CEX) and the freedom of decentralized exchanges (DEX). It provides a no‑KYC platform for over 100 trading pairs, targeting both retail and institutional users. The service emphasizes security, low latency, and a suite of advanced trading tools, positioning itself as a bridge between traditional finance and decentralized finance.
image: https://eterna.exchange/Final_Proposal_Eterna.png
json_schemas:
- name: GetIntegrationsCoingeckoContractsResponse
  property_count: 21
  slug: eterna-exchange-get-integrations-coingecko-contracts-response
- name: GetIntegrationsCoingeckoOrderbookResponse
  property_count: 4
  slug: eterna-exchange-get-integrations-coingecko-orderbook-response
jsonld:
- class_count: 2
  name: Eterna Exchange Context
  property_count: 24
  slug: eterna-exchange-context
layout: provider
modified: '2026-11-07'
name: Eterna Exchange
nav: Providers
network: true
overview: 'Eterna Exchange is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Exchange, Hybrid, Perpetual Futures, and NoKYC.


  The Eterna Exchange catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eterna Exchange''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Eterna Exchange API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: eterna-exchange-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 20.6
      score: 15.3
      weight: 0.15
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 20.2
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eterna Exchange Domain Security
  slug: eterna-exchange-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: eterna-exchange
tags:
- Cryptocurrency
- Exchange
- Hybrid
- Perpetual Futures
- NoKYC
website: https://eterna.exchange/
---
