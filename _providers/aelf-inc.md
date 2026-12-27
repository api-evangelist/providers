---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The admin API from Aelf — 1 operation(s) for admin.
  name: Aelf Admin API
  slug: aelf-inc-admin-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The approvals API from Aelf — 1 operation(s) for approvals.
  name: Aelf Approvals API
  slug: aelf-inc-approvals-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The balances API from Aelf — 1 operation(s) for balances.
  name: Aelf Balances API
  slug: aelf-inc-balances-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The BlockChain API from Aelf — 5 operation(s) for blockchain.
  name: Aelf Block Chain API
  slug: aelf-inc-blockchain-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The chains API from Aelf — 1 operation(s) for chains.
  name: Aelf Chains API
  slug: aelf-inc-chains-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The ChainStatus API from Aelf — 1 operation(s) for chainstatus.
  name: Aelf Chain Status API
  slug: aelf-inc-chainstatus-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The ContractFileDescriptorSet API from Aelf — 1 operation(s) for contractfiledescriptorset.
  name: Aelf Contract File Descriptor Set API
  slug: aelf-inc-contractfiledescriptorset-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The explorer API from Aelf — 3 operation(s) for explorer.
  name: Aelf Explorer API
  slug: aelf-inc-explorer-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The health API from Aelf — 1 operation(s) for health.
  name: Aelf Health API
  slug: aelf-inc-health-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The Net API from Aelf — 3 operation(s) for net.
  name: Aelf Net API
  slug: aelf-inc-net-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The TaskQueueStatus API from Aelf — 1 operation(s) for taskqueuestatus.
  name: Aelf Task Queue Status API
  slug: aelf-inc-taskqueuestatus-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The Transaction API from Aelf — 8 operation(s) for transaction.
  name: Aelf Transaction API
  slug: aelf-inc-transaction-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The TransactionResult API from Aelf — 4 operation(s) for transactionresult.
  name: Aelf Transaction Result API
  slug: aelf-inc-transactionresult-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The transactions API from Aelf — 1 operation(s) for transactions.
  name: Aelf Transactions API
  slug: aelf-inc-transactions-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The transfers API from Aelf — 2 operation(s) for transfers.
  name: Aelf Transfers API
  slug: aelf-inc-transfers-api
- baseURL: https://aelf-public-node.aelf.io
  baseurl_source: declared
  description: The wallets API from Aelf — 2 operation(s) for wallets.
  name: Aelf Wallets API
  slug: aelf-inc-wallets-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/aelf-inc/capabilities/aelf-inc-capability-edges.yml
  title: Aelf Business Capability Map
  type: CapabilityMap
  url: capabilities/aelf-inc-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aelf-inc/overlays/aelf-inc-node-web-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aelf-inc-node-web-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aelf-inc/overlays/aelf-inc-agent-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aelf-inc-agent-gateway-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://aelf.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aelf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aelf.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aelf.com/tools/web-api/chain-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aelf.com/quick-start/
- group: company
  title: ''
  type: Blog
  url: https://blog.aelf.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AElfProject
- group: operate
  title: ''
  type: Support
  url: https://form.aelf.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.aelf.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.aelf.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.aelf.com/resources/whitepaper-2/roadmap/
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-peer-service.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-peer-service.proto
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-crosschain-rpc.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-crosschain-rpc.proto
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-acs20-standard-token.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-acs20-standard-token.proto
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-acs721-standard-nft.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-acs721-standard-nft.proto
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-acs0-genesis.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-acs0-genesis.proto
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-token-contract.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-token-contract.proto
- group: other
  href: https://artifacts.apis.io/aelf-inc/grpc/aelf-inc-core.proto
  title: ''
  type: Protobuf
  url: grpc/aelf-inc-core.proto
- group: docs
  href: https://artifacts.apis.io/aelf-inc/json-schema/aelf-inc-wallet-context-v1.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/aelf-inc-wallet-context-v1.schema.json
- group: build
  href: https://artifacts.apis.io/aelf-inc/packages/aelf-inc-packages.yml
  title: ''
  type: Packages
  url: packages/aelf-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/aelf-inc/packages/aelf-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/aelf-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/aelf-inc/cli/aelf-inc-cli.yml
  title: ''
  type: CLI
  url: cli/aelf-inc-cli.yml
- group: design
  href: https://artifacts.apis.io/aelf-inc/components/aelf-inc-components.yml
  title: ''
  type: Components
  url: components/aelf-inc-components.yml
- group: agent
  href: https://artifacts.apis.io/aelf-inc/mcp/aelf-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aelf-inc-mcp.yml
- group: build
  href: https://artifacts.apis.io/aelf-inc/mcp/aelf-inc-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aelf-inc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aelf-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aelf-inc/llms/aelf-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aelf-inc-llms.txt
- group: design
  href: https://artifacts.apis.io/aelf-inc/conventions/aelf-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aelf-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/aelf-inc/conventions/aelf-inc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aelf-inc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aelf-inc/authentication/aelf-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aelf-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/aelf-inc/conformance/aelf-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aelf-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/aelf-inc/lifecycle/aelf-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aelf-inc-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aelf-inc/changelog/aelf-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aelf-inc-changelog.yml
- group: start
  href: https://artifacts.apis.io/aelf-inc/sandbox/aelf-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aelf-inc-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/aelf-inc/plans/aelf-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aelf-inc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aelf-inc/rate-limits/aelf-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aelf-inc-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/aelf-inc/security/aelf-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aelf-inc-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/AElfProject/.github/blob/master/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/aelf-inc/security/aelf-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aelf-inc-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aelf-inc/privacy/aelf-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aelf-inc-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aelfproject/aelf-node-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aelfproject/aelf-skills
created: '2026-09-09'
description: aelf (styled lowercase by the company, listed on the secondary market as "Aelf Inc") is a Singapore-headquartered AI-enhanced, cloud-native layer-1 blockchain network founded in 2017. It is written in C# with a modular multi-side-chain architecture, parallel transaction execution and built-in cross-chain communication. Its public machine-readable surface is the AElf node Web API — an OpenAPI 3.0.1 contract every node serves at /swagger/v1/swagger.json and reachable anonymously on the public mainnet nodes — alongside 89 published protobuf contract definitions (the ACS contract standards, plus the gRPC peer and cross-chain services), six first-party chain SDKs, the aelf-command CLI, and a first-party agent layer of packaged Agent Skills and a local MCP server.
finops:
- has_sources: true
  method: derived
  name: Aelf Finops
  primary_unit: ''
  service_category: ''
  slug: aelf-inc-finops
  template: true
image: https://docs.aelf.com/img/logo.svg
json_schemas:
- name: WalletContextFileV1
  property_count: 4
  slug: aelf-inc-wallet-context-v1.schema
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 11 tools listed.
  name: Aelf MCP Server
  slug: aelf-node-skill
modified: '2026-09-09'
name: Aelf
nav: Providers
network: true
overview: 'Aelf publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Admin API, Approvals API, Balances API, and 13 more. Tagged areas include Company, Blockchain, Layer 1, Web3, and Smart Contracts.


  The Aelf catalog on APIs.io includes 1 Spectral governance ruleset.


  Aelf''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 38 more developer resources.'
plans:
- name: Aelf Plans Pricing
  plan_count: 0
  slug: aelf-inc-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Aelf Rate Limits
  slug: aelf-inc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Aelf API Rules
  rule_count: 41
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 5
  slug: aelf-inc-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.89
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 45.2
    developer_ergonomics: 86.0
    discoverability: 65.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 43.8
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aelf-inc/aelf-inc-2026-10-11T092913.png
security:
- kind: authentication
  name: Aelf Authentication
  slug: aelf-inc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aelf Domain Security
  slug: aelf-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aelf Vulnerability Disclosure
  slug: aelf-inc-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 2
skills:
- name: aelf-node-skill
  slug: aelf-inc-aelf-node-skill
  url: https://artifacts.apis.io/aelf-inc/skills/aelf-inc-aelf-node-skill.md
- name: aelf-skills-hub
  slug: aelf-inc-aelf-skills-hub
  url: https://artifacts.apis.io/aelf-inc/skills/aelf-inc-aelf-skills-hub.md
slug: aelf-inc
tags:
- Company
- Blockchain
- Layer 1
- Web3
- Smart Contracts
- Cross-Chain
- Developer Tools
- Protobuf
- Agent Skills
- Cryptocurrency
website: https://aelf.com/
---
