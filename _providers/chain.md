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
    error_semantics: false
    event_surface_described: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Chain's unified REST API for stablecoin payments (funding, payouts, payees), card issuing, wallets, and a double-entry ledger. Bearer API-key auth with sandbox and live key prefixes (sk_sandbox_ / sk_
  name: Chain API
  slug: chain-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/chain/security/chain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chain.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://chain.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://chain.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://chain.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://chain.com/documentation
- group: auth
  href: https://artifacts.apis.io/chain/authentication/chain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chain-authentication.yml
- group: design
  title: ''
  type: Webhooks
  url: https://chain.com/documentation/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://chain.com/documentation/sdks
- group: build
  href: https://artifacts.apis.io/chain/packages/chain-packages.yml
  title: ''
  type: Packages
  url: packages/chain-packages.yml
- group: design
  href: https://artifacts.apis.io/chain/conventions/chain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chain-conventions.yml
- group: design
  href: https://artifacts.apis.io/chain/conventions/chain-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chain-conventions.yml
- group: design
  href: https://artifacts.apis.io/chain/lifecycle/chain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chain-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/chain/sandbox/chain-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chain-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/chain/llms/chain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chain-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://chain.com/blog
- group: operate
  title: ''
  type: Support
  url: https://chain.com/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://chain.com/developers/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://chain.com/developers/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chain
- group: start
  title: ''
  type: SignUp
  url: https://app.chain.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chain.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chain.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/chain/terms/chain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chain/privacy/chain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chain/eligibility/chain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chain-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chain/data-license/chain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chain-data-license.yml
created: '2026-07-17'
description: Chain is a stablecoin payments infrastructure platform that lets enterprises move money globally across both traditional banking rails and digital-currency networks. Its unified REST API covers funding, payouts and payees; virtual and physical card issuing; wallet registration with compliance screening; and a double-entry ledger for reconciliation. Chain connects ACH, Fedwire, FedNow, SEPA, Faster Payments, Visa and Mastercard with multi-stablecoin support (USDC, USDT, USDP, RLUSD) for real-time settlement and payouts to 200+ countries. The platform exposes API-key (Bearer) authentication, an idempotency-key header, webhooks with signature verification, and separate sandbox and live environments for developers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chain.png
layout: provider
modified: '2026-07-18'
name: Chain
nav: Providers
network: true
overview: 'Chain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Stablecoins, Cryptocurrency, and Blockchain.


  Chain''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, engineering blog, support, and 20 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 34.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 33.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chain/chain-2026-07-25T205022.png
security:
- kind: authentication
  name: Chain Authentication
  slug: chain-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chain Domain Security
  slug: chain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chain
tags:
- Company
- Payments
- Stablecoins
- Cryptocurrency
- Blockchain
- Financial Services
- Wallets
- Cards
- Cross-Border Payments
website: https://chain.com
---
