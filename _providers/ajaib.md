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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Ajaib Agentic Access
  operation_count: 14
  slug: ajaib-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.ajaib.co.id
  baseurl_source: declared
  description: Retrieve general exchange information.
  name: Ajaib Market Info API
  slug: ajaib-market-info-api
- baseURL: https://api.ajaib.co.id
  baseurl_source: declared
  description: View, place and cancel spot orders and trades.
  name: Ajaib Spot Trading API
  slug: ajaib-spot-trading-api
- baseURL: https://api.ajaib.co.id
  baseurl_source: declared
  description: Check funds and assets held by the exchange client.
  name: Ajaib Wallet API
  slug: ajaib-wallet-api
artifact_total: 14
collections:
- collection_type: open
  name: Ajaib Coin Exchange Market Info API
  slug: open-ajaib-market-info-api
- collection_type: open
  name: Ajaib Coin Exchange Spot Trading API
  slug: open-ajaib-spot-trading-api
- collection_type: open
  name: Ajaib Coin Exchange Wallet API
  slug: open-ajaib-wallet-api
common:
- group: company
  title: ''
  type: Website
  url: https://ajaib.co.id/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ajaib.gitbook.io/coin-exchange
- group: docs
  title: ''
  type: Documentation
  url: https://ajaib.gitbook.io/coin-exchange
- group: docs
  title: ''
  type: APIReference
  url: https://ajaib.gitbook.io/coin-exchange/api-references/market-info
- group: start
  title: ''
  type: GettingStarted
  url: https://ajaib.gitbook.io/coin-exchange/getting-started/authentication
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ajaibid
- group: company
  title: ''
  type: Blog
  url: https://ajaib.co.id/belajar
- group: operate
  title: ''
  type: Support
  url: https://ajaib.co.id/pusat-bantuan
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ajaib.co.id/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ajaib.co.id/legal
- group: auth
  href: https://artifacts.apis.io/ajaib/authentication/ajaib-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ajaib-authentication.yml
- group: design
  href: https://artifacts.apis.io/ajaib/errors/ajaib-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ajaib-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ajaib/conventions/ajaib-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ajaib-conventions.yml
- group: start
  href: https://artifacts.apis.io/ajaib/sandbox/ajaib-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ajaib-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ajaib/lifecycle/ajaib-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ajaib-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ajaib/conformance/ajaib-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ajaib-conformance.yml
- group: design
  href: https://artifacts.apis.io/ajaib/data-model/ajaib-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ajaib-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ajaib/well-known/ajaib-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ajaib-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ajaib/llms/ajaib-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ajaib-llms.txt
- group: agent
  href: https://artifacts.apis.io/ajaib/mcp/ajaib-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ajaib-mcp.yml
- group: build
  href: https://artifacts.apis.io/ajaib/mcp/ajaib-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ajaib-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ajaib/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ajaib/agentic-access/ajaib-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ajaib-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/ajaib/overlays/ajaib-coin-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ajaib-coin-exchange-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ajaib/security/ajaib-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ajaib-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ajaib/security/ajaib-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ajaib-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ajaib/security/ajaib-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ajaib-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/ajaib-stock
- group: commercial
  href: https://artifacts.apis.io/ajaib/terms/ajaib-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ajaib-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ajaib/privacy/ajaib-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ajaib-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ajaib/eligibility/ajaib-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ajaib-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ajaib/data-license/ajaib-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ajaib-data-license.yml
created: '2026-08-06'
description: 'Ajaib is an Indonesian fintech and online brokerage founded in 2018 that gives retail investors access to Indonesian stocks, mutual funds, bonds, US stocks and crypto from a single mobile app. It operates PT Ajaib Sekuritas Asia for equities and Ajaib Kripto for digital assets, and became Southeast Asia''s first investment unicorn in 2021. Its one public developer surface is the Ajaib Coin Exchange API, a REST trading interface for the crypto venue, documented on GitBook and organized into Market Info, Wallet and Spot Trading. Access is not self-service: clients generate an ECDSASHA256 keypair, email the public key to Ajaib, and sign every request with X-API-KEY, X-SIGNATURE and X-TIMESTAMP headers. Ajaib publishes no OpenAPI, no SDKs and no status page.'
image: https://avatars.githubusercontent.com/u/45261753?v=4
layout: provider
modified: '2026-08-06'
name: Ajaib
nav: Providers
network: true
overview: 'Ajaib publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Market Info API, Spot Trading API, and Wallet API. Tagged areas include Company, Financial Services, Investing, Brokerage, and Trading.


  The Ajaib catalog on APIs.io includes 1 Spectral governance ruleset.


  Ajaib''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 25 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Ajaib API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 1
  slug: ajaib-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.92
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 17.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ajaib/ajaib-2026-08-07T161125.png
security:
- kind: authentication
  name: Ajaib Authentication
  slug: ajaib-authentication
  summary_line: apiKey/signed-request · 3 schemes
- kind: domain-security
  name: Ajaib Domain Security
  slug: ajaib-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ajaib Vulnerability Disclosure
  slug: ajaib-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Quote a book in batch and unwind it safely
  slug: ajaib-manage-open-orders
  url: https://artifacts.apis.io/ajaib/skills/ajaib-manage-open-orders.md
- name: Place a spot order and track it to a terminal state
  slug: ajaib-place-and-track-order
  url: https://artifacts.apis.io/ajaib/skills/ajaib-place-and-track-order.md
- name: Sign an Ajaib Coin Exchange request
  slug: ajaib-signed-request
  url: https://artifacts.apis.io/ajaib/skills/ajaib-signed-request.md
slug: ajaib
tags:
- Company
- Financial Services
- Investing
- Brokerage
- Trading
- Cryptocurrency
- Cryptocurrency Exchange
- Stocks
- Mutual Funds
- Fintech
- Indonesia
- Wealth Management
website: https://ajaib.co.id/
---
