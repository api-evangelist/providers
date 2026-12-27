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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Request Finance platform — accounts payable / receivable, invoices, payroll, organizations and clients — that Consola Finance's crypto accounting product is now part of. JSON over HTT
  name: Request Finance API
  slug: request-finance-api
artifact_total: 6
asyncapis:
- description: ''
  name: Consola Finance Webhooks
  slug: consola-finance-webhooks
common:
- group: other
  href: https://artifacts.apis.io/consola-finance/hosts/consola-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/consola-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/consola-finance/vendors/consola-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/consola-finance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/consola-finance/security/consola-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consola-finance-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.request.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.request.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.request.finance/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.request.finance/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.request.finance/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.request.finance
- group: company
  title: ''
  type: Blog
  url: https://www.request.finance/category/product-updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.request.finance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RequestFinance
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/request-finance/workspace/request-finance-api-public
- group: auth
  href: https://artifacts.apis.io/consola-finance/authentication/consola-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/consola-finance-authentication.yml
- group: operate
  href: https://artifacts.apis.io/consola-finance/rate-limits/consola-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/consola-finance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/consola-finance/asyncapi/consola-finance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/consola-finance-webhooks.yml
- group: start
  href: https://artifacts.apis.io/consola-finance/sandbox/consola-finance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/consola-finance-sandbox.yml
- group: design
  href: https://artifacts.apis.io/consola-finance/conventions/consola-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/consola-finance-conventions.yml
- group: agent
  href: https://artifacts.apis.io/consola-finance/well-known/consola-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/consola-finance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/consola-finance/scopes/consola-finance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/consola-finance-scopes.yml
created: '2026-07-17'
description: Consola Finance is an enterprise-grade automated crypto accounting and finance platform for digital assets, acquired by and now operating as part of Request Finance. It lets finance and accounting teams monitor wallets across 25+ blockchains and 20+ exchanges (Binance, Coinbase, Kraken, KuCoin and others), automate bookkeeping, categorize and label on-chain transactions, filter spam, and generate audit-ready reports — transaction history, historical wallet balances, team breakdowns, contact lists, and realized / unrealized gains and losses — exported to CSV, XLSX and JSON, with integrations into existing ERP and accounting systems. As part of Request Finance it shares the Request Finance REST API for accounts payable / receivable, invoicing and payroll, authenticated with API keys or OAuth over JSON/HTTPS.
image: https://avatars.githubusercontent.com/RequestFinance
layout: provider
modified: '2026-07-18'
name: Consola Finance
nav: Providers
network: true
overview: 'Consola Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Accounting, Digital Assets, Web3 Finance, and Accounts Payable.


  The Consola Finance catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Consola Finance''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, authentication, and 13 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 3
  name: Consola Finance Rate Limits
  slug: consola-finance-rate-limits
scopes:
- name: Consola Finance Scopes
  scope_count: 5
  slug: consola-finance-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 18.8
      score: 18.1
      weight: 0.15
    base: 35.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 35.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/consola-finance/consola-finance-2026-07-25T210307.png
security:
- kind: authentication
  name: Consola Finance Authentication
  slug: consola-finance-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Consola Finance Domain Security
  slug: consola-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: consola-finance
tags:
- Company
- Crypto Accounting
- Digital Assets
- Web3 Finance
- Accounts Payable
- Accounts Receivable
- Invoicing
- Payroll
- Bookkeeping
- Blockchain
website: https://docs.request.finance/
---
