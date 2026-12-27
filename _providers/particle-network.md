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
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Particle Network Agentic Access
  operation_count: 12
  slug: particle-network-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://rpc.particle.network/evm-chain
  baseurl_source: declared
  description: The Particle Network Enhanced RPC API from Particle Network, for particle network enhanced rpc.
  name: Particle Network Particle Network Enhanced RPC API
  slug: particle-network-particle-network-enhanced-rpc-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/particle-network/agentic-access/particle-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/particle-network-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/particle-network/rules/particle-network-rules.yml
  title: ''
  type: Spectral
  url: rules/particle-network-rules.yml
- group: design
  href: https://artifacts.apis.io/particle-network/json-ld/particle-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/particle-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/particle-network/vocabulary/particle-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/particle-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/particle-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/particle-network/data-model/particle-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/particle-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/particle-network/conformance/particle-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/particle-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/particle-network/llms/particle-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/particle-network-llms.txt
- group: other
  href: https://artifacts.apis.io/particle-network/a2a/particle-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/particle-network-a2a.yml
- group: agent
  href: https://artifacts.apis.io/particle-network/well-known/particle-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/particle-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/particle-network/hosts/particle-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/particle-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/particle-network/vendors/particle-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/particle-network-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.particle.network/intro/tos/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.particle.network/intro/tos/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Particle-Network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.particle.network/intro/introduction
- group: company
  title: ''
  type: Blog
  url: https://blog.particle.network
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.particle.network/universal-accounts/web-quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.particle.network/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.particle.network/llms.txt
- group: auth
  href: https://artifacts.apis.io/particle-network/authentication/particle-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/particle-network-authentication.yml
- group: auth
  href: https://artifacts.apis.io/particle-network/security/particle-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/particle-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://particle.network
created: '2026-12-18'
description: Particle Network provides a universal transaction layer for Web3 applications, enabling stablecoins, tokenized stocks, prediction markets, trading platforms, perpetual contracts, on‑chain payments, and more. It aims to simplify on‑chain interactions for developers by offering SDKs, APIs, and infrastructure that abstract away blockchain complexities, fostering seamless integration of decentralized finance features into apps.
json_schemas:
- name: CrosschainGetNFTsResponse
  property_count: 3
  slug: particle-network-crosschain-get-nfts-response
- name: GetNFTsResponse
  property_count: 3
  slug: particle-network-get-nfts-response
- name: GetPendingTransactionsByAddressResponse
  property_count: 3
  slug: particle-network-get-pending-transactions-by-address-response
- name: GetPriceResponse
  property_count: 3
  slug: particle-network-get-price-response
- name: GetTokensAndNFTsResponse
  property_count: 3
  slug: particle-network-get-tokens-and-nfts-response
- name: GetTransactionsByAddressResponse
  property_count: 3
  slug: particle-network-get-transactions-by-address-response
jsonld:
- class_count: 2
  name: Particle Network Context
  property_count: 6
  slug: particle-network-context
layout: provider
modified: '2026-12-18'
name: Particle Network
nav: Providers
network: true
overview: 'Particle Network publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Particle Network Enhanced RPC API. Tagged areas include Company, Web3, Blockchain, Payments, and SDK.


  The Particle Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Particle Network''s developer surface includes engineering blog, getting-started guide, documentation, API reference, authentication, and 18 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Particle Network API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: particle-network-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 52.9
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Particle Network Authentication
  slug: particle-network-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Particle Network Domain Security
  slug: particle-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: particle-network-fetch-tokens-and-nfts
  slug: particle-network-fetch-tokens-and-nfts
  url: https://artifacts.apis.io/particle-network/skills/particle-network-fetch-tokens-and-nfts.md
slug: particle-network
tags:
- Company
- Web3
- Blockchain
- Payments
- SDK
website: https://particle.network
---
