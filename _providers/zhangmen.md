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
  url: https://www.zhangmen.com/news
- group: company
  title: ''
  type: Website
  url: https://www.zhangmen.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zhangmen.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zhangmen.com
- group: auth
  href: https://artifacts.apis.io/zhangmen/security/zhangmen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zhangmen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zhangmen/llms/zhangmen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zhangmen-llms.txt
created: '2026-07-17'
description: 'Zhangmen (掌门1对1 / 掌门教育) is a Shanghai-based online education company offering premium one-on-one and small-group tutoring to K-12 students across China. Its platform pairs students with elite instructors and layers on data-driven, intelligent learning analysis: diagnostic assessment, personalized study plans, real-time classroom monitoring, automated learning reports, and parent progress tracking. Beyond core academic tutoring the company runs quality-education modules spanning public speaking, creative art, programming, and comprehensive/mathematical thinking, along with a piano accompaniment-practice product (zmpeilian.com). The business is a direct-to-consumer web and mobile app play delivered in Simplified Chinese; it exposes no public developer API, SDK, or documentation surface. This profile was surfaced as a portfolio company of SoftBank Vision Fund and added to the API Evangelist network for enrichment.'
image: https://www.zhangmen.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Zhangmen
nav: Providers
network: true
overview: 'Zhangmen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Education, Online Tutoring, and K-12.


  Zhangmen''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zhangmen/zhangmen-2026-09-02T171716.png
security:
- kind: domain-security
  name: Zhangmen Domain Security
  slug: zhangmen-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zhangmen
tags:
- Company
- EdTech
- Education
- Online Tutoring
- K-12
- E-Learning
- China
- Consumer
website: https://www.zhangmen.com
---
