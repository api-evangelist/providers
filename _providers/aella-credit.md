---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Aella's Fintech-as-a-Service API gateway for businesses, exposing wallet-as-a- service, KYC/identity verification (BVN, NIN), bank-account lookup and validation, sub-accounts/pooling, and direct-debit
  name: Aella Merchant API
  slug: aella-merchant-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://aellaapp.com/blog
- group: company
  title: ''
  type: Website
  url: https://aellaapp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aellaapp.com/fintech-as-a-service
- group: start
  title: ''
  type: SignUp
  url: https://merchant.aellaapp.com/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aellacredit
- group: auth
  href: https://artifacts.apis.io/aella-credit/security/aella-credit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aella-credit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aella-credit/llms/aella-credit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aella-credit-llms.txt
created: '2026-07-17'
description: Aella (Aella Credit) is a technology-driven microfinance bank licensed by the Central Bank of Nigeria (CBN), building consumer and business financial infrastructure across Africa. Its consumer app offers savings, low-interest and same-day loans, bill payments, and high-yield savings accounts, while its Fintech-as-a-Service platform exposes that infrastructure to businesses through a developer-facing API gateway. Published API capabilities include wallet-as-a- service (create and manage digital wallets with real-time balances and full ledger support), KYC/identity verification via BVN and NIN, bank-account lookup and validation, sub-accounts and pooled fund structures for platforms and marketplaces, and direct-debit recurring collections. A live Aella Merchant API is hosted at api.aellaapp.com and a merchant dashboard at merchant.aellaapp.com, though the provider does not yet publish a public developer portal, OpenAPI definition, or SDKs. This profile was seeded as a portfolio
  company of 500 Global and enriched by the API Evangelist pipeline.
image: https://static.aellaapp.com/user_image/OPTIONB.png
layout: provider
modified: '2026-10-06'
name: Aella Credit
nav: Providers
network: true
overview: 'Aella Credit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Microfinance, and Payments.


  Aella Credit''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aella-credit/aella-credit-2026-07-25T181715.png
security:
- kind: domain-security
  name: Aella Credit Domain Security
  slug: aella-credit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: aella-credit
tags:
- Company
- Fintech
- Banking
- Microfinance
- Payments
- Lending
- Digital Wallet
- KYC
- Identity Verification
- Direct Debit
- Nigeria
- Africa
- Fintech as a Service
website: https://aellaapp.com
---
