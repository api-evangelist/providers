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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/naver-z/security/naver-z-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naver-z-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naverz-corp.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.zepeto.me/
- group: build
  href: https://artifacts.apis.io/naver-z/packages/naver-z-packages.yml
  title: ''
  type: Packages
  url: packages/naver-z-packages.yml
- group: build
  href: https://artifacts.apis.io/naver-z/packages/naver-z-packages.yml
  title: ''
  type: SDKs
  url: packages/naver-z-packages.yml
- group: build
  href: https://artifacts.apis.io/naver-z/cli/naver-z-cli.yml
  title: ''
  type: CLI
  url: cli/naver-z-cli.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zep.us/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zep.us/zep-script/zep-script-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zep.us/zep-script/zep-script-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://zep.us/pricing
created: '2026-07-17'
description: 'NAVER Z Corporation is the South Korean metaverse subsidiary of NAVER, headquartered in Seongnam, Gyeonggi Province, with additional offices in Los Angeles and Tokyo. The company builds immersive digital experiences spanning ZEPETO, its avatar-based metaverse and social app launched in 2018; ZEP, a spatial collaboration and virtual-space platform launched in 2022; and Sticker.ly, a sticker creation and sharing app launched in 2019. NAVER Z''s public developer surface is ZEP Script: a first-party JavaScript SDK, CLI, and build toolchain (published on npm under the official @zep.us scope) that creators use to build in-space apps and mini-games, documented in the ZEP Guidebook at docs.zep.us with a dedicated ZEP Script API reference. NAVER Z publishes no REST/OpenAPI web API or OAuth program; ZEPETO Studio remains a Unity-based content-creation tool rather than an API surface.'
image: https://naverz-corp.com/img/pc/img_og.png
layout: provider
modified: '2026-07-20'
name: NAVER Z
nav: Providers
network: true
overview: 'NAVER Z is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Metaverse, Avatars, and Social.


  NAVER Z''s developer surface includes CLI, documentation, API reference, getting-started guide, pricing, and 5 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 16.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naver-z/naver-z-2026-08-07T184728.png
security:
- kind: domain-security
  name: NAVER Z Domain Security
  slug: naver-z-domain-security
  summary_line: TLSv1.3 · DMARC
slug: naver-z
tags:
- Company
- Consumer
- Metaverse
- Avatars
- Social
- Gaming
- Mobile
- Developer Tools
- SDK
- Scripting
website: https://naverz-corp.com/
---
