---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 159
  human_in_the_loop: 5
  name: Kiln Agentic Access
  operation_count: 339
  slug: kiln-agentic-access
  summary_line: 339 operations · 159 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Manage your Kiln accounts. Accounts are like folders in which you can organize your stakes or clients' stakes. An account can contain stakes on multiple protocols.
  name: Kiln Accounts API
  slug: kiln-accounts-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Algorand protocol
  name: Kiln Algorand (ALGO) API
  slug: kiln-algorand-algo-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Cardano protocol
  name: Kiln Cardano (ADA) API
  slug: kiln-cardano-ada-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Celestia protocol
  name: Kiln Celestia (TIA) API
  slug: kiln-celestia-tia-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the ATOM protocol
  name: Kiln Cosmos (ATOM) API
  slug: kiln-cosmos-atom-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Cronos protocol
  name: Kiln Cronos (CRO) API
  slug: kiln-cronos-cro-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Facilities for the DeFi protocols
  name: Kiln De Fi API
  slug: kiln-defi-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Get deployments of the current organization
  name: Kiln Deployments API
  slug: kiln-deployments-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the DYDX protocol
  name: Kiln DyDx (DYDX) API
  slug: kiln-dydx-dydx-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Ethereum protocol
  name: Kiln Ethereum (ETH) API
  slug: kiln-ethereum-eth-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for OnChain v1 & v2
  name: Kiln Ethereum (OnChain) API
  slug: kiln-ethereum-onchain-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Fetch.IA protocol
  name: Kiln Fetch.ai (FET) API
  slug: kiln-fetch-ai-fet-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Injective protocol
  name: Kiln Injective (INJ) API
  slug: kiln-injective-inj-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Get data on Kiln's validators
  name: Kiln Kiln API
  slug: kiln-kiln-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Near protocol
  name: Kiln Near (NEAR) API
  slug: kiln-near-near-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Noble protocol
  name: Kiln Noble (NOBLE) API
  slug: kiln-noble-noble-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Manage your Kiln organizations.
  name: Kiln Organizations API
  slug: kiln-organizations-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the OSMO protocol
  name: Kiln Osmosis (OSMO) API
  slug: kiln-osmosis-osmo-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Deprecated endpoints that will be removed in a future version. Please use POL endpoints instead. Staking facilities for the Polygon protocol.
  name: Kiln Polygon (MATIC) API
  slug: kiln-polygon-matic-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Polygon protocol
  name: Kiln Polygon (POL) API
  slug: kiln-polygon-pol-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Sei protocol
  name: Kiln Sei (SEI) API
  slug: kiln-sei-sei-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Solana protocol
  name: Kiln Solana (SOL) API
  slug: kiln-solana-sol-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Sui protocol
  name: Kiln Sui (SUI) API
  slug: kiln-sui-sui-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Tezos protocol
  name: Kiln Tezos (XTZ) API
  slug: kiln-tezos-xtz-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for The Open Network protocol, using the Gram (GRAM) token naming. The native token of The Open Network has been renamed from Toncoin to Gram (ticker `TON` → `GRAM`). This is a disp
  name: Kiln The Open Network (GRAM) API
  slug: kiln-the-open-network-gram-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: '**Deprecated — please migrate to the Gram (GRAM) endpoints.** The native token of The Open Network has been renamed from Toncoin to Gram (ticker `TON` → `GRAM`). This is a display name and ticker chan'
  name: Kiln The Open Network (TON) API
  slug: kiln-the-open-network-ton-api
- baseURL: https://api.kiln.fi/v1
  baseurl_source: declared
  description: Staking facilities for the Tron protocol
  name: Kiln Tron (TRX) API
  slug: kiln-tron-trx-api
artifact_total: 45
common:
- group: auth
  href: https://artifacts.apis.io/kiln/well-known/kiln-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kiln-security.txt
- group: agent
  href: https://artifacts.apis.io/kiln/agentic-access/kiln-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kiln-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kiln/rate-limits/kiln-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kiln-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kiln/rules/kiln-rules.yml
  title: ''
  type: Spectral
  url: rules/kiln-rules.yml
- group: design
  href: https://artifacts.apis.io/kiln/json-ld/kiln-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kiln-context.jsonld
- group: design
  href: https://artifacts.apis.io/kiln/vocabulary/kiln-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kiln-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kiln/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kiln/data-model/kiln-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kiln-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/kiln/errors/kiln-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kiln-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kiln/conformance/kiln-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kiln-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kiln/llms/kiln-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kiln-llms.txt
- group: auth
  href: https://artifacts.apis.io/kiln/well-known/kiln-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kiln-www-security.txt
- group: agent
  href: https://artifacts.apis.io/kiln/well-known/kiln-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kiln-well-known.yml
- group: other
  href: https://artifacts.apis.io/kiln/hosts/kiln-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kiln-hosts.yml
- group: other
  href: https://artifacts.apis.io/kiln/vendors/kiln-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kiln-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.kiln.fi/customers-story/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kiln.fi/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.kiln.fi/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kiln.fi/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kiln.fi/newsroom
- group: start
  title: ''
  type: Login
  url: https://dashboard.kiln.fi/login
- group: company
  title: ''
  type: Blog
  url: https://www.kiln.fi/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kiln.fi/v1/kiln-products/connect/sdk/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.kiln.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kiln.fi/v1/~gitbook/opensearch.xml
- group: auth
  href: https://artifacts.apis.io/kiln/authentication/kiln-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kiln-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kiln/security/kiln-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kiln-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kiln/security/kiln-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiln-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kiln.fi/
created: '2026-12-05'
description: Kiln provides an institutional infrastructure layer for on‑chain assets, offering staking services, DeFi yield integration, and real‑time portfolio monitoring. It supplies dashboards, a unified API, and reporting tools for custodians, asset managers, exchanges, fintechs, and wallet providers to manage and monetize staking and yield programs. The platform supports validators on more than 30 proof‑of‑stake networks and enables white‑label ETH staking and liquid staking token creation.
image: https://cdn.prod.website-files.com/625db3caa8abd6c22d5f0ce3/66968a1f0214feb41ca1855b_Thumbnail%20-%20Kiln%20Home.png
json_schemas:
- name: ATOMTxStatus
  property_count: 2
  slug: kiln-atomtx-status
- name: CROTxStatus
  property_count: 2
  slug: kiln-crotx-status
- name: DYDXTxStatus
  property_count: 2
  slug: kiln-dydxtx-status
- name: FETTxStatus
  property_count: 2
  slug: kiln-fettx-status
- name: OSMOTxStatus
  property_count: 2
  slug: kiln-osmotx-status
- name: TIATxStatus
  property_count: 2
  slug: kiln-tiatx-status
jsonld:
- class_count: 120
  name: Kiln Context
  property_count: 162
  slug: kiln-context
layout: provider
modified: '2026-12-05'
name: Kiln
nav: Providers
network: true
overview: 'Kiln publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Accounts API, Algorand (ALGO) API, Cardano (ADA) API, and 24 more. Tagged areas include Staking, DeFi, Asset Management, Crypto Infrastructure, and Dashboards.


  The Kiln catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kiln''s developer surface includes support, engineering blog, getting-started guide, documentation, authentication, and 25 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 1
  name: Kiln Rate Limits
  slug: kiln-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Kiln API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 12
  slug: kiln-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 77.9
    developer_ergonomics: 50.6
    discoverability: 85.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kiln/kiln-2026-12-08T222806.png
security:
- kind: authentication
  name: Kiln Authentication
  slug: kiln-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kiln Domain Security
  slug: kiln-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kiln Vulnerability Disclosure
  slug: kiln-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: kiln-create-and-retrieve-account
  slug: kiln-create-and-retrieve-account
  url: https://artifacts.apis.io/kiln/skills/kiln-create-and-retrieve-account.md
- name: kiln-eth-stake-transaction
  slug: kiln-eth-stake-transaction
  url: https://artifacts.apis.io/kiln/skills/kiln-eth-stake-transaction.md
- name: kiln-polygon-matic-transaction
  slug: kiln-polygon-matic-transaction
  url: https://artifacts.apis.io/kiln/skills/kiln-polygon-matic-transaction.md
- name: kiln-solana-broadcast-transaction
  slug: kiln-solana-broadcast-transaction
  url: https://artifacts.apis.io/kiln/skills/kiln-solana-broadcast-transaction.md
- name: kiln-stake-trx
  slug: kiln-stake-trx
  url: https://artifacts.apis.io/kiln/skills/kiln-stake-trx.md
slug: kiln
tags:
- Staking
- DeFi
- Asset Management
- Crypto Infrastructure
- Dashboards
website: https://www.kiln.fi/
---
