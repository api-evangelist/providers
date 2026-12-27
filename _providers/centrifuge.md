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
    auth_clarity: false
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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Centrifuge provides a GraphQL API for interacting with asset pools and financing requests, as documented on the developer portal.
  name: Centrifuge API
  slug: centrifuge-api-2
- baseURL: https://api.centrifuge.io
  baseurl_source: declared
  conformant_ops: 1
  description: 'Centrifuge API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: Centrifuge API
  slug: centrifuge-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/centrifuge/capabilities/centrifuge-capability-edges.yml
  title: Centrifuge Business Capability Map
  type: CapabilityMap
  url: capabilities/centrifuge-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/centrifuge/rules/centrifuge-rules.yml
  title: ''
  type: Spectral
  url: rules/centrifuge-rules.yml
- group: design
  href: https://artifacts.apis.io/centrifuge/json-ld/centrifuge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/centrifuge-context.jsonld
- group: design
  href: https://artifacts.apis.io/centrifuge/vocabulary/centrifuge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/centrifuge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/centrifuge/data-model/centrifuge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/centrifuge-data-model.yml
- group: design
  href: https://artifacts.apis.io/centrifuge/conformance/centrifuge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centrifuge-conformance.yml
- group: other
  href: https://artifacts.apis.io/centrifuge/grpc/p2p.proto
  title: ''
  type: Protobuf
  url: grpc/p2p.proto
- group: other
  href: https://artifacts.apis.io/centrifuge/grpc/generic.proto
  title: ''
  type: Protobuf
  url: grpc/generic.proto
- group: other
  href: https://artifacts.apis.io/centrifuge/grpc/error.proto
  title: ''
  type: Protobuf
  url: grpc/error.proto
- group: other
  href: https://artifacts.apis.io/centrifuge/grpc/entity.proto
  title: ''
  type: Protobuf
  url: grpc/entity.proto
- group: other
  href: https://artifacts.apis.io/centrifuge/grpc/document_common.proto
  title: ''
  type: Protobuf
  url: grpc/document_common.proto
- group: other
  href: https://artifacts.apis.io/centrifuge/grpc/coredocument.proto
  title: ''
  type: Protobuf
  url: grpc/coredocument.proto
- group: agent
  href: https://artifacts.apis.io/centrifuge/llms/centrifuge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/centrifuge-llms.txt
- group: other
  href: https://artifacts.apis.io/centrifuge/hosts/centrifuge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centrifuge-hosts.yml
- group: other
  href: https://artifacts.apis.io/centrifuge/vendors/centrifuge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/centrifuge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centrifuge.io/terms
- group: company
  title: ''
  type: Newsroom
  url: https://centrifuge.io/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/centrifuge/
- group: company
  title: ''
  type: Blog
  url: https://centrifuge.io/blog
- group: auth
  href: https://artifacts.apis.io/centrifuge/security/centrifuge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centrifuge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centrifuge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.centrifuge.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.centrifuge.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.centrifuge.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.centrifuge.io/
- group: commercial
  href: https://artifacts.apis.io/centrifuge/terms/centrifuge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centrifuge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centrifuge/eligibility/centrifuge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centrifuge-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/centrifuge/data-license/centrifuge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/centrifuge-data-license.yml
created: '2026-10-29'
description: Centrifuge is a decentralized finance (DeFi) platform that enables businesses to tokenize real‑world assets and obtain financing through blockchain technology. The company provides a GraphQL API that developers can use to interact with asset pools, submit financing requests, and retrieve on‑chain data. Backed by Crane Venture Partners, Centrifuge focuses on bridging traditional finance and decentralized ecosystems, offering tools for asset originators, investors, and developers.
image: https://cdn.prod.website-files.com/6706324b4c48131ee537ff96/687e239782203000d816ce87_Centrifuge%20OpenGraph%20-%20Home.png
json_schemas:
- name: GetBridgeQuoteResponse
  property_count: 10
  slug: centrifuge-get-bridge-quote-response
- name: GetBridgeRoutesResponse
  property_count: 15
  slug: centrifuge-get-bridge-routes-response
- name: GetBridgeStatusResponse
  property_count: 8
  slug: centrifuge-get-bridge-status-response
- name: GetBridgeTransactionTxhashResponse
  property_count: 8
  slug: centrifuge-get-bridge-transaction-txhash-response
- name: GetPingResponse
  property_count: 2
  slug: centrifuge-get-ping-response
- name: GetTokensAddressTotalIssuanceResponse
  property_count: 1
  slug: centrifuge-get-tokens-address-total-issuance-response
jsonld:
- class_count: 7
  name: Centrifuge Context
  property_count: 32
  slug: centrifuge-context
layout: provider
modified: '2026-10-29'
name: Centrifuge
nav: Providers
network: true
overview: 'Centrifuge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Asset-Tokenization, Blockchain, and Fintech.


  The Centrifuge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Centrifuge''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 24 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Centrifuge API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: centrifuge-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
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
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/centrifuge/centrifuge-2026-11-03T123656.png
security:
- kind: domain-security
  name: Centrifuge Domain Security
  slug: centrifuge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: centrifuge
tags:
- Company
- DeFi
- Asset-Tokenization
- Blockchain
- Fintech
website: https://centrifuge.io/
---
