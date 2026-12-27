---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://www.migalabs.io/api
  baseurl_source: declared
  description: 'Read-only REST API over MigaLabs Ethereum observatory data: beacon chain blocks, slots, epochs, validators and their rewards, staking entities, activation, exit and consolidation queues, deposits, wit'
  name: MigaLabs Ethereum API
  slug: migalabs-ethereum-api
- description: Model Context Protocol server exposing the MigaLabs Ethereum API as tools for AI assistants, available as a local stdio helper on npm (@migalabs/mcp) or as a hosted Streamable HTTP endpoint; both auth
  name: MigaLabs MCP Server
  slug: migalabs-mcp-server
- description: 'JSON-RPC 2.0 endpoint for the MigaLabs ePBS block builder on the Hoodi testnet: searchers and rollup teams send and cancel bundles (eth_sendBundle, eth_cancelBundle) and read bundle stats, signed with'
  name: MigaLabs Builder API (Hoodi)
  slug: migalabs-builder-api
artifact_total: 18
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.migalabs.io\
- group: operate
  href: https://artifacts.apis.io/migalabs-io/rate-limits/migalabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/migalabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/migalabs-io/plans/migalabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/migalabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/rules/migalabs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/migalabs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/json-ld/migalabs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/migalabs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/migalabs-io/vocabulary/migalabs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/migalabs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/migalabs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/data-model/migalabs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/migalabs-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/conventions/migalabs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/migalabs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/conventions/migalabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/migalabs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/migalabs-io/authentication/migalabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/migalabs-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/migalabs-io/lifecycle/migalabs-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/migalabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/lifecycle/migalabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/migalabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/errors/migalabs-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/migalabs-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/errors/migalabs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/migalabs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/migalabs-io/conformance/migalabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/migalabs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/migalabs-io/llms/migalabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/migalabs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/migalabs-io/mcp/migalabs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/migalabs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/migalabs-io/mcp/migalabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/migalabs-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/migalabs-io/hosts/migalabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/migalabs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/migalabs-io/vendors/migalabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/migalabs-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/migalabs-io/packages/migalabs-io-packages.yml
  title: ''
  type: SDKs
  url: packages/migalabs-io-packages.yml
- group: build
  href: https://artifacts.apis.io/migalabs-io/packages/migalabs-io-packages.yml
  title: ''
  type: Packages
  url: packages/migalabs-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/migalabs-io/security/migalabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/migalabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://migalabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.migalabs.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.migalabs.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.migalabs.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/migalabs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.migalabs.io/api-access/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.migalabs.io/api-access
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.migalabs.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.migalabs.io/terms-and-conditions
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://track.migalabs.io/api/mcp
  - status: 403
    url: https://migalabs.io/mcp
  - status: 403
    url: https://www.migalabs.io/mcp
  - status: 200
    url: https://migalabs.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: MigaLabs is a Barcelona-based Ethereum research group that runs the MigaLabs Blockchain Ecosystem Observatory, publishing network-health data about the Ethereum consensus and execution layers. Its REST API (X-Api-Key, free tier) exposes blocks, slots, epochs, validators, staking entities, activation/exit/consolidation queues, rewards, blobs, relays, builders, lending markets and node crawls across mainnet, Hoodi and Sepolia; an MCP server (npm @migalabs/mcp or hosted at mcp.migalabs.io) wraps the same data for AI assistants, and an allowlisted JSON-RPC ePBS block builder runs on Hoodi.
image: https://www.migalabs.io/opengraph.jpg
json_schemas:
- name: GetEthV1BeaconConsensusDepositsResponse
  property_count: 17
  slug: migalabs-io-get-eth-v1-beacon-consensus-deposits-response
- name: GetEthV1BeaconConsensusEntitiesResponse
  property_count: 37
  slug: migalabs-io-get-eth-v1-beacon-consensus-entities-response
- name: GetEthV1BeaconConsensusOraclePricesLatestResponse
  property_count: 10
  slug: migalabs-io-get-eth-v1-beacon-consensus-oracle-prices-latest-response
- name: GetEthV1BeaconConsensusOraclePricesResponse
  property_count: 14
  slug: migalabs-io-get-eth-v1-beacon-consensus-oracle-prices-response
- name: GetEthV1BeaconConsensusSlotsSlotDepositsResponse
  property_count: 14
  slug: migalabs-io-get-eth-v1-beacon-consensus-slots-slot-deposits-response
- name: GetEthV1BeaconConsensusSlotsSlotResponse
  property_count: 38
  slug: migalabs-io-get-eth-v1-beacon-consensus-slots-slot-response
jsonld:
- class_count: 112
  name: Migalabs Io Context
  property_count: 183
  slug: migalabs-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.migalabs.io requiring an API key; 125 tools listed.
  name: MigaLabs MCP Server
  slug: migalabs-mcp-server
modified: '2026-12-25'
name: MigaLabs
nav: Providers
network: true
overview: 'MigaLabs is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Ethereum API, and 2 more. Tagged areas include Company, Ethereum, Blockchain, Analytics, and Staking.


  The MigaLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MigaLabs'' developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: MigaLabs Plans Pricing
  plan_count: 1
  slug: migalabs-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 7
  name: MigaLabs Rate Limits
  slug: migalabs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MigaLabs API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 8
  slug: migalabs-io-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 44.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 52.9
    discoverability: 80.0
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MigaLabs Authentication
  slug: migalabs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MigaLabs Domain Security
  slug: migalabs-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: migalabs-io-staking-entity-profile
  slug: migalabs-io-staking-entity-profile
  url: https://artifacts.apis.io/migalabs-io/skills/migalabs-io-staking-entity-profile.md
- name: migalabs-io-validator-queue-status
  slug: migalabs-io-validator-queue-status
  url: https://artifacts.apis.io/migalabs-io/skills/migalabs-io-validator-queue-status.md
slug: migalabs-io
tags:
- Company
- Ethereum
- Blockchain
- Analytics
- Staking
- Validator
- MCP
- Web3
website: https://migalabs.io/
---
