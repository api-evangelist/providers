---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: BlogRSS
  url: https://ev3.xyz/rss.xml
- group: company
  title: ''
  type: Website
  url: https://ev3.xyz
- group: other
  title: ''
  type: Portfolio
  url: https://ev3.xyz/portfolio/
- group: other
  title: ''
  type: Research
  url: https://ev3.xyz/research/
- group: other
  title: ''
  type: Fellowship
  url: https://fellowship.ev3.xyz
- group: other
  title: ''
  type: Analytics
  url: https://analytics.ev3.xyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/escape-velocity-ev3
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ev3ventures
- group: auth
  href: https://artifacts.apis.io/ev3/security/ev3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ev3-domain-security.yml
created: '2026-07-17'
description: Escape Velocity (EV3) is an early-stage crypto and web3 venture capital firm based in New York, co-founded by Mahesh Ramakrishnan and Salvador Gala, that backs founders building frontier-technology companies across programmable money, programmable molecules, and programmable intelligence. EV3 writes early-stage checks and concentrates on crypto-enabled and decentralized physical infrastructure (DePIN) businesses spanning advertising and attention, credit and liquidity, machine maps, and energy and bandwidth. Its funds have drawn backing from investors including Multicoin Capital. EV3 is an investment firm rather than a product company and publishes no public API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ev3.png
layout: provider
modified: '2026-10-06'
name: EV3
nav: Providers
network: true
overview: EV3 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Venture Capital, Blockchain, and DePIN.
random_paper: 30
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ev3/ev3-2026-07-25T213704.png
security:
- kind: domain-security
  name: EV3 Domain Security
  slug: ev3-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ev3
tags:
- Company
- Web3
- Venture Capital
- Blockchain
- DePIN
- Investment
- Cryptocurrency
website: https://ev3.xyz
---
