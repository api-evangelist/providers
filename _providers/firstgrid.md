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
  href: https://artifacts.apis.io/firstgrid/security/firstgrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstgrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.firstgrid.cn
created: '2026-07-17'
description: 'The domain firstgrid.cn resolves to Shanghai Shouige Network Technology Co., Ltd. (上海首格网络科技有限公司 / "Shouige Network"), a Chinese software and logistics-services provider focused on the medical-device industry. Its products include the Medical Jiecloud Platform (医捷云), a bidirectional logistics intelligence and supply-chain management system, a public database platform, and third-party warehousing/distribution services for medical-device producers, distributors, and 3PLs, with offices in Shanghai and an R&D center in Hangzhou. The company was surfaced as a portfolio lead of the venture firm qiming and added to the API Evangelist network as a stub. As of this enrichment pass the public site is a Chinese-language corporate marketing site and exposes no public API, developer portal, OpenAPI, SDKs, or documentation surface, so no API artifacts could be harvested. Note: the recorded English name "firstgrid" is the pinyin of 首格 (Shǒugé) and the domain/company identity should be verified
  against the intended qiming portfolio company.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firstgrid.png
layout: provider
modified: '2026-07-19'
name: firstgrid
nav: Providers
network: true
overview: firstgrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Supply Chain, Logistics, and Healthcare.
random_paper: 14
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firstgrid/firstgrid-2026-07-25T214621.png
security:
- kind: domain-security
  name: firstgrid Domain Security
  slug: firstgrid-domain-security
  summary_line: no transport/DNS hardening detected
slug: firstgrid
tags:
- Company
- Medical Devices
- Supply Chain
- Logistics
- Healthcare
- Software
- China
website: https://www.firstgrid.cn
---
