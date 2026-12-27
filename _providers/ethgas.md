---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ETHGas v1 REST + WebSocket API for market data, order placement/management, funding (collateral deposits/withdrawals), and validator/builder operations across whole-block commitments and inclusion pre
  name: ETHGas API
  slug: ethgas-api
artifact_total: 4
asyncapis:
- description: ''
  name: Ethgas Websocket Webhooks
  slug: ethgas-websocket-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://ethgas.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ethgas.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ethgas.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.ethgas.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ethgas.com/developer-resources/technical-integration
- group: company
  title: ''
  type: Blog
  url: https://ethgas.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ethgas-developer
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/ethgas
- group: start
  title: ''
  type: SignUp
  url: https://app.ethgas.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ethgas.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ethgas.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ethgas/authentication/ethgas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ethgas-authentication.yml
- group: design
  href: https://artifacts.apis.io/ethgas/conventions/ethgas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ethgas-conventions.yml
- group: design
  href: https://artifacts.apis.io/ethgas/errors/ethgas-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ethgas-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ethgas/lifecycle/ethgas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ethgas-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ethgas/changelog/ethgas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ethgas-changelog.yml
- group: start
  href: https://artifacts.apis.io/ethgas/sandbox/ethgas-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ethgas-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ethgas/asyncapi/ethgas-websocket-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ethgas-websocket-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ethgas/mcp/ethgas-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ethgas-mcp.yml
- group: design
  href: https://artifacts.apis.io/ethgas/conformance/ethgas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ethgas-conformance.yml
- group: build
  href: https://artifacts.apis.io/ethgas/packages/ethgas-packages.yml
  title: ''
  type: Packages
  url: packages/ethgas-packages.yml
- group: agent
  href: https://artifacts.apis.io/ethgas/well-known/ethgas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ethgas-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ethgas/llms/ethgas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethgas-llms.txt
- group: auth
  href: https://artifacts.apis.io/ethgas/security/ethgas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethgas-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ethgas/terms/ethgas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ethgas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ethgas/privacy/ethgas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ethgas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ethgas/eligibility/ethgas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ethgas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ethgas/ai-preferences/ethgas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ethgas-ai-preferences.yml
created: '2026-07-17'
description: ETHGas is an Ethereum blockspace exchange that turns Ethereum blockspace into a tradable commodity, enabling instant transactions through preconfirmations (execution and inclusion preconfs), whole-block commitments, and base-fee futures. Its public developer platform exposes a v1 REST API and a WebSocket streaming API for market data, order placement and management, funding (collateral deposits and withdrawals), and validator/builder registration. Authentication uses an EIP-712 wallet-signature login that issues a short-lived JWT bearer token; public market-data endpoints under /api/v1/p require none. ETHGas runs on Ethereum mainnet with a Hoodi testnet environment, and backs the exchange with a Commit-Boost validator module and a modified rbuilder block builder. ETHGas is backed by Polychain.
image: https://ethgas.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: ETHGas
nav: Providers
network: true
overview: 'ETHGas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Blockchain, Ethereum, and Trading.


  The ETHGas catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ETHGas'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 20.6
      score: 17.7
      weight: 0.15
    base: 38.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 38.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ethgas/ethgas-2026-07-25T213653.png
security:
- kind: authentication
  name: ETHGas Authentication
  slug: ethgas-authentication
  summary_line: wallet-signature/http-bearer · 2 schemes
- kind: domain-security
  name: ETHGas Domain Security
  slug: ethgas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ethgas
tags:
- Company
- Infrastructure
- Blockchain
- Ethereum
- Trading
- Preconfirmations
- Blockspace
- MEV
- DeFi
- Web3
website: https://ethgas.com
---
