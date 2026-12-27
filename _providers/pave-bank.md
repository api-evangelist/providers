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
- description: 'Partner API for programmable multi-asset banking: Accounts, Address, Balance, Crypto, Documents, FX, Return, RFI, Sandbox, Statement, Transactions, and Transfer resources, plus real-time signed webhoo'
  name: Pave Bank Partner API
  slug: pave-bank-partner-api
artifact_total: 4
asyncapis:
- description: ''
  name: Pave Bank Webhooks
  slug: pave-bank-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://pavebank.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pavebank.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pavebank.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pavebank.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pavebank.com/docs
- group: auth
  href: https://artifacts.apis.io/pave-bank/authentication/pave-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pave-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/pave-bank/conventions/pave-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pave-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/pave-bank/conventions/pave-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pave-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/pave-bank/errors/pave-bank-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pave-bank-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pave-bank/asyncapi/pave-bank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pave-bank-webhooks.yml
- group: build
  href: https://artifacts.apis.io/pave-bank/packages/pave-bank-packages.yml
  title: ''
  type: Packages
  url: packages/pave-bank-packages.yml
- group: build
  href: https://artifacts.apis.io/pave-bank/packages/pave-bank-packages.yml
  title: ''
  type: SDKs
  url: packages/pave-bank-packages.yml
- group: design
  href: https://artifacts.apis.io/pave-bank/conformance/pave-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pave-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pave-bank/conformance/pave-bank-conformance.yml
  title: ''
  type: Compliance
  url: conformance/pave-bank-conformance.yml
- group: start
  href: https://artifacts.apis.io/pave-bank/sandbox/pave-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pave-bank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pave-bank/lifecycle/pave-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pave-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/pave-bank/llms/pave-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pave-bank-llms.txt
- group: auth
  href: https://artifacts.apis.io/pave-bank/security/pave-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pave-bank-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pavebank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pavebank.com/en/legal?tab=privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.pavebank.com
- group: other
  href: https://artifacts.apis.io/pave-bank/privacy/pave-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pave-bank-privacy-policy.yml
created: '2026-07-17'
description: Pave Bank is a licensed, regulated digital bank (National Bank of Georgia, License 305) delivering multi-asset, programmable banking. Its Partner API lets developers open and manage accounts, initiate domestic and cross-border transfers, execute FX, hold and move 29 fiat currencies plus digital assets (USDT, USDC, BTC, ETH), read real-time balances and transaction history, generate bank statements, and receive signed real-time webhooks. Pave positions itself as an "operating system for money" with an app-and-API programmability model built on a first-party Go Application Development Kit (PDK). Authentication is OAuth 2.0 client credentials with role-based access; requests support idempotency keys and optional JWT payload signing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pave-bank.png
layout: provider
modified: '2026-07-20'
name: Pave Bank
nav: Providers
network: true
overview: 'Pave Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Payments, and Digital Assets.


  The Pave Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Pave Bank''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, and 17 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.67
      facet: regulatory
      mean: 20.4
      score: 15.9
      weight: 0.15
    base: 39.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 38.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pave-bank/pave-bank-2026-08-07T191602.png
security:
- kind: authentication
  name: Pave Bank Authentication
  slug: pave-bank-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Pave Bank Domain Security
  slug: pave-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pave-bank
tags:
- Company
- Fintech
- Banking
- Payments
- Digital Assets
- Stablecoins
- Cross-Border Payments
- Programmable Money
website: https://pavebank.com/en
---
