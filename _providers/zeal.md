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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.zeal.app/blog/
- group: company
  title: ''
  type: Website
  url: https://www.zeal.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zeal.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zealwallet
- group: auth
  href: https://artifacts.apis.io/zeal/security/zeal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeal-domain-security.yml
created: '2026-07-17'
description: Zeal is a self-custodial onchain crypto wallet built for everyday life, pairing a non-custodial multi-chain wallet with real-world spending through a Gnosis Pay Visa debit card. Users hold USD and EUR stablecoins, earn yield via DeFi protocols such as Sky and Aave, and spend in 150+ countries with cashback, all while retaining full control of their own keys. Security features include Safety Checks, a Privacy Shield, biometric authentication, real-time transaction alerts and card freeze. Surfaced as a portfolio company of Northzone and added to the API Evangelist network for enrichment; as of this pass Zeal publishes a consumer product and help documentation but no public API, SDK, OpenAPI specification, or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeal.png
layout: provider
modified: '2026-10-06'
name: Zeal
nav: Providers
network: true
overview: 'Zeal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infra Devtools, Cryptocurrency, Wallets, and DeFi.


  Zeal''s developer surface includes engineering blog, documentation, and 3 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 7.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.3
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeal/zeal-2026-09-02T171501.png
security:
- kind: domain-security
  name: Zeal Domain Security
  slug: zeal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zeal
tags:
- Company
- Infra Devtools
- Cryptocurrency
- Wallets
- DeFi
- Payments
- Web3
- Stablecoins
website: https://www.zeal.app
---
