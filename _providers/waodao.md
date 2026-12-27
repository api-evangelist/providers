---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WAODAO Agentic Access
  operation_count: 5
  slug: waodao-agentic-access
  summary_line: 5 operations
api_count: 3
apis:
- baseURL: https://waodao.ai/api/v1/waodao
  baseurl_source: declared
  conformant_ops: 2
  description: Traverse the daily Human + AI ArtChain.
  name: WAODAO Art Chain API
  slug: waodao-artchain-api
- baseURL: https://waodao.ai/api/v1/waodao
  baseurl_source: declared
  conformant_ops: 1
  description: Discover official WAO token deployments and registered DEX pools.
  name: WAODAO Liquidity Pools API
  slug: waodao-liquidity-pools-api
- baseURL: https://waodao.ai/api/v1/waodao
  baseurl_source: declared
  conformant_ops: 1
  description: Read WAODAO-specific field semantics and discovery links.
  name: WAODAO Schema API
  slug: waodao-schema-api
- baseURL: https://waodao.ai/api/v1/waodao
  baseurl_source: declared
  conformant_ops: 1
  description: Read agent-friendly metadata for a published WAODAO day.
  name: WAODAO Token Metadata API
  slug: waodao-token-metadata-api
artifact_total: 28
collections:
- collection_type: postman
  name: WAODAO Agent API
  slug: postman-waodao-agent-api
- collection_type: open
  name: Waodao Art Chain API
  slug: open-waodao-artchain-api
- collection_type: open
  name: Waodao Liquidity Pools API
  slug: open-waodao-liquidity-pools-api
- collection_type: open
  name: Waodao Schema API
  slug: open-waodao-schema-api
- collection_type: open
  name: Waodao Token Metadata API
  slug: open-waodao-token-metadata-api
common:
- group: design
  href: https://artifacts.apis.io/waodao/rules/waodao-rules.yml
  title: ''
  type: Spectral
  url: rules/waodao-rules.yml
- group: design
  href: https://artifacts.apis.io/waodao/json-ld/waodao-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/waodao-context.jsonld
- group: design
  href: https://artifacts.apis.io/waodao/vocabulary/waodao-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/waodao-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/waodao/hosts/waodao-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waodao-hosts.yml
- group: other
  href: https://artifacts.apis.io/waodao/vendors/waodao-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waodao-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.waodao.ai/
- group: start
  title: WAODAO for AI Agents
  type: DeveloperPortal
  url: https://waodao.ai/ai-agents
- group: docs
  title: WAODAO GitBook documentation
  type: Documentation
  url: https://waodao.gitbook.io/docs/
- group: operate
  title: API support and access policy
  type: Support
  url: https://waodao.ai/ai-agents#api-access
- group: operate
  title: WAODAO Discord
  type: Community
  url: https://discord.gg/hsrkWhvDeS
- group: other
  title: ''
  type: Telegram
  url: https://t.me/waodao_ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/waodao_ai
- group: operate
  title: WAODAO roadmap
  type: Roadmap
  url: https://waodao.gitbook.io/docs/development/roadmap
- group: other
  title: WAODAO project disclaimer (risk, IP, content policy)
  type: Disclaimer
  url: https://waodao.gitbook.io/docs/disclaimer
- group: build
  href: https://artifacts.apis.io/waodao/postman/waodao-agent-api.postman_collection.json
  title: WAODAO Agent API Postman collection
  type: Postman
  url: postman/waodao-agent-api.postman_collection.json
- group: other
  title: Provider-published APIs.json 0.19 index
  type: APIsJSON
  url: https://waodao.ai/apis.json
- group: other
  title: RFC 9727 API catalog
  type: APICatalog
  url: https://waodao.ai/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/waodao/well-known/waodao-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waodao-well-known.yml
- group: agent
  href: https://artifacts.apis.io/waodao/llms/waodao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waodao-llms.txt
- group: design
  href: https://artifacts.apis.io/waodao/conventions/waodao-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waodao-conventions.yml
- group: design
  href: https://artifacts.apis.io/waodao/errors/waodao-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/waodao-problem-types.yml
- group: design
  href: https://artifacts.apis.io/waodao/lifecycle/waodao-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/waodao-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/waodao/conformance/waodao-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waodao-conformance.yml
- group: design
  href: https://artifacts.apis.io/waodao/data-model/waodao-data-model.yml
  title: ''
  type: DataModel
  url: data-model/waodao-data-model.yml
- group: agent
  href: https://artifacts.apis.io/waodao/mcp/waodao-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/waodao-mcp.yml
- group: agent
  href: https://artifacts.apis.io/waodao/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/waodao/overlays/waodao-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/waodao-agent-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/waodao/examples/waodao-token-day-1-example.json
  title: ''
  type: Examples
  url: examples/waodao-token-day-1-example.json
- group: build
  href: https://artifacts.apis.io/waodao/examples/waodao-pools-example.json
  title: ''
  type: Examples
  url: examples/waodao-pools-example.json
- group: build
  href: https://artifacts.apis.io/waodao/examples/waodao-schema-example.json
  title: ''
  type: Examples
  url: examples/waodao-schema-example.json
- group: docs
  href: https://artifacts.apis.io/waodao/json-schema/waodao-token.json
  title: ''
  type: JSONSchema
  url: json-schema/waodao-token.json
- group: docs
  href: https://artifacts.apis.io/waodao/json-schema/waodao-index.json
  title: ''
  type: JSONSchema
  url: json-schema/waodao-index.json
- group: docs
  href: https://artifacts.apis.io/waodao/json-schema/waodao-pools.json
  title: ''
  type: JSONSchema
  url: json-schema/waodao-pools.json
- group: docs
  href: https://artifacts.apis.io/waodao/json-schema/waodao-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/waodao-schema.json
- group: docs
  href: https://artifacts.apis.io/waodao/json-schema/waodao-error.json
  title: ''
  type: JSONSchema
  url: json-schema/waodao-error.json
- group: agent
  href: https://artifacts.apis.io/waodao/agentic-access/waodao-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/waodao-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/waodao/security/waodao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waodao-domain-security.yml
created: '2026-07-24'
description: 'WAODAO is a daily Human + AI "ArtChain": since 14 February 2023 one AI-generated NFT has been minted every day from world news signals, digital trends, human input and AI art, producing an on-chain cultural archive that stood at 1,272 published days when the index was read on 2026-08-09. The WAODAO Agent API is a public, read-only JSON API — five GET operations, no account, no API key, no authentication, CORS enabled — for traversing that ArtChain day by day and for discovering the official WAO token deployments (Ethereum ERC-20 and a Wormhole-bridged Solana SPL token) and the registered DEX liquidity pools across Uniswap, Balancer and Meteora. The project publishes an unusually complete machine-readable discovery surface for its size: OpenAPI 3.1 and a 3.0.2 compatibility contract, an APIs.json index at both /apis.json and the /.well-known alias, an RFC 9727 API catalog advertised on every response via a Link header, a Postman collection, and llms.txt on both the site and
  the GitBook docs.'
examples:
- key_count: 11
  name: WAODAO Pools Example
  slug: waodao-pools-example
- key_count: 5
  name: WAODAO Schema Example
  slug: waodao-schema-example
- key_count: 19
  name: WAODAO Token Day 1 Example
  slug: waodao-token-day-1-example
image: https://waodao.ai/img/logo.png
json_schemas:
- name: ErrorResponse
  property_count: 2
  slug: waodao-error
- name: IndexResponse
  property_count: 13
  slug: waodao-index-response
- name: IndexResponse
  property_count: 13
  slug: waodao-index
- name: PoolsResponse
  property_count: 11
  slug: waodao-pools-response
- name: PoolsResponse
  property_count: 11
  slug: waodao-pools
- name: SchemaResponse
  property_count: 5
  slug: waodao-schema-response
- name: SchemaResponse
  property_count: 5
  slug: waodao
- name: TokenResponse
  property_count: 19
  slug: waodao-token-response
- name: TokenResponse
  property_count: 19
  slug: waodao-token
jsonld:
- class_count: 10
  name: Waodao Context
  property_count: 70
  slug: waodao-context
layout: provider
modified: '2026-08-09'
name: WAODAO
nav: Providers
network: true
overview: 'WAODAO publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Art Chain API, Liquidity Pools API, Schema API, and 1 more. Tagged areas include AI Agents, Art Chain, Human and AI, NFT Metadata, and On-chain Culture.


  The WAODAO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WAODAO''s developer surface includes documentation, support, code examples, and 34 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: WAODAO API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: waodao-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 45.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 76.4
    developer_ergonomics: 59.9
    discoverability: 96.4
    operational_transparency: 4.8
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/waodao/waodao-2026-09-02T170429.png
security:
- kind: authentication
  name: WAODAO Authentication
  slug: waodao-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: WAODAO Domain Security
  slug: waodao-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: traverse-the-waodao-artchain
  slug: waodao-traverse-the-artchain
  url: https://artifacts.apis.io/waodao/skills/waodao-traverse-the-artchain.md
- name: verify-wao-token-deployments-and-liquidity-pools
  slug: waodao-verify-wao-deployments-and-pools
  url: https://artifacts.apis.io/waodao/skills/waodao-verify-wao-deployments-and-pools.md
slug: waodao
tags:
- AI Agents
- Art Chain
- Human and AI
- NFT Metadata
- On-chain Culture
- Liquidity Pools
- Web3
- OpenAPI
- Ethereum
- Solana
- Agent-Native
- Digital Art
website: https://www.waodao.ai/
---
