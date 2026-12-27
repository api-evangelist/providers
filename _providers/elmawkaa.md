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
  href: https://artifacts.apis.io/elmawkaa/security/elmawkaa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elmawkaa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elmawkaa.com
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/elmawkaa-%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/elmawkaa/
created: '2026-07-17'
description: Elmawkaa (الموقع) is an Egyptian B2B online marketplace that digitizes construction-materials procurement. Founded in Cairo in 2017 by Ebrahem Anwar, Mahmoud Habib, and Mohamed Thabet, the platform lets construction companies request and compare competitive supplier quotations for materials such as cement, steel, and gypsum board, using proprietary matching algorithms to replace slow, manual bidding with a documented, automated process. A 500 Startups (500 Global) accelerator graduate that raised a seed round led by Flat6Labs with Oqal and other regional backers, Elmawkaa was fully acquired by Saudi PropTech / real-estate-appraisal platform Ayen in a seven-figure deal in October 2024, with its marketplace folded into Ayen's services. Elmawkaa publishes no public developer API, SDKs, or documentation, and its standalone domain (elmawkaa.com) no longer resolves following the acquisition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elmawkaa.png
layout: provider
modified: '2026-07-19'
name: Elmawkaa
nav: Providers
network: true
overview: Elmawkaa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Building Materials, Marketplace, and Procurement.
random_paper: 35
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elmawkaa Domain Security
  slug: elmawkaa-domain-security
  summary_line: no transport/DNS hardening detected
slug: elmawkaa
tags:
- Company
- Construction
- Building Materials
- Marketplace
- Procurement
- B2B
- PropTech
- Egypt
website: https://elmawkaa.com
---
