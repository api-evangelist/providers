---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: DeBank Agentic Access
  operation_count: 42
  slug: debank-agentic-access
  summary_line: 42 operations · 4 acting
api_count: 1
apis:
- description: OAuth 2.0 authorization-code sign-in for dApps. After a user authorizes, the dApp exchanges the code at api.connect.debank.com/oauth/token using HTTP Basic client credentials and reads the user's base
  name: DeBank Connect
  slug: debank-connect
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: The Account API from DeBank — 1 operation(s) for account.
  name: DeBank Account API
  slug: debank-account-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: Get app info
  name: DeBank App Protocol API
  slug: debank-app-protocol-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: Get chain info
  name: DeBank Chain API
  slug: debank-chain-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: The cloud API from DeBank — 5 operation(s) for cloud.
  name: DeBank Cloud API
  slug: debank-cloud-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: The official API from DeBank — 2 operation(s) for official.
  name: DeBank Official API
  slug: debank-official-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: Get pool info
  name: DeBank Pool API
  slug: debank-pool-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: Get protocol info
  name: DeBank Protocol API
  slug: debank-protocol-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: Get token info
  name: DeBank Token API
  slug: debank-token-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: Get user info such as total balance, token list, and portfolio in each protocol
  name: DeBank User API
  slug: debank-user-api
- baseURL: https://pro-openapi.debank.com
  baseurl_source: declared
  description: It is not stable at present. If you want to use it, please contact the official first.
  name: DeBank Wallet API
  slug: debank-wallet-api
artifact_total: 22
collections:
- collection_type: open
  name: DeBank OpenAPI
  slug: open-debank-pro
common:
- group: company
  title: ''
  type: Blog
  url: https://debank.com/blog/
- group: other
  href: https://artifacts.apis.io/debank/overlays/debank-pro-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/debank-pro-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/debank/agentic-access/debank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/debank/security/debank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/debank/authentication/debank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/debank-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://debank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.debank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.debank.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.debank.com/en/readme/api-pro-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.debank.com/en/readme/open-api
- group: start
  title: ''
  type: SignUp
  url: https://cloud.debank.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.cloud.debank.com/en/terms-of-service
- group: operate
  title: ''
  type: Support
  url: mailto:hello.cloud@debank.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeBankDeFi
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.debank.com/en/readme/changelog
- group: agent
  href: https://artifacts.apis.io/debank/llms/debank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debank-llms.txt
- group: build
  href: https://artifacts.apis.io/debank/packages/debank-packages.yml
  title: ''
  type: Packages
  url: packages/debank-packages.yml
- group: design
  href: https://artifacts.apis.io/debank/conventions/debank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/debank-conventions.yml
- group: design
  href: https://artifacts.apis.io/debank/lifecycle/debank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/debank-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/debank/changelog/debank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/debank-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/debank/plans/debank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/debank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/debank/rate-limits/debank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/debank-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/debank/conformance/debank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/debank-conformance.yml
- group: design
  href: https://artifacts.apis.io/debank/data-model/debank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/debank-data-model.yml
- group: design
  href: https://artifacts.apis.io/debank/errors/debank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/debank-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/debank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/debank/terms/debank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/debank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/debank/eligibility/debank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/debank-eligibility.yml
created: '2026-08-12'
description: DeBank is a Web3 portfolio tracker and DeFi data platform operated by DeBank Global Pte. Ltd. (Singapore) that indexes wallet balances, protocol positions, NFTs, token prices and transaction history across a large set of EVM and non-EVM chains. Its developer arm, DeBank Cloud, exposes that data core as the DeBank OpenAPI (a Swagger 2.0 contract at pro-openapi.debank.com covering chain, protocol, pool, token, user-portfolio and wallet transaction-simulation endpoints), as DeBank Connect (an OAuth 2.0 authorization-code sign-in that lets a dApp read an authorizing user's base, on-chain and social data), and as an Official Account messaging API for reaching on-chain users through DeBank Hi. Access is metered in prepaid "units" bought from the DeBank Cloud dashboard, keyed by an AccessKey header, with a 14-day free trial and a documented 100 requests/second ceiling on the Pro plan.
image: https://static-assets.debank.com/files/e8aeedfa-2679-429e-ad80-b469f5ca96c2.png
layout: provider
modified: '2026-10-06'
name: DeBank
nav: Providers
network: true
overview: 'DeBank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, App Protocol API, Chain API, and 8 more. Tagged areas include Web3, DeFi, Blockchain, Cryptocurrency, and Portfolio Tracking.


  The DeBank catalog on APIs.io includes 1 Spectral governance ruleset.


  DeBank''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, signup flow, support, and 21 more developer resources.'
plans:
- name: DeBank Plans Pricing
  plan_count: 0
  slug: debank-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: DeBank Rate Limits
  slug: debank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: DeBank API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: debank-rules
scopes:
- name: DeBank Scopes
  scope_count: 3
  slug: debank-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 19.5
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/debank/debank-2026-08-17T080851.png
security:
- kind: authentication
  name: DeBank Authentication
  slug: debank-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: DeBank Domain Security
  slug: debank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: DeBank token and NFT approval risk review
  slug: debank-approval-risk-review
  url: https://artifacts.apis.io/debank/skills/debank-approval-risk-review.md
- name: DeBank transaction preflight
  slug: debank-transaction-preflight
  url: https://artifacts.apis.io/debank/skills/debank-transaction-preflight.md
- name: DeBank wallet portfolio snapshot
  slug: debank-wallet-portfolio-snapshot
  url: https://artifacts.apis.io/debank/skills/debank-wallet-portfolio-snapshot.md
slug: debank
tags:
- Web3
- DeFi
- Blockchain
- Cryptocurrency
- Portfolio Tracking
- On-Chain Data
- Wallets
- Token Data
- NFT
- Ethereum
- OAuth
- Market Data
- Authentication
website: https://debank.com/
---
