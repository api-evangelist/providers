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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Wallbit Agentic Access
  operation_count: 14
  slug: wallbit-agentic-access
  summary_line: 14 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server that lets an AI agent created in the Wallbit dashboard check balances, review spending, look up symbols and preview trades, with orders sent only after the account
  name: Wallbit MCP Server
  slug: wallbit-mcp
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to obtain bank account details
  name: Wallbit Account Details API
  slug: wallbit-account-details-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to revoke the API key used for authentication
  name: Wallbit API Key API
  slug: wallbit-api-key-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to query information about assets (stocks) and categories
  name: Wallbit Assets API
  slug: wallbit-assets-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to retrieve account balances
  name: Wallbit Balance API
  slug: wallbit-balance-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to block and unblock cards
  name: Wallbit Cards API
  slug: wallbit-cards-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to retrieve fee configuration for the authenticated user (e.g. stock trading fees by subscription tier)
  name: Wallbit Fees API
  slug: wallbit-fees-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints for deposit and withdrawal investment operations
  name: Wallbit Operations API
  slug: wallbit-operations-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to retrieve fiat exchange rates from Wallbit
  name: Wallbit Rates API
  slug: wallbit-rates-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to execute trading operations
  name: Wallbit Trades API
  slug: wallbit-trades-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to retrieve transaction history
  name: Wallbit Transactions API
  slug: wallbit-transactions-api
- baseURL: https://api.wallbit.io
  baseurl_source: declared
  description: Endpoints to obtain wallet addresses
  name: Wallbit Wallets API
  slug: wallbit-wallets-api
artifact_total: 33
common:
- group: other
  title: ''
  type: Leadership
  url: https://wallbit.io/team
- group: auth
  href: https://artifacts.apis.io/wallbit/scopes/wallbit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wallbit-scopes.yml
- group: agent
  href: https://artifacts.apis.io/wallbit/llms/wallbit-developer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallbit-developer-llms.txt
- group: agent
  href: https://artifacts.apis.io/wallbit/agentic-access/wallbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wallbit-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wallbit/rate-limits/wallbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wallbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wallbit/plans/wallbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wallbit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wallbit/rules/wallbit-rules.yml
  title: ''
  type: Spectral
  url: rules/wallbit-rules.yml
- group: design
  href: https://artifacts.apis.io/wallbit/json-ld/wallbit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wallbit-context.jsonld
- group: design
  href: https://artifacts.apis.io/wallbit/vocabulary/wallbit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wallbit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wallbit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wallbit/data-model/wallbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wallbit-data-model.yml
- group: design
  href: https://artifacts.apis.io/wallbit/conventions/wallbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wallbit-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.wallbit.io/
- group: auth
  href: https://artifacts.apis.io/wallbit/security/wallbit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wallbit-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wallbit.io
- group: design
  href: https://artifacts.apis.io/wallbit/lifecycle/wallbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wallbit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wallbit/errors/wallbit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wallbit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wallbit/conformance/wallbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallbit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wallbit/llms/wallbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallbit-llms.txt
- group: auth
  href: https://artifacts.apis.io/wallbit/well-known/wallbit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wallbit-security.txt
- group: auth
  href: https://artifacts.apis.io/wallbit/well-known/wallbit-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wallbit-help-security.txt
- group: agent
  href: https://artifacts.apis.io/wallbit/well-known/wallbit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wallbit-well-known.yml
- group: other
  href: https://artifacts.apis.io/wallbit/hosts/wallbit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wallbit-hosts.yml
- group: other
  href: https://artifacts.apis.io/wallbit/vendors/wallbit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wallbit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wallbit/authentication/wallbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallbit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wallbit/security/wallbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wallbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wallbit/security/wallbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wallbit.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wallbit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wallbit.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wallbit.io/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wallbit.io/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://developer.wallbit.io/dashboard
- group: operate
  title: ''
  type: Support
  url: https://help.wallbit.io/es/
- group: company
  title: ''
  type: Blog
  url: https://wallbit.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://wallbit.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.wallbit.io/es/articles/8532080-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.wallbit.io/es/articles/8510751-politica-de-privacidad-y-datos
- group: auth
  title: ''
  type: Security
  url: https://wallbit.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wallbit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wallbit/
- group: other
  title: ''
  type: X
  url: https://x.com/wallbit_app
created: '2026-12-24'
description: Wallbit is a global neobank (Y Combinator-backed) offering US bank accounts, investing in stocks, ETFs and bonds, Visa cards, crypto deposit rails and local-currency transfers for people across Latin America and beyond. Its public API, branded Wallbit for Agents, gives account holders programmatic, API-key-authenticated access to their own balances, transaction history, bank account details, crypto wallets, exchange rates, asset data, stock trades, internal transfers and card controls, and is documented for use with AI coding agents such as Claude Code, Cursor, Windsurf and v0.
image: https://framerusercontent.com/images/gwteBGP4X9x24tinr6WzmEXbLA.png
json_schemas:
- name: AccountDetails
  property_count: 12
  slug: wallbit-account-details
- name: Asset
  property_count: 14
  slug: wallbit-asset
- name: PublicExchangeRate
  property_count: 5
  slug: wallbit-public-exchange-rate
- name: TradeRequest
  property_count: 9
  slug: wallbit-trade-request
- name: Trade
  property_count: 11
  slug: wallbit-trade
- name: Transaction
  property_count: 10
  slug: wallbit-transaction
jsonld:
- class_count: 13
  name: Wallbit Context
  property_count: 56
  slug: wallbit-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.wallbit.io requiring OAuth.
  name: Wallbit MCP
  slug: wallbit-mcp
modified: '2026-12-24'
name: Wallbit
nav: Providers
network: true
overview: 'Wallbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account Details API, API Key API, Assets API, and 9 more. Tagged areas include Banking, Neobank, Fintech, Investing, and Trading.


  The Wallbit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wallbit''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Wallbit Plans Pricing
  plan_count: 3
  slug: wallbit-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Wallbit Rate Limits
  slug: wallbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Wallbit API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: wallbit-rules
scopes:
- name: Wallbit Scopes
  scope_count: 3
  slug: wallbit-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 20.4
      score: 38.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 38.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wallbit Authentication
  slug: wallbit-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wallbit Domain Security
  slug: wallbit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wallbit Vulnerability Disclosure
  slug: wallbit-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Wallbit Trust Center
  slug: wallbit-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II
skill_count: 4
skills:
- name: wallbit-buy-stock
  slug: wallbit-buy-stock
  url: https://artifacts.apis.io/wallbit/skills/wallbit-buy-stock.md
- name: wallbit-check-finances
  slug: wallbit-check-finances
  url: https://artifacts.apis.io/wallbit/skills/wallbit-check-finances.md
- name: wallbit-freeze-card
  slug: wallbit-freeze-card
  url: https://artifacts.apis.io/wallbit/skills/wallbit-freeze-card.md
- name: wallbit-receive-funds
  slug: wallbit-receive-funds
  url: https://artifacts.apis.io/wallbit/skills/wallbit-receive-funds.md
slug: wallbit
tags:
- Banking
- Neobank
- Fintech
- Investing
- Trading
- Stocks
- Payments
- Cards
- Cryptocurrency
- Agents
website: https://wallbit.io
---
