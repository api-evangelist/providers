---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: EVM-compatible JSON-RPC interface for Kite Chain mainnet (chain ID 2366, native token KITE), available over HTTPS and WSS from a global endpoint plus Virginia, Tokyo, and Ireland regional endpoints.
  name: Kite Chain JSON-RPC (Mainnet)
  slug: kite-chain-mainnet
- description: EVM-compatible JSON-RPC interface for Kite Chain testnet (chain ID 2368), paired with a public faucet and the testnet Kitescan block explorer for development and integration testing.
  name: Kite Chain JSON-RPC (Testnet)
  slug: kite-chain-testnet
- description: REST relayer that executes stablecoin transfers on behalf of users who hold no native gas token, authorized off-chain with EIP-3009 signed authorizations. GET /supported_tokens lists the tokens enable
  name: Kite Stablecoin Gasless Transfer API
  slug: kite-gasless-transfer
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@KiteAI
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/@KiteAI
- group: company
  title: ''
  type: Website
  url: https://gokite.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gokite.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gokite.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gokite.ai/kite-chain/9-gasless-integration
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gokite.ai/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gokite-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gokite.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gokite.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://agentpassport.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gokite.ai/
- group: other
  title: ''
  type: Whitepaper
  url: https://gokite.ai/kite-whitepaper
- group: agent
  href: https://artifacts.apis.io/kite/llms/kite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kite-llms.txt
- group: agent
  href: https://artifacts.apis.io/kite/mcp/kite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kite-mcp.yml
- group: build
  href: https://artifacts.apis.io/kite/cli/kite-cli.yml
  title: ''
  type: CLI
  url: cli/kite-cli.yml
- group: build
  href: https://artifacts.apis.io/kite/packages/kite-packages.yml
  title: ''
  type: Packages
  url: packages/kite-packages.yml
- group: build
  href: https://artifacts.apis.io/kite/packages/kite-packages.yml
  title: ''
  type: SDKs
  url: packages/kite-packages.yml
- group: agent
  href: https://artifacts.apis.io/kite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/kite/changelog/kite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kite-changelog.yml
- group: design
  href: https://artifacts.apis.io/kite/lifecycle/kite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kite/conventions/kite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kite-conventions.yml
- group: design
  href: https://artifacts.apis.io/kite/conventions/kite-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kite-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kite/authentication/kite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kite-authentication.yml
- group: design
  href: https://artifacts.apis.io/kite/errors/kite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kite/conformance/kite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kite-conformance.yml
- group: start
  href: https://artifacts.apis.io/kite/sandbox/kite-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kite-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/kite/well-known/kite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kite-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kite/security/kite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kite-domain-security.yml
- group: auth
  title: ''
  type: SecurityOverview
  url: https://docs.gokite.ai/kite-chain/6-reference
- group: commercial
  href: https://artifacts.apis.io/kite/terms/kite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kite/privacy/kite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kite/eligibility/kite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kite-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kite/data-license/kite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kite-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gokite-ai/passport-skills
created: '2026-07-17'
description: Kite (gokite.ai, formerly Zettablock) builds agentic payment infrastructure for the machine-to-machine economy. Kite Agent Passport gives autonomous AI agents their own identity, a funded wallet, user-set spending rules, delegated payment authority, and verifiable on-chain receipts, driven from a coding agent through the kpass and ksearch CLIs and a set of published Passport agent skills. Kite also operates Kite Chain, an EVM-compatible Avalanche-subnet Layer 1 (mainnet chain ID 2366, testnet 2368) with public HTTPS and WSS JSON-RPC endpoints, a stablecoin gasless transfer relayer built on EIP-3009 signed authorizations, and an x402 HTTP-402 payment surface with support for the Stripe/Tempo Machine Payments Protocol (MPP). Kite raised an $18M Series A led by PayPal Ventures and General Catalyst in September 2025.
image: https://gokite.ai/preview-newkiteai.png
layout: provider
mcp_servers:
- description: ''
  name: Kite MCP Server
  slug: kite-mcp-yml
modified: '2026-10-06'
name: Kite
nav: Providers
network: true
overview: 'Kite is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agentic Payments, AI Agents, x402, Stablecoins, and Blockchain.


  Kite''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, CLI, changelog, and 28 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 37.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.56
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 74.4
    discoverability: 76.7
    operational_transparency: 38.1
  previous_composite: 37.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kite/kite-2026-07-25T223907.png
security:
- kind: authentication
  name: Kite Authentication
  slug: kite-authentication
  summary_line: passkey/email-otp/oauth2/signed-authorization/delegated-session · 8 schemes
- kind: domain-security
  name: Kite Domain Security
  slug: kite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kite
tags:
- Agentic Payments
- AI Agents
- x402
- Stablecoins
- Blockchain
- EVM
- Layer 1
- Machine-to-Machine
- Identity
- Payments
- JSON-RPC
- Account Abstraction
website: https://gokite.ai/
---
