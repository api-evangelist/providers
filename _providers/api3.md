---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: API3 Agentic Access
  operation_count: 4
  slug: api3-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Managed decentralized API (dAPI) data feeds sourced directly from first-party oracle nodes operated by the data providers themselves. Each feed aggregates signed data from multiple Airnode operators a
  name: API3 dAPI Data Feeds
  slug: dapi-data-feeds
- description: Oracle Extractable Value (OEV) Rewards is API3's revenue-sharing mechanism for dApps that integrate OEV-enabled Api3ReaderProxyV1 proxy contracts. When liquidation or arbitrage opportunities arise aro
  name: API3 OEV Rewards
  slug: oev-rewards
- description: 'The Airnode HTTP gateway exposes a REST endpoint that allows authorized callers to query an Airnode operator''s API data off-chain without sending a blockchain transaction. API providers configure the '
  name: API3 Airnode HTTP Gateway
  slug: airnode-http-gateway
- baseURL: https://market.api3.org
  baseurl_source: declared
  description: Airnode address discovery
  name: API3 Airnodes API
  slug: api3-airnodes-api
- baseURL: https://market.api3.org
  baseurl_source: declared
  description: Reading and writing cryptographically signed oracle data
  name: API3 Signed Data API
  slug: api3-signed-data-api
- baseURL: https://market.api3.org
  baseurl_source: declared
  description: Health and deployment information
  name: API3 Status API
  slug: api3-status-api
artifact_total: 23
collections:
- collection_type: open
  name: API3 Signed Airnodes API
  slug: open-api3-airnodes-api
- collection_type: open
  name: API3 Signed Airnodes Signed Data API
  slug: open-api3-signed-data-api
- collection_type: open
  name: API3 Signed Airnodes Status API
  slug: open-api3-status-api
common:
- group: agent
  href: https://artifacts.apis.io/api3/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api3/rules/api3-rules.yml
  title: ''
  type: Spectral
  url: rules/api3-rules.yml
- group: design
  href: https://artifacts.apis.io/api3/vocabulary/api3-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api3-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/api3/data-model/api3-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api3-data-model.yml
- group: design
  href: https://artifacts.apis.io/api3/errors/api3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api3/conformance/api3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api3-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api3/llms/api3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api3-llms.txt
- group: agent
  href: https://artifacts.apis.io/api3/well-known/api3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/api3-well-known.yml
- group: other
  href: https://artifacts.apis.io/api3/hosts/api3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api3-hosts.yml
- group: other
  href: https://artifacts.apis.io/api3/vendors/api3-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api3-vendors.yml
- group: build
  href: https://artifacts.apis.io/api3/packages/api3-packages.yml
  title: ''
  type: SDKs
  url: packages/api3-packages.yml
- group: build
  href: https://artifacts.apis.io/api3/packages/api3-packages.yml
  title: ''
  type: Packages
  url: packages/api3-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api3.org/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api3.org/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api3.org/dapps/quickstart/index.html
- group: agent
  href: https://artifacts.apis.io/api3/agentic-access/api3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api3-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/api3/security/api3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api3-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/api3/authentication/api3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api3-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://api3.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api3.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.api3.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api3dao
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/qnRrcfnm5W
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/API3DAO
- group: other
  title: ''
  type: Telegram
  url: https://t.me/API3DAO
- group: operate
  title: ''
  type: Forums
  url: https://forum.api3.org/
- group: other
  title: ''
  type: Staking
  url: https://stake.api3.org/
- group: other
  title: ''
  type: Market
  url: https://market.api3.org/
- group: docs
  href: https://artifacts.apis.io/api3/openapi/_original/api3-signed-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/api3-signed-api-openapi.yml
- group: design
  href: https://artifacts.apis.io/api3/json-ld/api3-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/api3-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/api3/plans/api3-plans.yml
  title: ''
  type: Plans
  url: plans/api3-plans.yml
- group: operate
  href: https://artifacts.apis.io/api3/rate-limits/api3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api3-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api3/finops/api3-finops.yml
  title: ''
  type: FinOps
  url: finops/api3-finops.yml
coverage:
  checked: '2026-12-06'
  detail: OpenAPI endpoints on discovered hosts return HTML pages, not machine‑readable specs.
  evidence:
  - status: 200
    url: https://market.api3.org/openapi.json
  - status: 200
    url: https://market.api3.org/openapi.yaml
  - status: 0
    url: https://airnode.api3.org/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: API3 is a first-party blockchain oracle network that connects real-world APIs directly to smart contracts without intermediary nodes. Its core technology is Airnode, a serverless oracle node that API providers operate themselves, cryptographically signing data before serving it on-chain. The API3 Market enables dApp developers to subscribe to managed decentralized APIs (dAPIs) — aggregated, multi-source data feeds covering 150+ price pairs across 40+ EVM chains — without speaking to a sales rep or signing a contract. API3's OEV (Oracle Extractable Value) mechanism captures MEV that traditionally leaks to bots around oracle updates and redistributes 80% of that revenue to the dApps reading the feeds, creating a net-positive oracle revenue model. The DAO governs the network via staked API3 tokens.
finops:
- has_sources: true
  method: generated
  name: API3 Finops
  primary_unit: ''
  service_category: Blockchain & Data Infrastructure
  slug: api3-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api3.png
json_schemas:
- name: AirnodeListResponse
  property_count: 2
  slug: api3-airnode-list-response
- name: BatchInsertRequest
  property_count: 0
  slug: api3-batch-insert-request
- name: BatchInsertResponse
  property_count: 2
  slug: api3-batch-insert-response
- name: SignedDataResponse
  property_count: 2
  slug: api3-signed-data-response
- name: StatusResponse
  property_count: 6
  slug: api3-status-response
jsonld:
- class_count: 6
  name: Api3 Context
  property_count: 8
  slug: api3-context
layout: provider
modified: '2026-06-13'
name: API3
nav: Providers
network: true
overview: 'API3 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Airnodes API, Signed Data API, Status API, and 3 more. Tagged areas include Blockchain, Oracle, Decentralized, Data Feed, and Price Feeds.


  The API3 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  API3''s developer surface includes getting-started guide, authentication, documentation, engineering blog, and 29 more developer resources.'
plans:
- name: API3 Plans
  plan_count: 3
  slug: api3-plans
random_paper: 5
rate_limits:
- limit_count: 3
  name: API3 Rate Limits
  slug: api3-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: API3 API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: api3-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.28
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 11.9
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api3/api3-2026-06-20T172222.png
security:
- kind: authentication
  name: API3 Authentication
  slug: api3-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: API3 Domain Security
  slug: api3-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: api3-signed-data-sync
  slug: api3-signed-data-sync
  url: https://artifacts.apis.io/api3/skills/api3-signed-data-sync.md
slug: api3
tags:
- Blockchain
- Oracle
- Decentralized
- Data Feed
- Price Feeds
- Web3
- DeFi
- Smart Contracts
- OEV
- dAPI
website: https://api3.org/
---
