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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Altscan Agentic Access
  operation_count: 20
  slug: altscan-io-agentic-access
  summary_line: 20 operations
api_count: 2
apis:
- description: 'Keyless, read-only, stateless Streamable HTTP MCP server at altscan.io that looks up transactions and token contracts on both BNB Chain and Ethereum through the Altscan explorers. Anonymous calls are '
  name: Altscan MCP Server
  slug: altscan-mcp-server
- description: Keyless JSON feed at altscan.io giving each explorer's latest indexed block and its recent blocks as number, unix time, transaction count and gas percentage, newest first, behind a short edge cache; a
  name: Altscan Chain Status Feed
  slug: chain-status-feed
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The Addresses API from Altscan, for addresses.
  name: Altscan Addresses API
  slug: altscan-io-addresses-api
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The Blocks API from Altscan, for blocks.
  name: Altscan Blocks API
  slug: altscan-io-blocks-api
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The BNBScan.com REST API API from Altscan, for bnbscan.com rest api.
  name: Altscan BNBScan.com REST API
  slug: altscan-io-bnbscan-com-rest-api-api
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The Contracts API from Altscan, for contracts.
  name: Altscan Contracts API
  slug: altscan-io-contracts-api
- baseURL: https://ethscan.io
  baseurl_source: declared
  description: The EthScan.io REST API API from Altscan, for ethscan.io rest api.
  name: Altscan EthScan.io REST API
  slug: altscan-io-ethscan-io-rest-api-api
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The Stats API from Altscan, for stats.
  name: Altscan Stats API
  slug: altscan-io-stats-api
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The Tokens API from Altscan, for tokens.
  name: Altscan Tokens API
  slug: altscan-io-tokens-api
- baseURL: https://bnbscan.com
  baseurl_source: declared
  description: The Transactions API from Altscan, for transactions.
  name: Altscan Transactions API
  slug: altscan-io-transactions-api
artifact_total: 30
asyncapis:
- description: ''
  name: Altscan Io Webhooks
  slug: altscan-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/altscan-io/well-known/altscan-io-bnbscan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altscan-io-bnbscan-security.txt
- group: agent
  href: https://artifacts.apis.io/altscan-io/agentic-access/altscan-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altscan-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/altscan-io/rate-limits/altscan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/altscan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/altscan-io/plans/altscan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altscan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/rules/altscan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/altscan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/json-ld/altscan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/altscan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/altscan-io/vocabulary/altscan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/altscan-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/altscan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/asyncapi/altscan-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/altscan-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/data-model/altscan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altscan-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/altscan-io/changelog/altscan-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/altscan-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/conventions/altscan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altscan-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/heathermhuang/altscan/security/policy
- group: auth
  href: https://artifacts.apis.io/altscan-io/security/altscan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/altscan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/altscan-io/authentication/altscan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altscan-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altscan-io/scopes/altscan-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altscan-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/lifecycle/altscan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altscan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/errors/altscan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altscan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/altscan-io/conformance/altscan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altscan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/altscan-io/llms/altscan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altscan-io-llms.txt
- group: build
  href: https://artifacts.apis.io/altscan-io/mcp/altscan-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/altscan-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/altscan-io/well-known/altscan-io-ethscan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/altscan-io-ethscan-security.txt
- group: agent
  href: https://artifacts.apis.io/altscan-io/well-known/altscan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altscan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/altscan-io/hosts/altscan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/altscan-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/altscan-io/integrations/altscan-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/altscan-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/altscan-io/vendors/altscan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/altscan-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.altscan.io/
- group: auth
  href: https://artifacts.apis.io/altscan-io/security/altscan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altscan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altscan.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heathermhuang/altscan
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/heathermhuang/altscan/blob/main/docs/SELF_HOSTING.md
- group: docs
  title: ''
  type: APIReference
  url: https://ethscan.io/api-docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ethscan.io/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://altscan.io/changelog
created: '2026-12-24'
description: 'Altscan is an open-source (AGPL-3.0), multi-chain EVM block explorer platform maintained by Measurable Data Token (MDT): one indexer and one Postgres schema power independent explorers, today BNBScan (BNB Chain) and EthScan (Ethereum). Each explorer exposes a free, keyless public REST API for blocks, transactions, addresses, tokens and verified contracts, an Etherscan-compatible endpoint, wallet-signature API keys, webhooks and OAuth 2.1, while altscan.io runs a keyless read-only MCP server, a cross-explorer agent search endpoint and a live chain status feed. Independent and not affiliated with BscScan or Etherscan.'
image: https://altscan.io/og.png
json_schemas:
- name: Block
  property_count: 10
  slug: altscan-io-block
- name: Contract
  property_count: 7
  slug: altscan-io-contract
- name: IndexedTransaction
  property_count: 16
  slug: altscan-io-indexed-transaction
- name: Stats
  property_count: 6
  slug: altscan-io-stats
- name: Token
  property_count: 8
  slug: altscan-io-token
- name: TokenTransfer
  property_count: 9
  slug: altscan-io-token-transfer
jsonld:
- class_count: 12
  name: Altscan Io Context
  property_count: 54
  slug: altscan-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at altscan.io; 2 tools listed.
  name: Altscan MCP Server
  slug: altscan-mcp-server
modified: '2026-12-24'
name: Altscan
nav: Providers
network: true
overview: 'Altscan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Addresses API, Blocks API, BNBScan.com REST API, and 7 more. Tagged areas include Company, Blockchain, Block Explorer, Ethereum, and BNB Chain.


  The Altscan catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Altscan''s developer surface includes changelog, authentication, documentation, API reference, and 30 more developer resources.'
plans:
- name: Altscan Plans Pricing
  plan_count: 1
  slug: altscan-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Altscan Rate Limits
  slug: altscan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Altscan API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 2
  slug: altscan-io-rules
scopes:
- name: Altscan Scopes
  scope_count: 2
  slug: altscan-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 64.7
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Altscan Authentication
  slug: altscan-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Altscan Domain Security
  slug: altscan-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Altscan Vulnerability Disclosure
  slug: altscan-io-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 3
skills:
- name: altscan-io-check-token
  slug: altscan-io-check-token
  url: https://artifacts.apis.io/altscan-io/skills/altscan-io-check-token.md
- name: altscan-io-inspect-address
  slug: altscan-io-inspect-address
  url: https://artifacts.apis.io/altscan-io/skills/altscan-io-inspect-address.md
- name: altscan-io-look-up-transaction
  slug: altscan-io-look-up-transaction
  url: https://artifacts.apis.io/altscan-io/skills/altscan-io-look-up-transaction.md
slug: altscan-io
tags:
- Company
- Blockchain
- Block Explorer
- Ethereum
- BNB Chain
- Open Source
- Web3
- MCP
website: https://altscan.io/
---
