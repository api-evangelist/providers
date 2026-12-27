---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Accept payments globally across 900+ local payment methods including cards, bank transfers, eWallets and cash.
  name: Rapyd Collect API
  slug: rapyd-collect-api
- description: Send mass payouts to bank accounts, cards and wallets in 190+ countries.
  name: Rapyd Disburse API
  slug: rapyd-disburse-api
- description: Create and manage multi-currency eWallets for end users and merchants.
  name: Rapyd Wallet API
  slug: rapyd-wallet-api
- description: Issue physical and virtual prepaid and debit cards.
  name: Rapyd Issuing API
  slug: rapyd-issuing-api
- description: Open multi-currency virtual accounts to receive funds locally in major markets.
  name: Rapyd Global Accounts API
  slug: rapyd-global-accounts-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/rapyd/security/rapyd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapyd-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RapydPayments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rapydpayments
- group: company
  title: ''
  type: Website
  url: https://www.rapyd.net/
- group: commercial
  href: https://artifacts.apis.io/rapyd/plans/rapyd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapyd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rapyd/rate-limits/rapyd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rapyd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rapyd/finops/rapyd-finops.yml
  title: ''
  type: FinOps
  url: finops/rapyd-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.rapyd.net/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.rapyd.net/feed/
created: '2026-05-08'
description: Rapyd is a global Fintech-as-a-Service network offering collect, disburse, hold, and issue capabilities across 100+ countries with local payment methods, cards, and bank transfers.
finops:
- has_sources: true
  method: generated
  name: Rapyd Finops
  primary_unit: ''
  service_category: Fintech
  slug: rapyd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rapyd.png
layout: provider
modified: '2026-05-08'
name: Rapyd
nav: Providers
network: true
overview: 'Rapyd is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Cross-Border, Cards, and Wallets.


  Rapyd''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Rapyd Plans Pricing
  plan_count: 1
  slug: rapyd-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Rapyd Rate Limits
  slug: rapyd-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 8.8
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
screenshot: https://apis.io/screenshots/rapyd/rapyd-2026-06-20T192606.png
security:
- kind: domain-security
  name: Rapyd Domain Security
  slug: rapyd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rapyd
tags:
- Fintech
- Payments
- Cross-Border
- Cards
- Wallets
- Cross-Border Payments
website: https://www.rapyd.net/
---
