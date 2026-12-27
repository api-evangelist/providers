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
- group: auth
  href: https://artifacts.apis.io/neptune-networks/security/neptune-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neptune-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realqmarkets.com/neptune
- group: company
  title: ''
  type: Website
  url: https://neptunefi.com
- group: start
  title: ''
  type: Login
  url: https://realqmarkets.com/member-login
- group: operate
  title: ''
  type: Support
  url: https://realqmarkets.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tpicap.com/tpicap/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tpicap.com/tpicap/privacy-notice
created: '2026-07-17'
description: Neptune Networks operates Neptune, an institutional fixed-income pre-trade data platform that delivers real-time dealer axes and bond inventory directly into buy-side workflows. Aggregating structured data from 34 global banks, the network surfaces roughly 110k bonds per day at around $2.2T daily gross notional across 33 currencies, helping asset managers identify liquidity opportunities before they trade. Originally an independent, bank-owned utility backed by Anthemis, Neptune is now operated as RealQ, the data-solutions arm of Liquidnet Fixed Income (part of TP ICAP Group). Connectivity is institutional and permissioned - a browser web app, OMS/EMS integrations, FIX, a REST API, FTP/SSH drop copy, and AWS cloud data transfer - with no public developer portal, published OpenAPI, or open SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neptune-networks.png
layout: provider
modified: '2026-07-20'
name: Neptune Networks
nav: Providers
network: true
overview: 'Neptune Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fixed Income, Capital Markets, Fintech, and Market Data.


  Neptune Networks'' developer surface includes support and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neptune-networks/neptune-networks-2026-08-07T184858.png
security:
- kind: domain-security
  name: Neptune Networks Domain Security
  slug: neptune-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neptune-networks
tags:
- Company
- Fixed Income
- Capital Markets
- Fintech
- Market Data
- Pre-Trade
- Bonds
- Liquidity
website: https://realqmarkets.com/neptune
---
