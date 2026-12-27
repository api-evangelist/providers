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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: deBridge Agentic Access
  operation_count: 38
  slug: debridge-com-agentic-access
  summary_line: 38 operations · 4 acting
api_count: 2
apis:
- baseURL: https://dln.debridge.finance
  baseurl_source: declared
  description: The AppControllerV10 API from deBridge — 3 operation(s) for appcontrollerv10.
  name: deBridge App Controller V10 API
  slug: debridge-com-appcontrollerv10-api
- baseURL: https://dln.debridge.finance
  baseurl_source: declared
  description: The DLN API from deBridge — 6 operation(s) for dln.
  name: deBridge DLN API
  slug: debridge-com-dln-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Orders API from deBridge — 8 operation(s) for orders.
  name: deBridge Orders API
  slug: debridge-com-orders-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The SameChainSwap API from deBridge — 2 operation(s) for samechainswap.
  name: deBridge Same Chain Swap API
  slug: debridge-com-samechainswap-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Satistics API from deBridge — 4 operation(s) for satistics.
  name: deBridge Satistics API
  slug: debridge-com-satistics-api
- baseURL: https://dln.debridge.finance
  baseurl_source: declared
  description: The single chain swap API from deBridge — 2 operation(s) for single chain swap.
  name: deBridge single chain swap API
  slug: debridge-com-single-chain-swap-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The TokenMetadata API from deBridge — 2 operation(s) for tokenmetadata.
  name: deBridge Token Metadata API
  slug: debridge-com-tokenmetadata-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Transaction API from deBridge — 2 operation(s) for transaction.
  name: deBridge Transaction API
  slug: debridge-com-transaction-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Users API from deBridge — 2 operation(s) for users.
  name: deBridge Users API
  slug: debridge-com-users-api
- baseURL: https://dln.debridge.finance
  baseurl_source: declared
  description: The utils API from deBridge — 3 operation(s) for utils.
  name: deBridge Utils API
  slug: debridge-com-utils-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Order Events API from deBridge — 1 operation(s) for order events.
  name: deBridge Order Events API
  slug: debridge-com-order-events-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Referral Program API from deBridge — 3 operation(s) for referral program.
  name: deBridge Referral Program API
  slug: debridge-com-referral-program-api
- baseURL: https://dln-api.debridge.finance
  baseurl_source: declared
  description: The Terms And Conditions API from deBridge — 3 operation(s) for terms and conditions.
  name: deBridge Terms And Conditions API
  slug: debridge-com-terms-and-conditions-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/debridge-com/capabilities/debridge-com-capability-edges.yml
  title: deBridge Business Capability Map
  type: CapabilityMap
  url: capabilities/debridge-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/debridge-com/agentic-access/debridge-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debridge-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/debridge-com/rules/debridge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/debridge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/debridge-com/json-ld/debridge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/debridge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/debridge-com/vocabulary/debridge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/debridge-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/debridge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/debridge-com/data-model/debridge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/debridge-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/debridge-com/authentication/debridge-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/debridge-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/debridge-com/errors/debridge-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/debridge-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/debridge-com/conformance/debridge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/debridge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/debridge-com/llms/debridge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debridge-com-llms.txt
- group: other
  href: https://artifacts.apis.io/debridge-com/a2a/debridge-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/debridge-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/debridge-com/well-known/debridge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/debridge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/debridge-com/hosts/debridge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/debridge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/debridge-com/vendors/debridge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/debridge-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://debridge.com/support/
- group: auth
  title: ''
  type: Security
  url: https://debridge.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/debridge-finance
- group: company
  title: ''
  type: Blog
  url: https://debridge.com/learn/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.debridge.com/home/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.debridge.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.debridge.com/
- group: auth
  href: https://artifacts.apis.io/debridge-com/security/debridge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debridge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://debridge.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/debridge-finance/debridge-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.debridge.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.debridge.com/.well-known/skills/index.json
created: '2026-11-05'
description: deBridge provides an instant cross‑chain swap and transfer protocol, enabling users to move tokens across multiple blockchain networks such as Ethereum, BSC, Solana, Polygon and more. The platform offers a decentralized bridge with low fees, fast finality, and a developer‑friendly API for integrating cross‑chain functionality into dApps, wallets and services.
image: https://cdn.debridge.finance/images/preview/main.jpg
json_schemas:
- name: ChainTransactionResponseV10
  property_count: 10
  slug: debridge-com-chain-transaction-response-v10
- name: DailySatisticResponseDTO
  property_count: 2
  slug: debridge-com-daily-satistic-response-dto
- name: DlnOrderCreateTxResponse
  property_count: 14
  slug: debridge-com-dln-order-create-tx-response
- name: DlnOrderQuoteResponse
  property_count: 12
  slug: debridge-com-dln-order-quote-response
- name: DlnOrderResponse
  property_count: 4
  slug: debridge-com-dln-order-response
- name: DlnOrderStatusResponse
  property_count: 2
  slug: debridge-com-dln-order-status-response
- name: ExtcallExecutionFullProgressDTO
  property_count: 2
  slug: debridge-com-extcall-execution-full-progress-dto
- name: LockedAssetChainDTO
  property_count: 2
  slug: debridge-com-locked-asset-chain-dto
- name: OrderDTO
  property_count: 32
  slug: debridge-com-order-dto
- name: OrderGiveOfferRequestDTO
  property_count: 5
  slug: debridge-com-order-give-offer-request-dto
- name: OrderGiveOfferResponseDTO
  property_count: 2
  slug: debridge-com-order-give-offer-response-dto
- name: OrderIdsDTO
  property_count: 1
  slug: debridge-com-order-ids-dto
- name: OrderLiteDTO
  property_count: 19
  slug: debridge-com-order-lite-dto
- name: OrdersRequestDTO
  property_count: 18
  slug: debridge-com-orders-request-dto
- name: OrdersSatisticsDTO
  property_count: 10
  slug: debridge-com-orders-satistics-dto
- name: ReferralProgramLeaderboardRequestDTO
  property_count: 3
  slug: debridge-com-referral-program-leaderboard-request-dto
- name: ReferralProgramLeaderboardResponseDTO
  property_count: 3
  slug: debridge-com-referral-program-leaderboard-response-dto
- name: ReferralStatisticsDTO
  property_count: 5
  slug: debridge-com-referral-statistics-dto
- name: ReferredUsersResponseDTO
  property_count: 2
  slug: debridge-com-referred-users-response-dto
- name: SameChainSwapDTO
  property_count: 12
  slug: debridge-com-same-chain-swap-dto
- name: SignConditionsRequestDTO
  property_count: 2
  slug: debridge-com-sign-conditions-request-dto
- name: SolanaCreateOrderEventDTO
  property_count: 9
  slug: debridge-com-solana-create-order-event-dto
- name: TermsAndConditionsDTO
  property_count: 2
  slug: debridge-com-terms-and-conditions-dto
- name: TokenListResponse
  property_count: 1
  slug: debridge-com-token-list-response
- name: TokensMetadataListResponseDTO
  property_count: 2
  slug: debridge-com-tokens-metadata-list-response-dto
- name: UserLeaderboardRequestDTO
  property_count: 3
  slug: debridge-com-user-leaderboard-request-dto
- name: UserLeaderboardResponseDTO
  property_count: 3
  slug: debridge-com-user-leaderboard-response-dto
jsonld:
- class_count: 94
  name: Debridge Com Context
  property_count: 250
  slug: debridge-com-context
layout: provider
modified: '2026-11-05'
name: deBridge
nav: Providers
network: true
overview: 'deBridge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including App Controller V10 API, DLN API, Orders API, and 10 more. Tagged areas include Cross-Chain Bridge, DeFi Infrastructure, Crypto Swaps, and Analytics.


  The deBridge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  deBridge''s developer surface includes authentication, support, engineering blog, getting-started guide, API reference, and 22 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: deBridge API Rules
  rule_count: 40
  severity_counts:
    error: 31
    hint: 0
    info: 4
    warn: 5
  slug: debridge-com-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: deBridge Authentication
  slug: debridge-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: deBridge Domain Security
  slug: debridge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: debridge-com-sign-terms
  slug: debridge-com-sign-terms
  url: https://artifacts.apis.io/debridge-com/skills/debridge-com-sign-terms.md
slug: debridge-com
tags:
- Cross-Chain Bridge
- DeFi Infrastructure
- Crypto Swaps
- Analytics
website: https://debridge.com/
---
