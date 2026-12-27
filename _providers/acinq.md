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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HTTP API of phoenixd, ACINQ's self-custodial Lightning server daemon. 27 documented endpoints covering Bolt11 invoices, Bolt12 offers, Lightning addresses, on-chain sends and swap-in, payment hist
  name: phoenixd HTTP API
  slug: phoenixd-http-api
- description: The JSON/HTTP API of eclair, ACINQ's Scala implementation of the Lightning Network. 56 documented methods grouped into node info, connections, channel open/close/splice/RBF, peers, network graph queri
  name: Eclair JSON API
  slug: eclair-json-api
artifact_total: 9
asyncapis:
- description: ''
  name: Acinq Phoenixd Webhooks
  slug: acinq-phoenixd-webhooks
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/ACINQ/phoenixd/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/acinq/security/acinq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acinq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acinq.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://phoenix.acinq.co/server
- group: docs
  title: ''
  type: Documentation
  url: https://acinq.github.io/eclair/
- group: docs
  title: ''
  type: APIReference
  url: https://phoenix.acinq.co/server/api
- group: start
  title: ''
  type: GettingStarted
  url: https://phoenix.acinq.co/server/get-started
- group: operate
  title: ''
  type: Support
  url: https://phoenix.acinq.co/support
- group: company
  title: ''
  type: Blog
  url: https://acinq.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ACINQ
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phoenix.acinq.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phoenix.acinq.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://phoenix.acinq.co/server/auto-liquidity
- group: auth
  title: ''
  type: Security
  url: https://github.com/ACINQ/eclair/blob/master/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/acinq/security/acinq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acinq-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/acinq/changelog/acinq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/acinq-changelog.yml
- group: auth
  href: https://artifacts.apis.io/acinq/authentication/acinq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acinq-authentication.yml
- group: design
  href: https://artifacts.apis.io/acinq/conventions/acinq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acinq-conventions.yml
- group: design
  href: https://artifacts.apis.io/acinq/errors/acinq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acinq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acinq/lifecycle/acinq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acinq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/acinq/conformance/acinq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acinq-conformance.yml
- group: design
  href: https://artifacts.apis.io/acinq/data-model/acinq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acinq-data-model.yml
- group: build
  href: https://artifacts.apis.io/acinq/packages/acinq-packages.yml
  title: ''
  type: Packages
  url: packages/acinq-packages.yml
- group: build
  href: https://artifacts.apis.io/acinq/packages/acinq-packages.yml
  title: ''
  type: SDKs
  url: packages/acinq-packages.yml
- group: build
  href: https://artifacts.apis.io/acinq/cli/acinq-cli.yml
  title: ''
  type: CLI
  url: cli/acinq-cli.yml
- group: start
  href: https://artifacts.apis.io/acinq/sandbox/acinq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/acinq-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/acinq/plans/acinq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acinq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acinq/rate-limits/acinq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acinq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/acinq/asyncapi/acinq-phoenixd-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/acinq-phoenixd-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/acinq/llms/acinq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acinq-llms.txt
- group: commercial
  href: https://artifacts.apis.io/acinq/terms/acinq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acinq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acinq/eligibility/acinq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acinq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acinq/data-license/acinq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acinq-data-license.yml
created: '2026-08-17'
description: ACINQ is a Paris-based Bitcoin technology company and one of the principal implementers of the Lightning Network. It builds and maintains eclair, a Scala Lightning node with a 56-method JSON/HTTP API used for routing and channel management at scale; phoenixd, a self-custodial Lightning server daemon that exposes a 27-endpoint HTTP API plus websocket and HMAC-signed webhooks for merchants and applications; the Phoenix self-custodial mobile wallet; and the Kotlin Multiplatform libraries lightning-kmp, bitcoin-kmp and secp256k1-kmp published to Maven Central. ACINQ also operates its own mainnet and testnet Lightning nodes and acts as a liquidity service provider. Every API is self-hosted software rather than a vendor-hosted SaaS endpoint.
finops:
- has_sources: true
  method: derived
  name: Acinq Finops
  primary_unit: ''
  service_category: ''
  slug: acinq-finops
  template: true
image: https://acinq.co/images/acinq-logo.svg
layout: provider
modified: '2026-08-17'
name: Acinq
nav: Providers
network: true
overview: 'Acinq is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Bitcoin, Lightning Network, and Payments.


  The Acinq catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Acinq''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 26 more developer resources.'
plans:
- name: Acinq Plans Pricing
  plan_count: 0
  slug: acinq-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Acinq Rate Limits
  slug: acinq-rate-limits
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    base: 46.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.66
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 47.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acinq/acinq-2026-09-02T144115.png
security:
- kind: authentication
  name: Acinq Authentication
  slug: acinq-authentication
  summary_line: http · 5 schemes
- kind: domain-security
  name: Acinq Domain Security
  slug: acinq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Acinq Vulnerability Disclosure
  slug: acinq-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: acinq
tags:
- Company
- Blockchain
- Bitcoin
- Lightning Network
- Payments
- Open Source
- Self-Custody
- Node Software
- Cryptocurrency
- Developer Tools
website: https://acinq.co/
---
