---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: ERC-4337 bundler JSON-RPC endpoint. Accepts User Operations into the mempool, estimates UserOp gas, returns a UserOp and its receipt by hash, and lists supported EntryPoint addresses. One endpoint per
  name: Cometh Connect Bundler API
  slug: cometh-connect-bundler-api
- description: ERC-4337 paymaster JSON-RPC endpoint for transaction sponsorship (pm_sponsorUserOperation, pm_supportedEntryPoints) plus REST routes to read and register the sponsored contract addresses and sponsored
  name: Cometh Connect Paymaster API
  slug: cometh-connect-paymaster-api
- description: Connect backend API used by the Connect 4337 SDK for wallet lifecycle and recovery — wallet init and import, WebAuthn signer creation and address prediction, project parameters, relayed transaction st
  name: Cometh Connect API
  slug: cometh-connect-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/cometh/security/cometh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cometh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cometh.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cometh.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.cometh.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cometh.io/bundler/bundler-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cometh.io/quick-start/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://app.cometh.io/register?product=connect
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cometh-hq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cometh.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.cometh.io/
- group: auth
  title: ''
  type: Compliance
  url: https://security.cometh.io/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Cometh
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comethstudio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@comethio
- group: agent
  href: https://artifacts.apis.io/cometh/llms/cometh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cometh-llms.txt
- group: build
  href: https://artifacts.apis.io/cometh/packages/cometh-packages.yml
  title: ''
  type: Packages
  url: packages/cometh-packages.yml
- group: build
  href: https://artifacts.apis.io/cometh/packages/cometh-packages.yml
  title: ''
  type: SDKs
  url: packages/cometh-packages.yml
- group: auth
  href: https://artifacts.apis.io/cometh/authentication/cometh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cometh-authentication.yml
- group: design
  href: https://artifacts.apis.io/cometh/conventions/cometh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cometh-conventions.yml
- group: design
  href: https://artifacts.apis.io/cometh/conformance/cometh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cometh-conformance.yml
- group: design
  href: https://artifacts.apis.io/cometh/lifecycle/cometh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cometh-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cometh/sandbox/cometh-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cometh-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/cometh/plans/cometh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cometh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cometh/rate-limits/cometh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cometh-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/cometh/compliance/cometh-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cometh-compliance.yml
created: '2026-08-17'
description: Cometh is a French DeFi infrastructure provider building regulated, API-first crypto financial services for European fintechs, asset managers and corporates — custody, staking and yield, digital-asset trading, and payment settlement — on a composable ERC-4337 / Safe smart-account stack inside a MiCA-aligned regulatory perimeter (registered DASP; CASP licence AMF No. A2025-008; ISO 27001:2022). The publicly documented and callable surface today is Cometh Connect, a white-label ERC-4337 smart-wallet SDK with passkey (WebAuthn) signers, ERC-7579 session keys, social recovery and gasless transactions, served by an ERC-4337 Bundler JSON-RPC, a Paymaster JSON-RPC with sponsorship REST routes, and the Connect backend API. Every endpoint is gated at a Kong gateway by a project apikey (query string, front end) or apisecret (header, back end) issued from the app.cometh.io dashboard. The broader "DeFi-as-a-Service" API layer is sales-gated and its documentation is marked coming soon. Cometh
  was acquired by crypto market-data provider Kaiko, announced December 2025.
image: https://framerusercontent.com/images/Q1Csh4cl9JXyPBmGbxE2xtSPpFE.png
layout: provider
modified: '2026-08-17'
name: Cometh
nav: Providers
network: true
overview: 'Cometh is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Account Abstraction, ERC-4337, and Smart Wallet.


  Cometh''s developer surface includes documentation, API reference, getting-started guide, signup flow, YouTube channel, authentication, sandbox, and 18 more developer resources.'
plans:
- name: Cometh Plans Pricing
  plan_count: 0
  slug: cometh-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Cometh Rate Limits
  slug: cometh-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    base: 30.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 78.6
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cometh/cometh-2026-09-02T145130.png
security:
- kind: authentication
  name: Cometh Authentication
  slug: cometh-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cometh Domain Security
  slug: cometh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cometh Trust Center
  slug: cometh-trust-center
  summary_line: ISO/IEC 27001:2022, MiCA / CASP licence, AMF No. A2025-008 (granted December 2025), Registered DASP (Digital Asset Service Provider)
slug: cometh
tags:
- Company
- Blockchain
- Account Abstraction
- ERC-4337
- Smart Wallet
- Paymaster
- Bundler
- Passkeys
- WebAuthn
- Gasless Transactions
- DeFi
- Custody
- Staking
- Payments
- JSON-RPC
- MiCA
- SAFe
- Web3
website: https://www.cometh.io/
---
