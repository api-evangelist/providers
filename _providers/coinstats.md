---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Crypto Tracker
  name: CoinStats
  slug: coinstats
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/coinstats/plans/coinstats-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinstats-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.postman.com/security/vulnerability-reporting/
- group: agent
  href: https://artifacts.apis.io/coinstats/llms/coinstats-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinstats-llms.txt
- group: auth
  href: https://artifacts.apis.io/coinstats/well-known/coinstats-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinstats-help-security.txt
- group: agent
  href: https://artifacts.apis.io/coinstats/well-known/coinstats-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinstats-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinstats/hosts/coinstats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinstats-hosts.yml
- group: build
  href: https://artifacts.apis.io/coinstats/integrations/coinstats-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coinstats-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coinstats/vendors/coinstats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinstats-vendors.yml
- group: build
  href: https://artifacts.apis.io/coinstats/packages/coinstats-packages.yml
  title: ''
  type: SDKs
  url: packages/coinstats-packages.yml
- group: build
  href: https://artifacts.apis.io/coinstats/packages/coinstats-packages.yml
  title: ''
  type: Packages
  url: packages/coinstats-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://coinstats.app/connect/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinstats.app/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.coinstats.app/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinstats.app/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://coinstats.app/news/
- group: start
  title: ''
  type: GettingStarted
  url: http://help.coinstats.app/en/collections/763377-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.coinstats.app/
- group: auth
  href: https://artifacts.apis.io/coinstats/security/coinstats-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinstats-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinstats/security/coinstats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinstats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinstats.app
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://coinstats.app/blog/feed/
coverage:
  checked: '2026-12-11'
  detail: API documentation provides only HTML pages and markdown index; no OpenAPI/Swagger JSON/YAML found.
  evidence:
  - status: 200
    url: https://coinstats.app/api-docs/
  - status: 200
    url: https://openapi.coinstats.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: CoinStats is a comprehensive cryptocurrency portfolio tracker that aggregates data from exchanges, wallets, and DeFi platforms. It provides real‑time price updates, portfolio performance analytics, and tools for tracking NFTs, staking, and earnings across over 120 blockchains. Users can connect multiple accounts, view profit‑loss calculations, and access a suite of calculators for crypto profits, impermanent loss, and more, all via a unified dashboard and public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinstats.png
layout: provider
modified: '2026-05-28'
name: CoinStats
nav: Providers
network: true
overview: 'CoinStats is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Public APIs, Crypto Tracker, API, and DeFi.


  CoinStats'' developer surface includes support, getting-started guide, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: CoinStats Plans Pricing
  plan_count: 2
  slug: coinstats-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.6
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinstats/coinstats-2026-06-20T174742.png
security:
- kind: domain-security
  name: CoinStats Domain Security
  slug: coinstats-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CoinStats Vulnerability Disclosure
  slug: coinstats-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: coinstats
tags:
- Cryptocurrency
- Public APIs
- Crypto Tracker
- API
- DeFi
- NFT
- Exchange Integration - Cryptocurrency - Public APIs
website: https://coinstats.app
---
