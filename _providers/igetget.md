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
  url: https://www.igetget.com/news
- group: auth
  href: https://artifacts.apis.io/igetget/security/igetget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igetget-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igetget.com
- group: start
  title: Open Platform (开放平台)
  type: DeveloperPortal
  url: https://open.igetget.com
created: '2026-07-17'
description: igetget is the English name for 得到 (Dedao), a Chinese knowledge-service and lifelong-learning platform operated by Beijing Siwei Zaowu Information Technology Co., Ltd. (北京思维造物信息科技股份有限公司), the company behind Luojisiwei (罗辑思维) founded by Luo Zhenyu. The app sells curated courses, expert lectures, ebooks, and audiobooks across finance, economics, law, management, psychology, and self-improvement, alongside an enterprise edition, a web edition, and the annual "Time's Friend" (时间的朋友) New Year's Eve lecture. It is a consumer content product; enrichment found no public API specification or developer documentation, only an open-platform (开放平台) login surface at open.igetget.com. Backed by Qiming Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/igetget.png
layout: provider
modified: '2026-10-06'
name: igetget
nav: Providers
network: true
overview: 'igetget is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge, Education, E-Learning, and Audiobooks.


  igetget''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 4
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/igetget/igetget-2026-07-25T222056.png
security:
- kind: domain-security
  name: igetget Domain Security
  slug: igetget-domain-security
  summary_line: TLSv1.3 · DMARC
slug: igetget
tags:
- Company
- Knowledge
- Education
- E-Learning
- Audiobooks
- Content
- Mobile App
- China
website: https://igetget.com
---
