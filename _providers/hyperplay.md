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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HyperPlay provides a web3-native game launcher API for native games (EVM) exposing JSON RPC endpoints to interact with wallets.
  name: HyperPlay API
  slug: hyperplay-api-2
- baseURL: https://store.hyperplay.xyz
  baseurl_source: declared
  description: HyperPlay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: HyperPlay API
  slug: hyperplay-api
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://www.coinfello.com/
- group: auth
  href: https://artifacts.apis.io/hyperplay/well-known/hyperplay-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hyperplay-app-security.txt
- group: design
  href: https://artifacts.apis.io/hyperplay/rules/hyperplay-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperplay-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperplay/json-ld/hyperplay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperplay-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperplay/vocabulary/hyperplay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperplay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hyperplay/data-model/hyperplay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperplay-data-model.yml
- group: design
  href: https://artifacts.apis.io/hyperplay/conformance/hyperplay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperplay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hyperplay/llms/hyperplay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperplay-llms.txt
- group: other
  href: https://artifacts.apis.io/hyperplay/a2a/hyperplay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hyperplay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hyperplay/well-known/hyperplay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperplay-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coinfello.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.coinfello.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coinfello.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.coinfello.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coinfello.com/agent/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hyperplay.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hyperplay.xyz\
- group: other
  href: https://artifacts.apis.io/hyperplay/hosts/hyperplay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hyperplay-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyperplay/vendors/hyperplay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hyperplay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hyperplay/security/hyperplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperplay-domain-security.yml
coverage:
  detail: Documentation provides API details but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs.hyperplay.xyz/developer-docs/api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: CoinFello Labs, formerly HyperPlay Labs, built HyperPlay, a launcher for blockchain-based and traditional PC games. The company now operates as CoinFello, an AI crypto agent that works with a user's wallet. hyperplay.xyz redirects to coinfello.com. a unified client. It provides a storefront, wallet integration, and social features, aiming to simplify access to decentralized gaming experiences while supporting developers with distribution tools and analytics.
image: https://coinfello.com/coinfello-opengraph.jpg
json_schemas:
- name: PostApiA2ARequest
  property_count: 4
  slug: hyperplay-post-api-a2-arequest
- name: PostApiAuthSiweVerifyRequest
  property_count: 4
  slug: hyperplay-post-api-auth-siwe-verify-request
- name: PostCallcontractRequest
  property_count: 7
  slug: hyperplay-post-callcontract-request
- name: PostCallcontractResponse
  property_count: 2
  slug: hyperplay-post-callcontract-response
- name: PostEthRequest
  property_count: 5
  slug: hyperplay-post-eth-request
- name: PostRequest
  property_count: 2
  slug: hyperplay-post-request
jsonld:
- class_count: 9
  name: Hyperplay Context
  property_count: 17
  slug: hyperplay-context
layout: provider
modified: '2026-12-03'
name: CoinFello (formerly HyperPlay)
nav: Providers
network: true
overview: 'CoinFello (formerly HyperPlay) is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including HyperPlay API, and 1 more. Tagged areas include DeFi, AI Agents, Crypto Automation, and Smart Contract Execution.


  The CoinFello (formerly HyperPlay) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoinFello (formerly HyperPlay)''s developer surface includes getting-started guide, documentation, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: CoinFello (formerly HyperPlay) API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: hyperplay-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.67
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 29.8
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperplay/hyperplay-2026-12-08T215640.png
security:
- kind: domain-security
  name: CoinFello (formerly HyperPlay) Domain Security
  slug: hyperplay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyperplay
tags:
- DeFi
- AI Agents
- Crypto Automation
- Smart Contract Execution
website: https://www.coinfello.com/
---
