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
  type: Website
  url: https://sumutasu.co.jp
- group: company
  title: ''
  type: About
  url: https://sumutasu.co.jp/about
- group: company
  title: ''
  type: Blog
  url: https://sumutasu.co.jp/news
- group: auth
  href: https://artifacts.apis.io/sumutasu/security/sumutasu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumutasu-domain-security.yml
created: '2026-07-17'
description: Sumutasu Inc. (株式会社すむたす) is a Japanese property-technology (proptech) company operating under the mission "a society where people can make ideal housing choices" (住まいの理想的な選択ができる社会に). It runs an instant real-estate buying and selling service for used condominiums in Japan, using data and technology to give homeowners a fast, transparent alternative to the traditional brokerage process, alongside an agent-assisted sales offering. The company is backed by 500 Global. Its public presence is a corporate marketing website (About, Services, Members, News, and Careers) built on the Studio.Design no-code platform; no public developer platform, API, SDK, or documentation surface has been found.
image: https://storage.googleapis.com/production-os-assets/assets/778fe21a-a784-4231-a12e-be19751e0491
layout: provider
modified: '2026-07-21'
name: Sumutasu
nav: Providers
network: true
overview: 'Sumutasu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Japan, and iBuyer.


  Sumutasu''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/sumutasu/sumutasu-2026-09-02T161132.png
security:
- kind: domain-security
  name: Sumutasu Domain Security
  slug: sumutasu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sumutasu
tags:
- Company
- Real Estate
- PropTech
- Japan
- iBuyer
- Housing
- Marketplace
website: https://sumutasu.co.jp
---
