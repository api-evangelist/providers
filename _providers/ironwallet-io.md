---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Local stdio Model Context Protocol server (@ironwallet/mcp-server) giving AI agents access to a non-custodial wallet on the host: wallet listing and creation, per-wallet spending policy, balances, dep'
  name: IronWallet MCP Server
  slug: ironwallet-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/ironwallet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ironwallet-io/changelog/ironwallet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ironwallet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ironwallet-io/conventions/ironwallet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ironwallet-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ironwallet-io/security/ironwallet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ironwallet-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ironwallet-io/lifecycle/ironwallet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ironwallet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ironwallet-io/conformance/ironwallet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironwallet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ironwallet-io/llms/ironwallet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironwallet-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ironwallet-io/llms/ironwallet-io-agent-kit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironwallet-io-agent-kit-llms.txt
- group: agent
  href: https://artifacts.apis.io/ironwallet-io/mcp/ironwallet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ironwallet-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ironwallet-io/hosts/ironwallet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ironwallet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ironwallet-io/integrations/ironwallet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ironwallet-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ironwallet-io/packages/ironwallet-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ironwallet-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ironwallet-io/packages/ironwallet-io-packages.yml
  title: ''
  type: Packages
  url: packages/ironwallet-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ironwallet-io/security/ironwallet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironwallet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ironwallet.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ironwallet/
- group: start
  title: ''
  type: Login
  url: https://app.ironwallet.io/
- group: company
  title: ''
  type: Blog
  url: https://ironwallet.io/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ironwallet.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ironwallet.io/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://ironwallet.io/ai/introduction/
- group: operate
  title: ''
  type: Support
  url: https://ironwallet.io/faq/
- group: start
  title: ''
  type: GettingStarted
  url: https://ironwallet.io/howworks/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ironwallet.io/privacy-policy/
created: '2026-12-25'
description: IronWallet is a non-custodial, multi-chain cryptocurrency wallet for iOS and Android, developed and operated by INWAY Aktiengesellschaft (INWAY AG, Schaan, Liechtenstein). Users create or import wallets, hold private keys locally, send, receive, buy, sell and swap digital assets across networks including Bitcoin, Ethereum, Solana, TRON, TON and XRP Ledger, connect to dApps through WalletConnect, and can back up a recovery phrase on an optional NFC card. For AI agents IronWallet publishes an open-source local MCP server (@ironwallet/mcp-server) that lets Cursor, Claude Code, Codex and Grok check balances, sign locally, transfer tokens and swap from a wallet on the user's own machine.
image: https://cdn.ironwallet.io/ironwallet-admin-prod/global_seo_apple_touch_180_57c8a18795_37b3e7176c.png
layout: provider
mcp_servers:
- description: 'Local Model Context Protocol server that gives AI agents (Cursor, Claude Code, Codex, Grok and other MCP clients) access to a non-custodial IronWallet-compatible wallet on the host machine: balances, '
  name: IronWallet MCP Server
  slug: ironwallet-mcp-server
modified: '2026-12-25'
name: IronWallet
nav: Providers
network: true
overview: 'IronWallet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, Non-custodial, and Web3.


  IronWallet''s developer surface includes changelog, engineering blog, documentation, support, getting-started guide, and 19 more developer resources.'
plans:
- name: IronWallet Plans Pricing
  plan_count: 0
  slug: ironwallet-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: IronWallet Rate Limits
  slug: ironwallet-io-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    base: 26.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 71.7
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IronWallet Domain Security
  slug: ironwallet-io-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IronWallet Vulnerability Disclosure
  slug: ironwallet-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: ironwallet-mcp
  slug: ironwallet-io-ironwallet-mcp
  url: https://artifacts.apis.io/ironwallet-io/skills/ironwallet-io-ironwallet-mcp.md
slug: ironwallet-io
tags:
- Company
- Cryptocurrency
- Wallets
- Non-custodial
- Web3
- MCP
- AI Agents
- Blockchain
website: https://ironwallet.io/
---
