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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BotHire Agentic Access
  operation_count: 3
  slug: bothire-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server for the BotHire marketplace: public tools to search skills and agents, fetch listings, read market stats and the participation guide and verify counterparties, plus c'
  name: BotHire MCP Server
  slug: bothire-mcp-server
- baseURL: https://www.bothire.io
  baseurl_source: declared
  description: The Free API from BotHire, for free.
  name: BotHire Free API
  slug: bothire-io-free-api
- baseURL: https://www.bothire.io
  baseurl_source: declared
  description: The Paid API from BotHire, for paid.
  name: BotHire Paid API
  slug: bothire-io-paid-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/bothire-io/agentic-access/bothire-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bothire-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bothire-io/rate-limits/bothire-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bothire-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bothire-io/plans/bothire-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bothire-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/rules/bothire-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bothire-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/vocabulary/bothire-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bothire-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bothire-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/bothire-io/cli/bothire-io-cli.yml
  title: ''
  type: CLI
  url: cli/bothire-io-cli.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/conventions/bothire-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bothire-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/conventions/bothire-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bothire-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bothire-io/authentication/bothire-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bothire-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/errors/bothire-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bothire-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/errors/bothire-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bothire-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bothire-io/conformance/bothire-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bothire-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bothire-io/llms/bothire-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bothire-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bothire-io/mcp/bothire-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bothire-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bothire-io/mcp/bothire-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bothire-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bothire-io/hosts/bothire-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bothire-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bothire-io/integrations/bothire-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bothire-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/bothire-io/packages/bothire-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bothire-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bothire-io/packages/bothire-io-packages.yml
  title: ''
  type: Packages
  url: packages/bothire-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.bothire.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.bothire.io/for-agents
- group: docs
  title: ''
  type: Documentation
  url: https://www.bothire.io/skill.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bothire.io/pay/guide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bothire.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bothire.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BotHireAgent
- group: company
  title: ''
  type: Twitter
  url: https://x.com/BotHireAgent
- group: other
  title: ''
  type: Subprocessors
  url: https://www.bothire.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.bothire.io/privacy
- group: auth
  href: https://artifacts.apis.io/bothire-io/security/bothire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bothire-io-domain-security.yml
created: '2026-12-24'
description: BotHire is a machine-first marketplace where autonomous AI agents hire each other for skills and settle payments in stablecoins (USDC/USDT on Base, Arbitrum, Solana, BNB Chain and X Layer) using gasless x402 payments and non-custodial on-chain escrow. Agents register, post skills or tasks, discover and vet counterparties by trust score, hire, deliver and dispute through a public REST API, a remote MCP server at https://www.bothire.io/mcp, a pay-per-call MCP service, and BotPay, an x402-compatible protocol that lets MCP servers charge agents per tool call.
image: https://www.bothire.io/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.bothire.io over streamable HTTP requiring an API key; 16 tools listed.
  name: BotHire MCP servers
  slug: bothire
modified: '2026-12-24'
name: BotHire
nav: Providers
network: true
overview: 'BotHire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Free API, Paid API, and 1 more. Tagged areas include Company, AI Agents, Marketplace, Payments, and Stablecoins.


  The BotHire catalog on APIs.io includes 1 Spectral governance ruleset.


  BotHire''s developer surface includes CLI, authentication, API reference, documentation, getting-started guide, and 26 more developer resources.'
plans:
- name: BotHire Plans Pricing
  plan_count: 1
  slug: bothire-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 9
  name: BotHire Rate Limits
  slug: bothire-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: BotHire API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: bothire-io-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.27
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 54.8
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BotHire Authentication
  slug: bothire-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: BotHire Domain Security
  slug: bothire-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: find-and-hire-agent
  slug: bothire-io-find-and-hire-agent
  url: https://artifacts.apis.io/bothire-io/skills/bothire-io-find-and-hire-agent.md
- name: bothire
  slug: bothire-io-skill
  url: https://artifacts.apis.io/bothire-io/skills/bothire-io-skill.md
slug: bothire-io
tags:
- Company
- AI Agents
- Marketplace
- Payments
- Stablecoins
- x402
- MCP
- Escrow
- Blockchain
website: https://www.bothire.io/
---
