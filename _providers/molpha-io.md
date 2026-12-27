---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Molpha Agentic Access
  operation_count: 183
  slug: molpha-io-agentic-access
  summary_line: 183 operations · 7 acting
api_count: 4
apis:
- description: Model Context Protocol server giving AI agents typed tools for reading on-chain data, building and checking sources, and requesting, paying for and publishing threshold-signed data. Hosted and keyless
  name: Molpha MCP Server
  slug: molpha-mcp-server
- description: 'Public, read-only and free archive of every round the Molpha gateway ran: rounds with their registry snapshot and node reports, per-source history and counts, per-node rounds and statistics, and the r'
  name: Molpha Round Archive API
  slug: molpha-round-archive-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Catalog and sources API from Molpha, for catalog and sources.
  name: Molpha Catalog and sources API
  slug: molpha-io-catalog-and-sources-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Chain API from Molpha, for chain.
  name: Molpha Chain API
  slug: molpha-io-chain-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Derived API from Molpha, for derived.
  name: Molpha Derived API
  slug: molpha-io-derived-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The DEX API from Molpha, for dex.
  name: Molpha DEX API
  slug: molpha-io-dex-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: Gateway identity, program and authentication settings
  name: Molpha Gateway API
  slug: molpha-io-gateway-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: Liveness
  name: Molpha Health API
  slug: molpha-io-health-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Lending API from Molpha, for lending.
  name: Molpha Lending API
  slug: molpha-io-lending-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The on-chain node set
  name: Molpha Nodes API
  slug: molpha-io-nodes-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Oracle API from Molpha, for oracle.
  name: Molpha Oracle API
  slug: molpha-io-oracle-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Perps API from Molpha, for perps.
  name: Molpha Perps API
  slug: molpha-io-perps-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Position API from Molpha, for position.
  name: Molpha Position API
  slug: molpha-io-position-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: Integrated data providers
  name: Molpha Providers API
  slug: molpha-io-providers-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Raw state API from Molpha, for raw state.
  name: Molpha Raw state API
  slug: molpha-io-raw-state-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Reference data API from Molpha, for reference data.
  name: Molpha Reference data API
  slug: molpha-io-reference-data-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: Subscription and delegate rounds
  name: Molpha Round API
  slug: molpha-io-round-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: Sign-in sessions (served when `GET /v1/info` reports `sessionAuth` true)
  name: Molpha Session API
  slug: molpha-io-session-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: Unsigned source preview and simulation
  name: Molpha Source API
  slug: molpha-io-source-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Token API from Molpha, for token.
  name: Molpha Token API
  slug: molpha-io-token-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Wallet API from Molpha, for wallet.
  name: Molpha Wallet API
  slug: molpha-io-wallet-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: x402 pay-per-request rounds
  name: Molpha X402 API
  slug: molpha-io-x402-api
- baseURL: https://gateway.molpha.io
  baseurl_source: declared
  description: The Yield API from Molpha, for yield.
  name: Molpha Yield API
  slug: molpha-io-yield-api
artifact_total: 45
common:
- group: build
  href: https://artifacts.apis.io/molpha-io/integrations/molpha-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/molpha-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/molpha-io/agentic-access/molpha-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/molpha-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/molpha-io/rate-limits/molpha-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/molpha-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/molpha-io/plans/molpha-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/molpha-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/rules/molpha-io-rules.yml
  title: ''
  type: Spectral
  url: rules/molpha-io-rules.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/json-ld/molpha-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/molpha-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/molpha-io/vocabulary/molpha-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/molpha-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/molpha-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/data-model/molpha-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/molpha-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/molpha-io/changelog/molpha-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/molpha-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/conventions/molpha-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/molpha-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/molpha-io/sandbox/molpha-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/molpha-io-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.molpha.io/concepts/registry-versions.md
- group: design
  href: https://artifacts.apis.io/molpha-io/lifecycle/molpha-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/molpha-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/errors/molpha-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/molpha-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/errors/molpha-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/molpha-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/molpha-io/conformance/molpha-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/molpha-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/molpha-io/overlays/molpha-io-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/molpha-io-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/molpha-io/llms/molpha-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/molpha-io-llms.txt
- group: other
  href: https://artifacts.apis.io/molpha-io/a2a/molpha-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/molpha-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/molpha-io/mcp/molpha-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/molpha-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/molpha-io/mcp/molpha-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/molpha-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/molpha-io/well-known/molpha-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/molpha-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/molpha-io/hosts/molpha-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/molpha-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/molpha-io/vendors/molpha-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/molpha-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/molpha-io/packages/molpha-io-packages.yml
  title: ''
  type: Packages
  url: packages/molpha-io-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://app.molpha.io/playground
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@molpha/sdk
- group: auth
  href: https://artifacts.apis.io/molpha-io/authentication/molpha-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/molpha-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/molpha-io/security/molpha-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/molpha-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://molpha.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.molpha.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.molpha.io/gateways/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.molpha.io/quickstarts/backend
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Molpha
- group: start
  title: ''
  type: Login
  url: https://app.molpha.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://molpha.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://molpha.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://discord.molpha.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.molpha.io/access-models/overview
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.molpha.io/resources/releases
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/molpha-oracle
- group: other
  title: ''
  type: X
  url: https://x.com/molpha_oracle
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://molpha.io/privacy-policy
created: '2026-12-25'
description: Molpha is an oracle protocol that turns any data source - exchanges, data vendors, enterprise and Web2 APIs, on-chain state and paid x402 sources - into a threshold-signed attestation that a smart contract, an AI agent or an auditor can verify on Solana, EVM chains and Starknet. Developers reach it through the Molpha Gateway HTTP API (oracle rounds, providers, sessions and x402 pay-per-request), the Molpha Data template API for signed reads of DeFi, token, lending, perps and reference-rate data, the @molpha/sdk TypeScript SDK, and the Molpha MCP server, offered both hosted at mcp.molpha.io and as a local stdio package. The protocol is live on public testnets (Solana devnet) with mainnet planned for H1 2027.
image: https://molpha.io/favicon.ico
json_schemas:
- name: DataCatalogResponse
  property_count: 1
  slug: molpha-io-data-catalog-response
- name: DataChainsResponse
  property_count: 2
  slug: molpha-io-data-chains-response
- name: DataDerived
  property_count: 9
  slug: molpha-io-data-derived
- name: DataDryRunResponse
  property_count: 10
  slug: molpha-io-data-dry-run-response
- name: DataRequest
  property_count: 3
  slug: molpha-io-data-request
- name: ExecuteRequest
  property_count: 12
  slug: molpha-io-execute-request
- name: PreviewRequest
  property_count: 1
  slug: molpha-io-preview-request
- name: SessionSignInRequest
  property_count: 1
  slug: molpha-io-session-sign-in-request
- name: SimulateRequest
  property_count: 3
  slug: molpha-io-simulate-request
- name: X402ExecuteRequest
  property_count: 8
  slug: molpha-io-x402-execute-request
- name: X402StatusResponse
  property_count: 6
  slug: molpha-io-x402-status-response
jsonld:
- class_count: 73
  name: Molpha Io Context
  property_count: 185
  slug: molpha-io-context
layout: provider
mcp_servers:
- description: 'Molpha MCP server (@molpha/mcp 0.3.0): typed tools for reading on-chain data, building and checking sources, and requesting, paying for and publishing threshold-signed data. Hosted and keyless at mcp.'
  name: Molpha MCP Server
  slug: molpha-mcp-server
modified: '2026-12-25'
name: Molpha
nav: Providers
network: true
overview: 'Molpha publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Catalog and sources API, Chain API, Derived API, and 20 more. Tagged areas include Company, Oracle, Blockchain, Web3, and Solana.


  The Molpha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Molpha''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Molpha Plans Pricing
  plan_count: 2
  slug: molpha-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Molpha Rate Limits
  slug: molpha-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Molpha API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 16
  slug: molpha-io-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.71
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 59.9
    discoverability: 90.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Molpha Authentication
  slug: molpha-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Molpha Domain Security
  slug: molpha-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: molpha-io-signed-data-read
  slug: molpha-io-signed-data-read
  url: https://artifacts.apis.io/molpha-io/skills/molpha-io-signed-data-read.md
- name: molpha-io-subscription-round
  slug: molpha-io-subscription-round
  url: https://artifacts.apis.io/molpha-io/skills/molpha-io-subscription-round.md
- name: molpha-io-x402-signed-round
  slug: molpha-io-x402-signed-round
  url: https://artifacts.apis.io/molpha-io/skills/molpha-io-x402-signed-round.md
slug: molpha-io
tags:
- Company
- Oracle
- Blockchain
- Web3
- Solana
- Data Attestation
- MCP
- x402
- AI Agents
- DeFi
website: https://molpha.io/
---
