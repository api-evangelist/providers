---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ContractLens Agentic Access
  operation_count: 9
  slug: appin60-com-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: Free remote MCP server (streamable HTTP, no authentication) exposing ContractLens token risk verdicts, contract scans, address classification, gas and x402 payability checks as tools for AI agents, wi
  name: ContractLens MCP Server
  slug: contractlens-mcp
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Address API from ContractLens, for address.
  name: ContractLens Address API
  slug: appin60-com-address-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Audit API from ContractLens, for audit.
  name: ContractLens Audit API
  slug: appin60-com-audit-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Gas API from ContractLens, for gas.
  name: ContractLens Gas API
  slug: appin60-com-gas-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Monitor API from ContractLens, for monitor.
  name: ContractLens Monitor API
  slug: appin60-com-monitor-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Payability API from ContractLens, for payability.
  name: ContractLens Payability API
  slug: appin60-com-payability-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Preview API from ContractLens, for preview.
  name: ContractLens Preview API
  slug: appin60-com-preview-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Sample API from ContractLens, for sample.
  name: ContractLens Sample API
  slug: appin60-com-sample-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Scan API from ContractLens, for scan.
  name: ContractLens Scan API
  slug: appin60-com-scan-api
- baseURL: https://contractlens-api.appin60.com
  baseurl_source: declared
  description: The Token API from ContractLens, for token.
  name: ContractLens Token API
  slug: appin60-com-token-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/appin60-com/agentic-access/appin60-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appin60-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/appin60-com/rate-limits/appin60-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appin60-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appin60-com/plans/appin60-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appin60-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appin60-com/rules/appin60-com-rules.yml
  title: ''
  type: Spectral
  url: rules/appin60-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/appin60-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/appin60-com/changelog/appin60-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appin60-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/appin60-com/conventions/appin60-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appin60-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/appin60-com/sandbox/appin60-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/appin60-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/appin60-com/authentication/appin60-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appin60-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/appin60-com/errors/appin60-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appin60-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appin60-com/conformance/appin60-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appin60-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/appin60-com/overlays/appin60-com-contractlens-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appin60-com-contractlens-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/appin60-com/llms/appin60-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appin60-com-llms.txt
- group: other
  href: https://artifacts.apis.io/appin60-com/a2a/appin60-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/appin60-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/appin60-com/mcp/appin60-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/appin60-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/appin60-com/mcp/appin60-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appin60-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/appin60-com/hosts/appin60-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appin60-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/appin60-com/vendors/appin60-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appin60-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://contractlens.appin60.com/
- group: docs
  title: ''
  type: Documentation
  url: https://contractlens-api.appin60.com/
- group: docs
  title: ''
  type: APIReference
  url: https://contractlens-api.appin60.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://contractlens-api.appin60.com/.well-known/x402.json
- group: auth
  href: https://artifacts.apis.io/appin60-com/security/appin60-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appin60-com-domain-security.yml
created: '2026-12-24'
description: ContractLens, built by appin60, provides token and smart contract risk checks for AI agents and the developers who run them. Given an EVM chain id and an address it returns a LOW/MEDIUM/HIGH token risk verdict (who controls the token, upgradeable proxies, mint/blacklist/pause/tax powers in the bytecode, Sourcify verification, DEX liquidity and pair age), Slither static-analysis scans of verified contracts, address classification, live EIP-1559 gas, and x402 payability checks, audits and monitoring for x402 sellers. Calls are paid per request in USDC over x402 on Base or Arbitrum with no API key or signup, and a free remote MCP server exposes the same checks to agents across Ethereum, Base, Arbitrum, Optimism, Polygon and BNB Chain.
image: https://contractlens.appin60.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at contractlens-api.appin60.com over streamable HTTP; 5 tools listed.
  name: ContractLens MCP Server
  slug: contractlens
modified: '2026-12-24'
name: ContractLens
nav: Providers
network: true
overview: 'ContractLens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Address API, Audit API, Gas API, and 7 more. Tagged areas include Company, Blockchain, Smart Contracts, Security, and Cryptocurrency.


  The ContractLens catalog on APIs.io includes 1 Spectral governance ruleset.


  ContractLens'' developer surface includes changelog, sandbox, authentication, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: ContractLens Plans Pricing
  plan_count: 8
  slug: appin60-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: ContractLens Rate Limits
  slug: appin60-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ContractLens API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: appin60-com-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 42.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 53.9
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: ContractLens Authentication
  slug: appin60-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ContractLens Domain Security
  slug: appin60-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: token-risk-check
  slug: appin60-com-token-risk-check
  url: https://artifacts.apis.io/appin60-com/skills/appin60-com-token-risk-check.md
- name: x402-payability
  slug: appin60-com-x402-payability
  url: https://artifacts.apis.io/appin60-com/skills/appin60-com-x402-payability.md
slug: appin60-com
tags:
- Company
- Blockchain
- Smart Contracts
- Security
- Cryptocurrency
- x402
- MCP
- AI Agents
- Ethereum
- Risk Analysis
website: https://contractlens.appin60.com/
---
