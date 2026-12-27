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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 3
  name: Project Ø Agentic Access
  operation_count: 44
  slug: project-agentic-access
  summary_line: 44 operations · 27 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (stateless Streamable HTTP, no API key) giving MCP-capable agents tools to read Project 0 markets, strategies, vaults and accounts, build unsigned lending and swap transaction
  name: Project 0 MCP Server
  slug: agents-mcp
- description: Documentation MCP server (Streamable HTTP) advertised in the Project 0 llms.txt, exposing search, page listing and page retrieval over the Project 0 protocol, app, CLI and TypeScript SDK docs.
  name: Project 0 Docs MCP Server
  slug: docs-mcp
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Account API from Project Ø, for account.
  name: Project Ø Account API
  slug: project-account-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Activity API from Project Ø, for activity.
  name: Project Ø Activity API
  slug: project-activity-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Banks API from Project Ø, for banks.
  name: Project Ø Banks API
  slug: project-banks-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Get Started API from Project Ø, for get started.
  name: Project Ø Get Started API
  slug: project-get-started-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Health API from Project Ø, for health.
  name: Project Ø Health API
  slug: project-health-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The History API from Project Ø, for history.
  name: Project Ø History API
  slug: project-history-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Notifications API from Project Ø, for notifications.
  name: Project Ø Notifications API
  slug: project-notifications-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Strategies API from Project Ø, for strategies.
  name: Project Ø Strategies API
  slug: project-strategies-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Summary API from Project Ø, for summary.
  name: Project Ø Summary API
  slug: project-summary-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Tx API from Project Ø, for tx.
  name: Project Ø Tx API
  slug: project-tx-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Vaults API from Project Ø, for vaults.
  name: Project Ø Vaults API
  slug: project-vaults-api
- baseURL: https://ai.0.xyz
  baseurl_source: declared
  description: The Wallet API from Project Ø, for wallet.
  name: Project Ø Wallet API
  slug: project-wallet-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/project/agentic-access/project-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/project-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/project/rate-limits/project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/project-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/project/plans/project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/project-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/project/rules/project-rules.yml
  title: ''
  type: Spectral
  url: rules/project-rules.yml
- group: agent
  href: https://artifacts.apis.io/project/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/project/cli/project-cli.yml
  title: ''
  type: CLI
  url: cli/project-cli.yml
- group: operate
  href: https://artifacts.apis.io/project/changelog/project-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/project-changelog.yml
- group: design
  href: https://artifacts.apis.io/project/conventions/project-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/project-conventions.yml
- group: design
  href: https://artifacts.apis.io/project/conventions/project-conventions.yml
  title: ''
  type: Conventions
  url: conventions/project-conventions.yml
- group: auth
  href: https://artifacts.apis.io/project/security/project-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/project-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/project/lifecycle/project-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/project-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/project/lifecycle/project-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/project-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/project/errors/project-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/project-error-codes.yml
- group: design
  href: https://artifacts.apis.io/project/errors/project-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/project-problem-types.yml
- group: design
  href: https://artifacts.apis.io/project/conformance/project-conformance.yml
  title: ''
  type: Conformance
  url: conformance/project-conformance.yml
- group: agent
  href: https://artifacts.apis.io/project/llms/project-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/project-llms.txt
- group: build
  href: https://artifacts.apis.io/project/mcp/project-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/project-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/project/mcp/project-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/project-mcp.yml
- group: other
  href: https://artifacts.apis.io/project/hosts/project-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/project-hosts.yml
- group: build
  href: https://artifacts.apis.io/project/integrations/project-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/project-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/project/vendors/project-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/project-vendors.yml
- group: build
  href: https://artifacts.apis.io/project/packages/project-packages.yml
  title: ''
  type: SDKs
  url: packages/project-packages.yml
- group: build
  href: https://artifacts.apis.io/project/packages/project-packages.yml
  title: ''
  type: Packages
  url: packages/project-packages.yml
- group: auth
  href: https://artifacts.apis.io/project/authentication/project-authentication.yml
  title: ''
  type: Authentication
  url: authentication/project-authentication.yml
- group: auth
  href: https://artifacts.apis.io/project/security/project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.0.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.0.xyz
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.0.xyz/introduction/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.0.xyz/guides/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://blog.0.xyz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0dotxyz
- group: start
  title: ''
  type: Login
  url: https://app.0.xyz/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.0.xyz/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.0.xyz/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.0.xyz/security
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/0dotxyz/marginfi-v2/blob/main/SECURITY.md
- group: other
  title: ''
  type: Audits
  url: https://github.com/0dotxyz/marginfi-v2/tree/main/audits
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/0dotxyz/marginfi-v2
- group: build
  title: ''
  type: SDK
  url: https://github.com/0dotxyz/p0-ts-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.0.xyz/protocol-overview/fees
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai.0.xyz/
created: '2026-12-23'
description: Project Ø (Project 0, P0) is a DeFi-native prime broker on Solana built on the marginfi (mrgnLend v2) program. It gives users and agents one unified margin account to lend, borrow, loop and swap positions across Project 0 native banks, Kamino and Jupiter Lend. Developers integrate through the open-source TypeScript SDK (@0dotxyz/p0-ts-sdk), the mfi Rust CLI, a published agent skill, and a hosted agent service at ai.0.xyz that exposes the same capabilities as a REST API with an OpenAPI 3.1 contract and as a remote MCP server; every transaction builder returns unsigned transactions for the caller's wallet to sign, and selected builders are also priced per call through an x402 gateway.
image: https://cdn.prod.website-files.com/68833aeb7ad4d7934f9c5fec/68c17e68bd26cdd1d50c986f_opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at ai.0.xyz.
  name: Project 0 MCP servers
  slug: project-0-mcp-servers
modified: '2026-12-23'
name: Project Ø
nav: Providers
network: true
overview: 'Project Ø publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Activity API, Banks API, and 11 more. Tagged areas include Company, DeFi, Solana, Lending, and Borrowing.


  The Project Ø catalog on APIs.io includes 1 Spectral governance ruleset.


  Project Ø''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 34 more developer resources.'
plans:
- name: Project Ø Plans Pricing
  plan_count: 2
  slug: project-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Project Ø Rate Limits
  slug: project-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Project Ø API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: project-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.31
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 56.8
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Project Ø Authentication
  slug: project-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Project Ø Domain Security
  slug: project-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Project Ø Vulnerability Disclosure
  slug: project-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: project-lend-and-borrow
  slug: project-lend-and-borrow
  url: https://artifacts.apis.io/project/skills/project-lend-and-borrow.md
- name: project0
  slug: project-project0-provider-skill
  url: https://artifacts.apis.io/project/skills/project-project0-provider-skill.md
- name: project-run-a-loop-strategy
  slug: project-run-a-loop-strategy
  url: https://artifacts.apis.io/project/skills/project-run-a-loop-strategy.md
slug: project
tags:
- Company
- DeFi
- Solana
- Lending
- Borrowing
- Prime Brokerage
- Cryptocurrency
- MCP
- x402
- Agents
website: https://www.0.xyz
---
