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
- description: Read-only REST API to query platform data, vaults, accounts, and transactions (current and historical) for building UIs, reporting, and reconciliation with middle/back-office systems. Full endpoint an
  name: OpenTrade REST API
  slug: opentrade-rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/opentrade/security/opentrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentrade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opentrade.io/
- group: start
  title: ''
  type: Portal
  url: https://app.open-trade.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opentrade.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opentrade.io/developers/integrations-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opentrade.io/getting-started/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.opentrade.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentrade-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opentrade.io/
- group: start
  title: ''
  type: Login
  url: https://app.open-trade.io
- group: operate
  title: ''
  type: Support
  url: https://www.opentrade.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.opentrade.io/terms-and-conditions/platform-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.opentrade.io/terms-and-conditions/privacy-and-cookie-policies
- group: other
  title: ''
  type: CaseStudies
  url: https://www.opentrade.io/case-studies
- group: agent
  href: https://artifacts.apis.io/opentrade/llms/opentrade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentrade-llms.txt
- group: design
  href: https://artifacts.apis.io/opentrade/lifecycle/opentrade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opentrade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opentrade/conformance/opentrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentrade-conformance.yml
- group: build
  href: https://artifacts.apis.io/opentrade/packages/opentrade-packages.yml
  title: ''
  type: Packages
  url: packages/opentrade-packages.yml
- group: commercial
  href: https://artifacts.apis.io/opentrade/terms/opentrade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opentrade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opentrade/privacy/opentrade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opentrade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opentrade/eligibility/opentrade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opentrade-eligibility.yml
created: '2026-07-17'
description: OpenTrade is an institutional-grade platform for stablecoin lending and yield products, enabling fintechs, neobanks, crypto exchanges, custodians, stablecoin issuers, and treasury managers to offer white-labeled and embedded yield on USDC, USDT, and EURC without off-ramping. The platform pairs a cloud web application and REST/GraphQL APIs with an on-chain blockchain protocol (a fork of Circle Research's Perimeter, built on the ERC-20 and ERC-4626 standards and deployed on Ethereum, Avalanche, and Plume) that issues yield-bearing vault tokens backed by real-world assets such as money market funds, US Treasury bills, corporate bonds, CLOs, and trade finance. OpenTrade combines this technology with a legal and operational framework (bankruptcy-remote SPVs, master lending agreements, and FCA-regulated oversight) so partners can deliver safe, compliant, scalable yield to KYC'd institutions and businesses. OpenTrade is developed by Open Trade Technology Ltd and is backed by Y Combinator.
image: https://framerusercontent.com/assets/MEWZZLzLjqClFoVpnfeN9dKWhO4.png
layout: provider
modified: '2026-07-20'
name: Opentrade
nav: Providers
network: true
overview: 'Opentrade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stablecoins, Yield, Lending, and Treasury Management.


  Opentrade''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, support, and 15 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 28.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 28.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opentrade/opentrade-2026-08-07T190653.png
security:
- kind: domain-security
  name: Opentrade Domain Security
  slug: opentrade-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: opentrade
tags:
- Company
- Stablecoins
- Yield
- Lending
- Treasury Management
- Embedded Finance
- Tokenization
- Real World Assets
- DeFi
- Fintech Infrastructure
- Blockchain
- Fixed Income
website: https://www.opentrade.io/
---
