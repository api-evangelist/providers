---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Circle Agentic Access
  operation_count: 2
  slug: circle-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Sponsor gas fees on behalf of users or let users pay gas in USDC via Circle Paymaster, removing native-token friction from onboarding.
  name: Gas Station and Paymaster
  slug: gas-station
- baseURL: https://api.circle.com/v1/w3s
  baseurl_source: declared
  description: Retrieve a log of actions taken in your Circle account.
  name: Circle Audit Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: List audit log entries
    question: Who changed settings in my account and when?
  - id: getAuditLogById
    intent: Get one audit log entry
    question: What exactly happened in a single audit log entry?
  phrasing_ops: 2
  slug: circle-audit-logs-api
artifact_total: 24
asyncapis:
- description: AsyncAPI description of Circle's outbound webhook (notification) surfaces. Circle delivers event notifications by POSTing a JSON body to a subscriber endpoint that is registered via product-specific n
  name: Circle Webhook Notifications
  slug: circle-webhooks-asyncapi
collections:
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled Wallets NFTs API
  slug: open-circle-nfts-api
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled Wallets NFTs Signing API
  slug: open-circle-signing-api
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled Wallets NFTs Tokens API
  slug: open-circle-tokens-api
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled Wallets NFTs Transactions API
  slug: open-circle-transactions-api
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled Wallets NFTs Wallet Sets API
  slug: open-circle-wallet-sets-api
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled NFTs Wallets API
  slug: open-circle-wallets-api
- collection_type: open
  name: Circle Web3 Services (W3S) — Developer-Controlled Wallets API
  slug: open-circle
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/circle/overview
- group: commercial
  href: https://artifacts.apis.io/circle/plans/circle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/circle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/circle/rate-limits/circle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/circle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/circle/finops/circle-finops.yml
  title: ''
  type: FinOps
  url: finops/circle-finops.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://developers.circle.com/ai/skills
- group: docs
  title: ''
  type: APIReference
  url: https://developers.circle.com/api-reference
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.circle.com/ai/mcp
- group: agent
  href: https://artifacts.apis.io/circle/agentic-access/circle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/circle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/circle/security/circle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/circle/authentication/circle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/circle-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/circleco
- group: company
  title: ''
  type: Website
  url: https://www.circle.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.circle.com/
- group: start
  title: ''
  type: Console
  url: https://console.circle.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.circle.com/w3s/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.circle.com/w3s/getting-started
- group: operate
  title: ''
  type: StatusPage
  url: https://status.circle.com/
- group: operate
  title: ''
  type: Support
  url: https://support.usdc.circle.com/
- group: company
  title: ''
  type: Blog
  url: https://www.circle.com/blog
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/buildoncircle
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/circlefin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.circle.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.circle.com/legal/terms-of-service
- group: design
  href: https://artifacts.apis.io/circle/json-ld/circle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/circle-context.jsonld
- group: docs
  href: https://artifacts.apis.io/circle/json-schema/circle-wallet-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/circle-wallet-schema.json
- group: docs
  href: https://artifacts.apis.io/circle/json-schema/circle-transaction-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/circle-transaction-schema.json
- group: docs
  href: https://artifacts.apis.io/circle/asyncapi/circle-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/circle-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/circle/rules/circle-rules.yml
  title: ''
  type: Spectral
  url: rules/circle-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.circle.com/llms.txt
- group: other
  href: https://artifacts.apis.io/circle/privacy/circle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circle-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/circlefin/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/circlefin/sidequestor
created: '2024-11-07'
description: Circle Internet Financial is the issuer of USDC and EURC and operates a developer platform for moving regulated stablecoin money across the internet. Their APIs cover programmable wallets (developer- and user-controlled), gas sponsorship, the Cross-Chain Transfer Protocol (CCTP), Gateway unified balances, the Smart Contract Platform, the Circle Payments Network (CPN) for cross-border payments, compliance, StableFX trading on Arc, and xReserve for issuing USDC-backed stablecoins.
finops:
- has_sources: false
  method: generated
  name: Circle Finops
  primary_unit: request
  service_category: API
  slug: circle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/circle.png
json_schemas:
- name: Circle Transaction
  property_count: 17
  slug: circle-transaction
- name: Circle Wallet
  property_count: 11
  slug: circle-wallet
jsonld:
- class_count: 0
  name: Circle Context
  property_count: 6
  slug: circle-context
layout: provider
mcp_servers:
- description: ''
  name: Circle MCP Server
  slug: mcp
- description: Remote MCP server at api.circle.com over HTTP; 4 tools listed.
  name: Circle MCP Server
  slug: circle
modified: '2026-05-30'
name: Circle
nav: Providers
network: true
overview: 'Circle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Audit Logs API, and 1 more. Tagged areas include Blockchain, Compliance, Cross-Chain, Currency, and Money.


  The Circle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Circle''s developer surface includes API reference, authentication, developer portal, developer console, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: Circle Plans Pricing
  plan_count: 3
  slug: circle-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Circle Rate Limits
  slug: circle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Circle — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: circle-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Circle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: circle-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Circle API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: circle-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 19.5
      score: 16.8
      weight: 0.15
    base: 42.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 66.4
    developer_ergonomics: 47.0
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/circle/circle-2026-06-20T174349.png
security:
- kind: authentication
  name: Circle Authentication
  slug: circle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Circle Domain Security
  slug: circle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: circle
tags:
- Blockchain
- Compliance
- Cross-Chain
- Currency
- Money
- Payments
- Stablecoins
- Transfers
- USDC
- Wallets
- Stablecoin Issuance
website: https://www.circle.com/
---
