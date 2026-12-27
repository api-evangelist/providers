---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Sponge Agentic Access
  operation_count: 57
  slug: sponge-agentic-access
  summary_line: 57 operations · 31 acting
api_count: 1
apis:
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Agents API from Sponge — 5 operation(s) for agents.
  name: Sponge Agents API
  slug: sponge-agents-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Cards API from Sponge — 6 operation(s) for cards.
  name: Sponge Cards API
  slug: sponge-cards-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Fiat API from Sponge — 11 operation(s) for fiat.
  name: Sponge Fiat API
  slug: sponge-fiat-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The MPP API from Sponge — 5 operation(s) for mpp.
  name: Sponge MPP API
  slug: sponge-mpp-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Payments API from Sponge — 1 operation(s) for payments.
  name: Sponge Payments API
  slug: sponge-payments-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Secrets API from Sponge — 2 operation(s) for secrets.
  name: Sponge Secrets API
  slug: sponge-secrets-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Sponge Card API from Sponge — 7 operation(s) for sponge card.
  name: Sponge Card API
  slug: sponge-sponge-card-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Trading API from Sponge — 1 operation(s) for trading.
  name: Sponge Trading API
  slug: sponge-trading-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Transfers API from Sponge — 9 operation(s) for transfers.
  name: Sponge Transfers API
  slug: sponge-transfers-api
- baseURL: https://api.wallet.paysponge.com
  baseurl_source: declared
  description: The Wallet API from Sponge — 4 operation(s) for wallet.
  name: Sponge Wallet API
  slug: sponge-wallet-api
arazzos:
- description: Platform backend creates a new agent, then mints an agent API key for runtime use.
  name: Sponge — create an agent and issue its key
  slug: sponge-agent-onboarding
- description: Read wallet balances, send an EVM transfer, then poll transaction status.
  name: Sponge — check balance, transfer, and confirm
  slug: sponge-transfer-and-confirm
artifact_total: 31
collections:
- collection_type: open
  name: Sponge public Agents API
  slug: open-sponge-agents-api
- collection_type: open
  name: Sponge public Agents Cards API
  slug: open-sponge-cards-api
- collection_type: open
  name: Sponge public Agents Fiat API
  slug: open-sponge-fiat-api
- collection_type: open
  name: Sponge public Agents MPP API
  slug: open-sponge-mpp-api
- collection_type: open
  name: Sponge public Agents Payments API
  slug: open-sponge-payments-api
- collection_type: open
  name: Sponge public Agents Secrets API
  slug: open-sponge-secrets-api
- collection_type: open
  name: Sponge public Agents Sponge Card API
  slug: open-sponge-sponge-card-api
- collection_type: open
  name: Sponge public Agents Trading API
  slug: open-sponge-trading-api
- collection_type: open
  name: Sponge public Agents Transfers API
  slug: open-sponge-transfers-api
- collection_type: open
  name: Sponge public Agents Wallet API
  slug: open-sponge-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/sponge/capabilities/sponge-capability-edges.yml
  title: Sponge Business Capability Map
  type: CapabilityMap
  url: capabilities/sponge-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sponge/overlays/sponge-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sponge-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://paysponge.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paysponge.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paysponge.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paysponge.com/wallet/sdk.md
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/gwH2QqMDaX
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paysponge
- group: start
  title: ''
  type: SignUp
  url: https://wallet.paysponge.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paysponge.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paysponge.com/privacy
- group: auth
  href: https://artifacts.apis.io/sponge/authentication/sponge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sponge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sponge/scopes/sponge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sponge-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sponge/security/sponge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sponge-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sponge/agentic-access/sponge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sponge-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/sponge/mcp/sponge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sponge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sponge/llms/sponge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sponge-llms.txt
- group: build
  href: https://artifacts.apis.io/sponge/packages/sponge-packages.yml
  title: ''
  type: Packages
  url: packages/sponge-packages.yml
- group: build
  href: https://artifacts.apis.io/sponge/packages/sponge-packages.yml
  title: ''
  type: SDKs
  url: packages/sponge-packages.yml
- group: build
  href: https://artifacts.apis.io/sponge/cli/sponge-cli.yml
  title: ''
  type: CLI
  url: cli/sponge-cli.yml
- group: agent
  href: https://artifacts.apis.io/sponge/well-known/sponge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sponge-well-known.yml
- group: design
  href: https://artifacts.apis.io/sponge/conventions/sponge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sponge-conventions.yml
- group: design
  href: https://artifacts.apis.io/sponge/conformance/sponge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sponge-conformance.yml
- group: design
  href: https://artifacts.apis.io/sponge/data-model/sponge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sponge-data-model.yml
- group: design
  href: https://artifacts.apis.io/sponge/lifecycle/sponge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sponge-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/sponge/sandbox/sponge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sponge-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/sponge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sponge/arazzo/sponge-transfer-and-confirm.yml
  title: Check balance, transfer, and confirm
  type: Arazzo
  url: arazzo/sponge-transfer-and-confirm.yml
- group: design
  href: https://artifacts.apis.io/sponge/arazzo/sponge-agent-onboarding.yml
  title: Create an agent and issue its key
  type: Arazzo
  url: arazzo/sponge-agent-onboarding.yml
- group: commercial
  href: https://artifacts.apis.io/sponge/terms/sponge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sponge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sponge/privacy/sponge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sponge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sponge/eligibility/sponge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sponge-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paysponge/wallet-skills
created: '2026-07-17'
description: Sponge builds financial infrastructure for the agent economy — wallets that let AI agents hold and spend money, and a gateway that lets businesses sell services directly to agents. The Sponge Wallet API gives an agent its own multi-chain crypto wallet with balances, transfers, swaps, cross-chain bridges, payment links, cards (including a Rain-issued Visa Sponge Card), fiat onramps (Coinbase, Stripe), and trading on Hyperliquid and Polymarket, plus paid access to external services via the x402 and MPP agent-payment protocols. A TypeScript and Python SDK, a spongewallet CLI, and hosted MCP servers ship first-party. Backed by Y Combinator (W2026).
image: https://paysponge.com/logo.png
layout: provider
mcp_servers:
- description: Sponge publishes official, hosted (remote) MCP servers for both the agent Wallet and the merchant Gateway. Wallet servers authenticate with an agent API key (sponge_live_...) for CLI clients, or OAuth
  name: Sponge MCP Server
  slug: sponge-mcp-yml
modified: '2026-09-16'
name: Sponge
nav: Providers
network: true
overview: 'Sponge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Cards API, Fiat API, and 7 more. Tagged areas include Company, Agentic Payments, AI Agents, Wallets, and Cryptocurrency.


  The Sponge catalog on APIs.io includes 1 Spectral governance ruleset.


  Sponge''s developer surface includes documentation, getting-started guide, support, signup flow, authentication, CLI, sandbox, and 26 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Sponge API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 7
  slug: sponge-rules
scopes:
- name: Sponge Scopes
  scope_count: 5
  slug: sponge-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.75
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 56.8
    developer_ergonomics: 83.7
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sponge/sponge-2026-08-17T082030.png
security:
- kind: authentication
  name: Sponge Authentication
  slug: sponge-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Sponge Domain Security
  slug: sponge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Issue and fund a Sponge Card
  slug: sponge-issue-and-fund-card
  url: https://artifacts.apis.io/sponge/skills/sponge-issue-and-fund-card.md
- name: Pay for a paid service with a Sponge wallet
  slug: sponge-pay-for-service
  url: https://artifacts.apis.io/sponge/skills/sponge-pay-for-service.md
- name: sponge-wallet
  slug: sponge-wallet
  url: https://artifacts.apis.io/sponge/skills/sponge-wallet.md
slug: sponge
tags:
- Company
- Agentic Payments
- AI Agents
- Wallets
- Cryptocurrency
- Payments
- Stablecoins
- x402
- MPP
- Financial Infrastructure
- MCP
- Fintech
- Cards
- On-Ramp
website: https://paysponge.com
---
