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
api_count: 1
apis:
- description: Kyoto Fusioneering technology overview and products.
  name: Technology API
  slug: technology-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kyotofusioneering/hosts/kyotofusioneering-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kyotofusioneering-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kyotofusioneering/security/kyotofusioneering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyotofusioneering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kyotofusioneering.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kyotofusioneering.com/privacy_policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kyotofusioneering.com/terms_of_use/
- group: docs
  title: ''
  type: Documentation
  url: https://kyotofusioneering.com/technology/
- group: docs
  title: ''
  type: APIReference
  url: https://kyotofusioneering.com/technology/
- group: start
  title: ''
  type: GettingStarted
  url: https://kyotofusioneering.com/whitepaper/
- group: company
  title: ''
  type: Blog
  url: https://kyotofusioneering.com/news/
- group: company
  title: ''
  type: Careers
  url: https://kyotofusioneering.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://kyotofusioneering.com/contact/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://kyotofusioneering.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: 京都フュージョニアリング株式会社は、核融合エネルギー発電に不可欠な基盤技術を開発・設計するプラントエンジニアリング企業です。国内外に拠点を持ち、ISO9001:2015認証を取得し、研究開発から製造管理までを一貫して提供しています。持続可能なエネルギーソリューションを通じて、未来のエネルギーインフラを支えることを使命としています。
image: https://kyotofusioneering.com/kfwp/wp-content/uploads/2026/08/01-Home.png
layout: provider
modified: '2026-12-05'
name: 京都フュージョニアリング株式会社
nav: Providers
network: true
overview: '京都フュージョニアリング株式会社 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Engineering, Fusion, Technology, and Japan.


  京都フュージョニアリング株式会社''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 7 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 14.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyotofusioneering/kyotofusioneering-2026-12-08T223710.png
security:
- kind: domain-security
  name: 京都フュージョニアリング株式会社 Domain Security
  slug: kyotofusioneering-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kyotofusioneering
tags:
- Energy
- Engineering
- Fusion
- Technology
- Japan
website: https://kyotofusioneering.com
---
