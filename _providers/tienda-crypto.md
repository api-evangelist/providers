---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://doug.tiendacrypto.com/v1
  baseurl_source: declared
  description: 'Doug, the TiendaCrypto API Broker: a REST API authenticated with x-api-key and x-api-secret headers that lets a partner company register its users, upload identity documentation, lock prices and creat'
  name: TiendaCrypto API Broker (Doug)
  slug: tienda-crypto-api
artifact_total: 18
asyncapis:
- description: ''
  name: Tienda Crypto Webhooks
  slug: tienda-crypto-webhooks
common:
- group: design
  href: https://artifacts.apis.io/tienda-crypto/rules/tienda-crypto-rules.yml
  title: ''
  type: Spectral
  url: rules/tienda-crypto-rules.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/json-ld/tienda-crypto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tienda-crypto-context.jsonld
- group: design
  href: https://artifacts.apis.io/tienda-crypto/vocabulary/tienda-crypto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tienda-crypto-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tienda-crypto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/asyncapi/tienda-crypto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tienda-crypto-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/data-model/tienda-crypto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tienda-crypto-data-model.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/components/tienda-crypto-components.yml
  title: ''
  type: Components
  url: components/tienda-crypto-components.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/conventions/tienda-crypto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tienda-crypto-conventions.yml
- group: start
  href: https://artifacts.apis.io/tienda-crypto/sandbox/tienda-crypto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tienda-crypto-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tienda-crypto/authentication/tienda-crypto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tienda-crypto-authentication.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/lifecycle/tienda-crypto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tienda-crypto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/errors/tienda-crypto-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tienda-crypto-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tienda-crypto/conformance/tienda-crypto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tienda-crypto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tienda-crypto/llms/tienda-crypto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tienda-crypto-llms.txt
- group: build
  href: https://artifacts.apis.io/tienda-crypto/mcp/tienda-crypto-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tienda-crypto-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tienda-crypto/mcp/tienda-crypto-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tienda-crypto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tienda-crypto/well-known/tienda-crypto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tienda-crypto-well-known.yml
- group: other
  href: https://artifacts.apis.io/tienda-crypto/hosts/tienda-crypto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tienda-crypto-hosts.yml
- group: other
  href: https://artifacts.apis.io/tienda-crypto/vendors/tienda-crypto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tienda-crypto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tienda-crypto/security/tienda-crypto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tienda-crypto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiendacrypto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tiendacrypto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tiendacrypto.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://ayuda.tiendacrypto.com/es/
- group: start
  title: ''
  type: Login
  url: https://app.tiendacrypto.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiendacrypto.com/tyc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiendacrypto.com/privacy
- group: other
  title: ''
  type: X
  url: https://twitter.com/tiendacrypto
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tiendacrypto_oficial/
- group: other
  title: ''
  type: Telegram
  url: https://t.me/TiendaCrypto
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tiendacrypto.com/privacy
created: '2026-12-24'
description: 'TiendaCrypto is an Argentine cryptocurrency exchange ("El exchange de criptomonedas más simple") where consumers buy and sell crypto in pesos, backed by Y Combinator. Through Doug, its TiendaCrypto API Broker, companies can offer crypto buy/sell and swap to their own users: onboarding and KYC document upload, price locks and orders, fiat ARS balances and bank withdrawals, blockchain wallets and withdrawals across Ethereum, Binance Smart Chain and Polygon, price history, websockets and HMAC-signed webhooks, with a separate sandbox environment.'
image: https://app.tiendacrypto.com/assets/images/tc_home_screen.png
json_schemas:
- name: GetV1OrderOrderidResponse
  property_count: 10
  slug: tienda-crypto-get-v1-order-orderid-response
- name: GetV1OrderResponse
  property_count: 9
  slug: tienda-crypto-get-v1-order-response
- name: GetV1UserUseridOrdersResponse
  property_count: 11
  slug: tienda-crypto-get-v1-user-userid-orders-response
- name: PostV1OrderResponse
  property_count: 8
  slug: tienda-crypto-post-v1-order-response
- name: PostV1TransactionWithdrawResponse
  property_count: 12
  slug: tienda-crypto-post-v1-transaction-withdraw-response
- name: PostV1UserRequest
  property_count: 9
  slug: tienda-crypto-post-v1-user-request
jsonld:
- class_count: 36
  name: Tienda Crypto Context
  property_count: 91
  slug: tienda-crypto-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.tiendacrypto.com; 3 tools listed.
  name: TiendaCrypto MCP servers
  slug: tiendacrypto-mcp-servers
modified: '2026-12-24'
name: TiendaCrypto
nav: Providers
network: true
overview: 'TiendaCrypto is listed with 1 API on the [APIs.io](https://apis.io/) network: API Broker (Doug). Tagged areas include Company, Cryptocurrency, Exchange, Brokerage, and Fintech.


  The TiendaCrypto catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TiendaCrypto''s developer surface includes sandbox, authentication, documentation, and 28 more developer resources.'
plans:
- name: TiendaCrypto Plans Pricing
  plan_count: 0
  slug: tienda-crypto-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: TiendaCrypto Rate Limits
  slug: tienda-crypto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: TiendaCrypto API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: tienda-crypto-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.97
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 37.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TiendaCrypto Authentication
  slug: tienda-crypto-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TiendaCrypto Domain Security
  slug: tienda-crypto-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: tienda-crypto-create-and-get-user
  slug: tienda-crypto-create-and-get-user
  url: https://artifacts.apis.io/tienda-crypto/skills/tienda-crypto-create-and-get-user.md
- name: tienda-crypto-create-order
  slug: tienda-crypto-create-order
  url: https://artifacts.apis.io/tienda-crypto/skills/tienda-crypto-create-order.md
- name: tienda-crypto-withdraw-transaction
  slug: tienda-crypto-withdraw-transaction
  url: https://artifacts.apis.io/tienda-crypto/skills/tienda-crypto-withdraw-transaction.md
slug: tienda-crypto
tags:
- Company
- Cryptocurrency
- Exchange
- Brokerage
- Fintech
- Argentina
- Payments
- Blockchain
website: https://tiendacrypto.com/
---
