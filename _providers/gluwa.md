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
    idempotency: documented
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Gluwa borderless financial platform — balances, fees, transactions, payment QR codes, wrap/unwrap, and the Exchange API (quotes, orders, order books). Secured with API keys and addres
  name: Gluwa API
  slug: gluwa-api
artifact_total: 4
asyncapis:
- description: ''
  name: Gluwa Webhooks
  slug: gluwa-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://gluwa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.gluwa.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gluwa.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gluwa.com/api/api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gluwa.com/get-started/dashboard.md
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.gluwa.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@gluwa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gluwa
- group: auth
  href: https://artifacts.apis.io/gluwa/authentication/gluwa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gluwa-authentication.yml
- group: design
  href: https://artifacts.apis.io/gluwa/conventions/gluwa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gluwa-conventions.yml
- group: design
  href: https://artifacts.apis.io/gluwa/conventions/gluwa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gluwa-conventions.yml
- group: design
  href: https://artifacts.apis.io/gluwa/errors/gluwa-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gluwa-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gluwa/asyncapi/gluwa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gluwa-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/gluwa/changelog/gluwa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gluwa-changelog.yml
- group: build
  href: https://artifacts.apis.io/gluwa/packages/gluwa-packages.yml
  title: ''
  type: Packages
  url: packages/gluwa-packages.yml
- group: build
  href: https://artifacts.apis.io/gluwa/packages/gluwa-packages.yml
  title: ''
  type: SDKs
  url: packages/gluwa-packages.yml
- group: agent
  href: https://artifacts.apis.io/gluwa/llms/gluwa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gluwa-llms.txt
- group: auth
  href: https://artifacts.apis.io/gluwa/security/gluwa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gluwa-domain-security.yml
created: '2026-07-17'
description: Gluwa is a borderless financial platform and blockchain infrastructure company that connects emerging markets to the global economy. Its consumer surface is the Gluwa Wallet, Dashboard, Invest (Investor DAO / fixed-term interest accounts) and Exchange, backed by the Gluwacoin interoperable stablecoin standard (USDG, KRWG, NGNG). Gluwa exposes a REST API (balances, fees, transactions, payment QR codes, wrap/unwrap, and an Exchange API for quotes, orders and order books) secured with API keys and address signatures, with webhooks and idempotent transaction requests. Gluwa also builds and operates Creditcoin, an EVM-compatible layer-1 blockchain, and the Universal Smart Contract (USC) multichain framework, shipping TypeScript, Solidity, PHP, .NET and Java SDKs. Originally surfaced as a 500 Global portfolio company.
image: https://gluwa.com/resources/meta-image.png
layout: provider
modified: '2026-07-19'
name: Gluwa
nav: Providers
network: true
overview: 'Gluwa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cryptocurrency, Stablecoins, and Payments.


  The Gluwa catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Gluwa''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, authentication, changelog, and 11 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.93
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 26.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gluwa/gluwa-2026-07-25T215947.png
security:
- kind: authentication
  name: Gluwa Authentication
  slug: gluwa-authentication
  summary_line: apiKey/http-signature · 2 schemes
- kind: domain-security
  name: Gluwa Domain Security
  slug: gluwa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gluwa
tags:
- Company
- Blockchain
- Cryptocurrency
- Stablecoins
- Payments
- Fintech
- Wallets
- Creditcoin
- Smart Contracts
- Emerging Markets
website: https://gluwa.com
---
