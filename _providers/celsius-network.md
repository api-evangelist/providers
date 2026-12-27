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
  band: human-only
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
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Celsius Network Agentic Access
  operation_count: 24
  slug: celsius-network-agentic-access
  summary_line: 24 operations · 7 acting
api_count: 1
apis:
- baseURL: https://wallet-api.celsius.network
  baseurl_source: declared
  description: Know-Your-Customer application submission and status.
  name: Celsius Network KYC API
  slug: celsius-network-kyc-api
- baseURL: https://wallet-api.celsius.network
  baseurl_source: declared
  description: Creation and maintenance of partner-owned Celsius users (Segmented Integration).
  name: Celsius Network Users API
  slug: celsius-network-users-api
- baseURL: https://wallet-api.celsius.network
  baseurl_source: declared
  description: Reference data, statistics, terms of use and health.
  name: Celsius Network Utility API
  slug: celsius-network-utility-api
- baseURL: https://wallet-api.celsius.network
  baseurl_source: declared
  description: Balances, accrued interest, transactions, deposits and withdrawals.
  name: Celsius Network Wallet API
  slug: celsius-network-wallet-api
artifact_total: 16
collections:
- collection_type: postman
  name: Celsius API
  slug: postman-celsius-network-partner-api
- collection_type: open
  name: Celsius Partner KYC API
  slug: open-celsius-network-kyc-api
- collection_type: open
  name: Celsius Partner Users API
  slug: open-celsius-network-users-api
- collection_type: open
  name: Celsius Partner Utility API
  slug: open-celsius-network-utility-api
- collection_type: open
  name: Celsius Partner Wallet API
  slug: open-celsius-network-wallet-api
common:
- group: company
  title: ''
  type: Website
  url: https://celsius.network/
- group: docs
  title: Celsius API documentation on Postman
  type: Documentation
  url: https://www.postman.com/labs-celsiusnet-decents/celsius-public/documentation/tsw6j4r/celsius-api
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/4207695/Rzn6v2mZ
- group: build
  title: Celsius Public Postman workspace
  type: Postman
  url: https://www.postman.com/labs-celsiusnet-decents/workspace/celsius-public/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CelsiusNetwork
- group: operate
  title: Celsius distribution support (Stretto)
  type: Support
  url: https://celsiusdistribution.stretto.com/support/solutions
- group: start
  title: Celsius creditor claims portal
  type: Login
  url: https://claimsportal.celsius.network
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://celsius.network/static/privacy-policy.pdf
- group: docs
  href: https://artifacts.apis.io/celsius-network/openapi/_original/celsius-network-partner-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/celsius-network-partner-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/celsius-network/overlays/celsius-network-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/celsius-network-partner-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/celsius-network/packages/celsius-network-packages.yml
  title: ''
  type: Packages
  url: packages/celsius-network-packages.yml
- group: build
  href: https://artifacts.apis.io/celsius-network/packages/celsius-network-packages.yml
  title: celsius-sdk (official JavaScript SDK)
  type: SDKs
  url: packages/celsius-network-packages.yml
- group: auth
  href: https://artifacts.apis.io/celsius-network/authentication/celsius-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/celsius-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/celsius-network/conventions/celsius-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/celsius-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/celsius-network/errors/celsius-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/celsius-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/celsius-network/data-model/celsius-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/celsius-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/celsius-network/conformance/celsius-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celsius-network-conformance.yml
- group: design
  href: https://artifacts.apis.io/celsius-network/lifecycle/celsius-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/celsius-network-lifecycle.yml
- group: operate
  title: Celsius wind-down and platform sunset notice
  type: Deprecation
  url: https://celsius.network/
- group: operate
  href: https://artifacts.apis.io/celsius-network/changelog/celsius-network-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/celsius-network-changelog.yml
- group: start
  href: https://artifacts.apis.io/celsius-network/sandbox/celsius-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/celsius-network-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/celsius-network/well-known/celsius-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/celsius-network-well-known.yml
- group: agent
  href: https://artifacts.apis.io/celsius-network/llms/celsius-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celsius-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/celsius-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/celsius-network/agentic-access/celsius-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/celsius-network-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/celsius-network/security/celsius-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celsius-network-domain-security.yml
- group: other
  title: Celsius Network on Forge Global
  type: SecondaryMarket
  url: https://forgeglobal.com/celsius-network_stock/
- group: other
  href: https://artifacts.apis.io/celsius-network/privacy/celsius-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celsius-network-privacy-policy.yml
created: '2026-08-02'
description: 'Celsius Network LLC was a global cryptocurrency lending, custody and yield platform, founded in 2017, that let retail and institutional customers earn interest on crypto deposits, borrow US dollars and stablecoins against their holdings, and — through the Celsius Partner API — let third-party partners embed that earning power directly into their own applications. The Partner (Wallet) API exposed per-coin balances, accrued interest, transaction history, deposit addresses, withdrawals, KYC verification and utility reference data across three partnership models: Omnibus Integration, Omnibus Treasury, and Segmented Integration, where the partner created and managed a Celsius wallet for each of its own end users. Celsius froze withdrawals on 2022-06-12, filed for Chapter 11 bankruptcy on 2022-07-13, had its plan of reorganization confirmed on 2023-11-09, emerged on 2024-01-31 and shut down its mobile and web applications on 2024-02-29 as part of the wind-down of its business operations.
  The Partner API and the developer portal are retired and their hosts no longer resolve. The reorganized bitcoin-mining business was spun out as Ionic Digital, a separate company that listed on Nasdaq under IOND on 2026-07-28. This profile preserves the API contract as a historical record, derived entirely from first-party artifacts that are still publicly resolvable.'
image: https://celsius.network/_next/static/media/blue_logo.6966df1d.svg
layout: provider
modified: '2026-08-02'
name: Celsius Network
nav: Providers
network: true
overview: 'Celsius Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including KYC API, Users API, Utility API, and 1 more. Tagged areas include Company, Cryptocurrency, Digital Assets, Financial Services, and Lending.


  The Celsius Network catalog on APIs.io includes 1 Spectral governance ruleset.


  Celsius Network''s developer surface includes documentation, API reference, support, authentication, changelog, sandbox, and 22 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Celsius Network API Rules
  rule_count: 69
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 6
  slug: celsius-network-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/celsius-network/celsius-network-2026-08-07T163216.png
security:
- kind: authentication
  name: Celsius Network Authentication
  slug: celsius-network-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Celsius Network Domain Security
  slug: celsius-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Fund a Celsius wallet and track accrued interest
  slug: celsius-network-deposit-and-earn
  url: https://artifacts.apis.io/celsius-network/skills/celsius-network-deposit-and-earn.md
- name: Onboard and KYC-verify a Celsius partner user
  slug: celsius-network-onboard-and-verify-user
  url: https://artifacts.apis.io/celsius-network/skills/celsius-network-onboard-and-verify-user.md
- name: Withdraw from a Celsius wallet and reconcile the transaction
  slug: celsius-network-withdraw-and-reconcile
  url: https://artifacts.apis.io/celsius-network/skills/celsius-network-withdraw-and-reconcile.md
slug: celsius-network
tags:
- Company
- Cryptocurrency
- Digital Assets
- Financial Services
- Lending
- Custody
- Wallets
- Interest
- KYC
- Retired
website: https://celsius.network/
---
