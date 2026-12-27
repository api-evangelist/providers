---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: SoChain Agentic Access
  operation_count: 61
  slug: sochain-agentic-access
  summary_line: 61 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing SoChain blockchain lookups as tools for AI agents, usable without a key under a per-session and per-IP allowance or with an API-KEY header or Sign in with So
  name: SoChain MCP Server
  slug: sochain-mcp
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Account API from SoChain, for account.
  name: SoChain Account API
  slug: sochain-account-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Addresses API from SoChain, for addresses.
  name: SoChain Addresses API
  slug: sochain-addresses-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Blocks API from SoChain, for blocks.
  name: SoChain Blocks API
  slug: sochain-blocks-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Buckets API from SoChain, for buckets.
  name: SoChain Buckets API
  slug: sochain-buckets-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Charts API from SoChain, for charts.
  name: SoChain Charts API
  slug: sochain-charts-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Network & price API from SoChain, for network & price.
  name: SoChain Network & price API
  slug: sochain-network-price-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The SoChain API API from SoChain, for sochain api.
  name: SoChain SoChain API
  slug: sochain-sochain-api-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Transactions API from SoChain, for transactions.
  name: SoChain Transactions API
  slug: sochain-transactions-api
- baseURL: https://sochain.com/api/v3
  baseurl_source: declared
  description: The Webhooks API from SoChain, for webhooks.
  name: SoChain Webhooks API
  slug: sochain-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Sochain Webhooks
  slug: sochain-webhooks
common:
- group: build
  href: https://artifacts.apis.io/sochain/integrations/sochain-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sochain-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/sochain/agentic-access/sochain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sochain-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sochain/rate-limits/sochain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sochain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sochain/plans/sochain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sochain-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sochain/rules/sochain-rules.yml
  title: ''
  type: Spectral
  url: rules/sochain-rules.yml
- group: design
  href: https://artifacts.apis.io/sochain/json-ld/sochain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sochain-context.jsonld
- group: design
  href: https://artifacts.apis.io/sochain/vocabulary/sochain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sochain-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sochain/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sochain/asyncapi/sochain-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sochain-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sochain/data-model/sochain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sochain-data-model.yml
- group: build
  href: https://artifacts.apis.io/sochain/cli/sochain-cli.yml
  title: ''
  type: CLI
  url: cli/sochain-cli.yml
- group: operate
  href: https://artifacts.apis.io/sochain/changelog/sochain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sochain-changelog.yml
- group: design
  href: https://artifacts.apis.io/sochain/conventions/sochain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sochain-conventions.yml
- group: start
  href: https://artifacts.apis.io/sochain/sandbox/sochain-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sochain-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sochain/security/sochain-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sochain-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://sochain.com/docs/changelog
- group: design
  href: https://artifacts.apis.io/sochain/lifecycle/sochain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sochain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sochain/errors/sochain-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sochain-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sochain/conformance/sochain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sochain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sochain/llms/sochain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sochain-llms.txt
- group: build
  href: https://artifacts.apis.io/sochain/mcp/sochain-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sochain-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sochain/mcp/sochain-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sochain-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sochain/well-known/sochain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sochain-security.txt
- group: agent
  href: https://artifacts.apis.io/sochain/well-known/sochain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sochain-well-known.yml
- group: other
  href: https://artifacts.apis.io/sochain/hosts/sochain-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sochain-hosts.yml
- group: other
  href: https://artifacts.apis.io/sochain/vendors/sochain-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sochain-vendors.yml
- group: build
  href: https://artifacts.apis.io/sochain/packages/sochain-packages.yml
  title: ''
  type: SDKs
  url: packages/sochain-packages.yml
- group: build
  href: https://artifacts.apis.io/sochain/packages/sochain-packages.yml
  title: ''
  type: Packages
  url: packages/sochain-packages.yml
- group: auth
  href: https://artifacts.apis.io/sochain/authentication/sochain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sochain-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sochain/security/sochain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sochain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sochain/security/sochain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sochain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sochain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sochain.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sochain.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sochain.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sochain.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sochain.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sochain.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://sochain.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sochain.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlockIo
- group: agent
  title: ''
  type: LLMsTxt
  url: https://sochain.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sochain.com/privacy
- group: other
  title: ''
  type: APICatalog
  url: https://sochain.com/.well-known/api-catalog
- group: operate
  title: ''
  type: ChangeLog
  url: https://sochain.com/docs/changelog
created: '2026-12-21'
description: SoChain is a blockchain explorer and read-only blockchain data API for Bitcoin, Litecoin, Dogecoin and Zcash and their testnets, operated by Block.io, Inc. of San Francisco. Its v3 REST API, remote MCP server, CLI, signed webhooks and WebSocket live streams return balances, transactions, unspent outputs, blocks, the mempool and fee rates, USD prices, charts, address buckets and public-chain security checks such as address poisoning, key exposure and signature audits. SoChain never signs, sends or holds funds and has no broadcast endpoint.
image: https://sochain.com/og/home.png
json_schemas:
- name: AddressSafety
  property_count: 9
  slug: sochain-address-safety
- name: Block
  property_count: 33
  slug: sochain-block
- name: BucketExposure
  property_count: 7
  slug: sochain-bucket-exposure
- name: KeyExposure
  property_count: 27
  slug: sochain-key-exposure
- name: QuantumExposure
  property_count: 8
  slug: sochain-quantum-exposure
- name: Transaction
  property_count: 23
  slug: sochain-transaction
jsonld:
- class_count: 80
  name: Sochain Context
  property_count: 291
  slug: sochain-context
layout: provider
mcp_servers:
- description: Remote MCP server at sochain.com requiring an API key; 34 tools listed.
  name: SoChain MCP Server
  slug: sochain-mcp-server
modified: '2026-12-24'
name: SoChain
nav: Providers
network: true
overview: 'SoChain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Addresses API, Blocks API, and 7 more. Tagged areas include Company, Blockchain, Bitcoin, Cryptocurrency, and Blockchain Explorer.


  The SoChain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SoChain''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: SoChain Plans Pricing
  plan_count: 5
  slug: sochain-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 8
  name: SoChain Rate Limits
  slug: sochain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SoChain API Rules
  rule_count: 64
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 10
  slug: sochain-rules
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 15.1
      score: 38.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.28
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SoChain Authentication
  slug: sochain-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SoChain Domain Security
  slug: sochain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SoChain Vulnerability Disclosure
  slug: sochain-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: sochain-address-lookup
  slug: sochain-address-lookup
  url: https://artifacts.apis.io/sochain/skills/sochain-address-lookup.md
- name: sochain-blockchain-data
  slug: sochain-blockchain-data
  url: https://artifacts.apis.io/sochain/skills/sochain-blockchain-data.md
- name: sochain-payment-watcher
  slug: sochain-payment-watcher
  url: https://artifacts.apis.io/sochain/skills/sochain-payment-watcher.md
- name: sochain-pre-send-safety
  slug: sochain-pre-send-safety
  url: https://artifacts.apis.io/sochain/skills/sochain-pre-send-safety.md
slug: sochain
tags:
- Company
- Blockchain
- Bitcoin
- Cryptocurrency
- Blockchain Explorer
- Litecoin
- Dogecoin
- Zcash
- Webhook
- MCP
website: https://sochain.com/
---
