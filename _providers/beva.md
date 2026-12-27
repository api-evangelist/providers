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
- description: The 芝兰玉树版权内容开放平台 (ProKids / Beva Copyright Content Open Platform) exposes online-application content-access APIs (在线应用接入) that deliver beva's licensed children's audio and video catalog to partner mob
  name: ProKids Copyright Content Open Platform
  slug: prokids-copyright-content-open-platform
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/beva/security/beva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beva-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.beva.com/
- group: operate
  title: ''
  type: Support
  url: https://open.beva.com/index.php?r=question-answer%2Fchapter1
- group: company
  title: ''
  type: Website
  url: https://beva.com
created: '2026-07-17'
description: beva (贝瓦网), operated by ProKids Technology Corp / 芝兰玉树（北京）科技股份有限公司, is a Chinese IP-and-technology driven family education and entertainment company. Its flagship original IP is the little beaver "Beva" (贝瓦) and the "Beva Children's Songs" (贝瓦儿歌) brand, spanning children's music, animation, literature and interactive entertainment, distributed across web, mobile, OTT, IPTV and television channels. Through its ProKids Copyright Content Open Platform (open.beva.com) beva offers online-application and offline content-access APIs that let third-party mobile apps and smart hardware — story machines, smart speakers and kids' robots such as MiTu, Rokid and the Doraemon story machine — embed licensed children's audio and video content. Backed by Qiming Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beva.png
layout: provider
modified: '2026-07-18'
name: beva
nav: Providers
network: true
overview: 'beva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Children, Education, Entertainment, and Media.


  beva''s developer surface includes support and 3 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 3
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beva/beva-2026-07-25T202819.png
security:
- kind: domain-security
  name: beva Domain Security
  slug: beva-domain-security
  summary_line: TLSv1.2 · HSTS
slug: beva
tags:
- Company
- Children
- Education
- Entertainment
- Media
- Content
- Kids Audio Video
- IP Licensing
- Open Platform
- China
website: https://beva.com
---
