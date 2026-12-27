---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://linen.app'', ''status'': 301, ''note'': ''declared website redirects to https://x.com/GetLinen/status/1719361452186710050 — a different registrable domain (linen.app -> x.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/linen-app/bloqboard-lending-wallet/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/linen-app/bloqboard-lending-wallet/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://linen.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linen-app
- group: build
  title: Bloqboard Lending Wallet
  type: SourceCode
  url: https://github.com/linen-app/bloqboard-lending-wallet
- group: other
  title: ''
  type: X
  url: https://x.com/GetLinen
- group: design
  href: https://artifacts.apis.io/linen-app/lifecycle/linen-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linen-app-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/linen-app/security/linen-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linen-app-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/linen-app/terms/linen-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linen-app-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/linen-app/data-license/linen-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linen-app-data-license.yml
created: '2026-07-17'
description: Linen Wallet, operated by Linen Mobile, Inc., was a mobile self-custody cryptocurrency wallet that used multi-signature protection built on Safe (formerly Gnosis Safe) smart-contract accounts instead of the single seed phrase used by most wallets. It began as a DeFi savings wallet earning yield on stablecoins through Compound, later adding Ethereum staking and Polygon support, and grew out of Bloqboard, a non-custodial digital-asset lending platform built on the Dharma, Compound and MakerDAO protocols. Linen was backed by Polychain, Coinbase Ventures, HashKey and Wyre, and won Aave and Polygon grants. The product is discontinued — since late 2023 every path on linen.app has returned a site-wide redirect to a single X post, and no documentation, developer portal, API or specification was ever published publicly. See lifecycle/linen-app-lifecycle.yml for the probed wind-down evidence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linen-app.png
layout: provider
modified: '2026-07-19'
name: Linen App
nav: Providers
network: true
overview: Linen App is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wallets, Cryptocurrency, Ethereum, and DeFi.
random_paper: 20
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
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
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linen-app/linen-app-2026-07-25T225240.png
security:
- kind: domain-security
  name: Linen App Domain Security
  slug: linen-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linen-app
tags:
- Company
- Wallets
- Cryptocurrency
- Ethereum
- DeFi
- Self-Custody
- Multisig
- Blockchain
- Discontinued
website: https://linen.app
---
