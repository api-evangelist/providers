---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: flexyield-io Agentic Access
  operation_count: 18
  slug: flexyield-io-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://flexyield.io
  baseurl_source: declared
  description: The Agents API from flexyield-io — 1 operation(s) for agents.
  name: flexyield-io Agents API
  phrasing_intents:
  - id: postAgentsAdopt
    intent: Adopt a door key by its claim code
    question: How does a signed-in owner claim a door key with its claim code?
  phrasing_ops: 1
  slug: flexyield-io-agents-api
- baseURL: https://flexyield.io
  baseurl_source: declared
  description: The Data API from flexyield-io — 2 operation(s) for data.
  name: flexyield-io Data API
  phrasing_intents:
  - id: getDataByChainBalancesByAddress
    intent: Get native and token balances
    question: How much native and token balance does an address have on a chain?
  - id: getDataByChainHistoryByAddress
    intent: Get transfer history
    question: Where has an address moved funds on a chain?
  phrasing_ops: 2
  slug: flexyield-io-data-api
- baseURL: https://flexyield.io
  baseurl_source: declared
  description: The Keys API from flexyield-io — 3 operation(s) for keys.
  name: flexyield-io Keys API
  phrasing_intents:
  - id: postKeys
    intent: Get a public capability key
    question: How do I get a public capability key without an account?
  - id: postKeysBindStart
    intent: Start binding a key to a wallet
    question: How do I start claiming a capability key with my wallet?
  - id: postKeysBind
    intent: Bind a key to a wallet
    question: How do I claim a capability key I started binding?
  phrasing_ops: 3
  slug: flexyield-io-keys-api
- baseURL: https://flexyield.io
  baseurl_source: declared
  description: The Rpc API from flexyield-io — 1 operation(s) for rpc.
  name: flexyield-io Rpc API
  phrasing_intents:
  - id: postRpcByChain
    intent: Send a JSON-RPC request to a chain
    question: How do I call a JSON-RPC method on Ethereum or Solana?
  phrasing_ops: 1
  slug: flexyield-io-rpc-api
- baseURL: https://flexyield.io
  baseurl_source: declared
  description: The Statements API from flexyield-io — 2 operation(s) for statements.
  name: flexyield-io Statements API
  phrasing_intents:
  - id: getApiStatements
    intent: List billing periods for my key
    question: Which billing periods have I been charged for?
  - id: getApiStatementsByPeriod
    intent: Get a billing period's usage
    question: How much did my agent key use in a given period?
  phrasing_ops: 2
  slug: flexyield-io-statements-api
- baseURL: https://flexyield.io
  baseurl_source: declared
  description: The Toolbox API from flexyield-io — 7 operation(s) for toolbox.
  name: flexyield-io Toolbox API
  phrasing_intents:
  - id: getToolboxGasByChain
    intent: Get EIP-1559 gas recommendations
    question: What slow, standard and fast gas fees does EIP-1559 recommend on a chain?
  - id: getToolboxTxByChainByHash
    intent: Check a transaction's status
    question: Has my transaction been mined yet?
  - id: getToolboxEnsResolveByName
    intent: Resolve an ENS name to an address
    question: What address does an ENS name point to?
  - id: getToolboxEnsReverseByAddress
    intent: Look up the ENS name for an address
    question: Which ENS name owns this address?
  - id: getToolboxPrices
    intent: Get token prices
    question: What is the price of a token in USD?
  - id: getToolboxAbiByChainByAddress
    intent: Get a contract's verified ABI
    question: What ABI does a verified contract on a chain have?
  - id: postToolboxDecodeByChainByAddress
    intent: Decode calldata against a contract's ABI
    question: Can I decode transaction calldata against a contract's ABI?
  phrasing_ops: 7
  slug: flexyield-io-toolbox-api
- baseURL: https://flexyield.io
  baseurl_source: declared
  conformant_ops: 0
  description: The X402 API from flexyield-io — 2 operation(s) for x402.
  name: flexyield-io X402 API
  phrasing_intents:
  - id: getX402
    intent: Pay per request on Base with USDC
    question: How do I pay for a single request on Base using USDC?
  - id: getX402ReceiptsByTxHash
    intent: Get a per-settlement receipt
    question: Where is the receipt for a Base settlement transaction?
  phrasing_ops: 2
  slug: flexyield-io-x402-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/flexyield-io/capabilities/flexyield-io-capability-edges.yml
  title: flexyield-io Business Capability Map
  type: CapabilityMap
  url: capabilities/flexyield-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flexyield-io/agentic-access/flexyield-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexyield-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flexyield-io/plans/flexyield-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexyield-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flexyield-io/rules/flexyield-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flexyield-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flexyield-io/json-ld/flexyield-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flexyield-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flexyield-io/vocabulary/flexyield-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flexyield-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flexyield-io/data-model/flexyield-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexyield-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flexyield-io/changelog/flexyield-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flexyield-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://flexyield.io/terms
- group: build
  href: https://artifacts.apis.io/flexyield-io/errors/flexyield-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/flexyield-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/flexyield-io/errors/flexyield-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flexyield-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flexyield-io/conformance/flexyield-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexyield-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexyield-io/llms/flexyield-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexyield-io-llms.txt
- group: other
  href: https://artifacts.apis.io/flexyield-io/a2a/flexyield-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flexyield-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/flexyield-io/mcp/flexyield-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flexyield-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flexyield-io/well-known/flexyield-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flexyield-io-security.txt
- group: auth
  href: https://artifacts.apis.io/flexyield-io/well-known/flexyield-io-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flexyield-io-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/flexyield-io/well-known/flexyield-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexyield-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flexyield-io/hosts/flexyield-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexyield-io-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://flexyield.io/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.flexyield.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://flexyield.io/changelog
- group: auth
  href: https://artifacts.apis.io/flexyield-io/authentication/flexyield-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexyield-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flexyield-io/security/flexyield-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flexyield-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flexyield-io/security/flexyield-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexyield-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexyield.io/
- group: docs
  title: ''
  type: Documentation
  url: https://flexyield.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flexyield.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flexyield.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://flexyield.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexyield.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexyield.io/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://flexyield.io/roadmap
- group: operate
  title: ''
  type: Support
  url: https://flexyield.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1909-Works/flexyield-io
- group: commercial
  href: https://artifacts.apis.io/flexyield-io/terms/flexyield-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flexyield-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flexyield-io/privacy/flexyield-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flexyield-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flexyield-io/eligibility/flexyield-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flexyield-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flexyield-io/ai-preferences/flexyield-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flexyield-io-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flexyield.io/.well-known/agent-skills/index.json
created: '2026-10-30'
description: FlexYield provides a unified API gateway that aggregates JSON-RPC traffic across multiple blockchain providers, offering automatic failover, a single billing meter, and support for several major chains including Ethereum, Base, Arbitrum, Optimism, Polygon, and Solana. Users can start for free without a wallet or crypto, access a toolbox of utilities, and view real-time uptime and performance metrics. The platform aims to simplify blockchain integration by consolidating endpoints, reducing complexity, and delivering transparent pricing.
finops:
- has_sources: true
  method: derived
  name: flexyield-io Finops
  primary_unit: subscription
  service_category: ''
  slug: flexyield-io-finops
  template: false
image: https://flexyield.io/og.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: flexyield-io-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: flexyield-io-json-rpc-response
jsonld:
- class_count: 3
  name: Flexyield Io Context
  property_count: 6
  slug: flexyield-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at flexyield.io.
  name: flexyield-io MCP Server
  slug: flexyield-io-mcp-yml
modified: '2026-10-30'
name: flexyield-io
nav: Providers
network: true
overview: 'flexyield-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Data API, Keys API, and 4 more. Tagged areas include Blockchain, API Gateway, Unified Billing, Multi-Chain, and Free Tier.


  The flexyield-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  flexyield-io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 33 more developer resources.'
plans:
- name: flexyield-io Plans Pricing
  plan_count: 6
  slug: flexyield-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: flexyield-io API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 2
  slug: flexyield-io-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.51
  coverage:
    artifact_dirs: 35
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 62.9
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flexyield-io/flexyield-io-2026-11-03T132142.png
security:
- kind: authentication
  name: flexyield-io Authentication
  slug: flexyield-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: flexyield-io Domain Security
  slug: flexyield-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: flexyield-io Vulnerability Disclosure
  slug: flexyield-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flexyield-io
tags:
- Blockchain
- API Gateway
- Unified Billing
- Multi-Chain
- Free Tier
website: https://flexyield.io/
---
