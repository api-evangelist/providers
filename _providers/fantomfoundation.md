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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fantomfoundation Agentic Access
  operation_count: 17
  slug: fantomfoundation-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The account API from Fantomfoundation, for account.
  name: Fantomfoundation Account API
  slug: fantomfoundation-account-api
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The block API from Fantomfoundation, for block.
  name: Fantomfoundation Block API
  slug: fantomfoundation-block-api
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The delegator API from Fantomfoundation, for delegator.
  name: Fantomfoundation Delegator API
  slug: fantomfoundation-delegator-api
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The epoch API from Fantomfoundation, for epoch.
  name: Fantomfoundation Epoch API
  slug: fantomfoundation-epoch-api
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The latest data API from Fantomfoundation, for latest data.
  name: Fantomfoundation latest data API
  slug: fantomfoundation-latest-data-api
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The staker API from Fantomfoundation, for staker.
  name: Fantomfoundation Staker API
  slug: fantomfoundation-staker-api
- baseURL: http://3.136.216.35:3100
  baseurl_source: declared
  description: The transaction API from Fantomfoundation, for transaction.
  name: Fantomfoundation Transaction API
  slug: fantomfoundation-transaction-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/fantomfoundation/capabilities/fantomfoundation-capability-edges.yml
  title: Fantomfoundation Business Capability Map
  type: CapabilityMap
  url: capabilities/fantomfoundation-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fantomfoundation/agentic-access/fantomfoundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fantomfoundation-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fantomfoundation/rules/fantomfoundation-rules.yml
  title: ''
  type: Spectral
  url: rules/fantomfoundation-rules.yml
- group: design
  href: https://artifacts.apis.io/fantomfoundation/json-ld/fantomfoundation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fantomfoundation-context.jsonld
- group: design
  href: https://artifacts.apis.io/fantomfoundation/vocabulary/fantomfoundation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fantomfoundation-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fantomfoundation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fantomfoundation/data-model/fantomfoundation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fantomfoundation-data-model.yml
- group: design
  href: https://artifacts.apis.io/fantomfoundation/conformance/fantomfoundation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fantomfoundation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fantomfoundation/llms/fantomfoundation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fantomfoundation-llms.txt
- group: agent
  href: https://artifacts.apis.io/fantomfoundation/well-known/fantomfoundation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fantomfoundation-well-known.yml
- group: other
  href: https://artifacts.apis.io/fantomfoundation/hosts/fantomfoundation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fantomfoundation-hosts.yml
- group: other
  href: https://artifacts.apis.io/fantomfoundation/vendors/fantomfoundation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fantomfoundation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fantom.foundation/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fantom.foundation/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fantom-Foundation
- group: company
  title: ''
  type: Blog
  url: https://blog.fantom.foundation/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fantom.foundation/build-on-opera/api/graphql/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fantom.foundation/
- group: auth
  href: https://artifacts.apis.io/fantomfoundation/security/fantomfoundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fantomfoundation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fantom.foundation
created: '2026-12-01'
description: Fantom Foundation is a blockchain platform focused on delivering high-performance, scalable, and secure decentralized applications. It provides a suite of tools and services including a fast EVM-compatible network, staking mechanisms, developer documentation, and ecosystem support for DeFi, gaming, and NFTs. The foundation aims to foster innovation through open-source collaboration, robust infrastructure, and community-driven governance.
image: https://fantom.foundation/assets/logo/Fantom-1.png
json_schemas:
- name: Block
  property_count: 7
  slug: fantomfoundation-block
- name: DelegatorObject
  property_count: 9
  slug: fantomfoundation-delegator-object
- name: meta
  property_count: 1
  slug: fantomfoundation-meta
- name: StakerObject
  property_count: 22
  slug: fantomfoundation-staker-object
- name: TransactionForAccountEndpoint
  property_count: 10
  slug: fantomfoundation-transaction-for-account-endpoint
- name: Transaction
  property_count: 20
  slug: fantomfoundation-transaction
jsonld:
- class_count: 8
  name: Fantomfoundation Context
  property_count: 54
  slug: fantomfoundation-context
layout: provider
modified: '2026-12-01'
name: Fantomfoundation
nav: Providers
network: true
overview: 'Fantomfoundation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Block API, Delegator API, and 4 more. Tagged areas include Blockchain, DeFi, Cryptocurrency, Open Source, and Ecosystem.


  The Fantomfoundation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fantomfoundation''s developer surface includes engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Fantomfoundation API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: fantomfoundation-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 37.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Fantomfoundation Domain Security
  slug: fantomfoundation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fantomfoundation
tags:
- Blockchain
- DeFi
- Cryptocurrency
- Open Source
- Ecosystem
website: https://fantom.foundation
---
