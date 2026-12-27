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
  url: https://www.huimei.com
- group: company
  title: ''
  type: About
  url: https://www.huimei.com/aboutUs
- group: auth
  href: https://artifacts.apis.io/huimei/security/huimei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huimei-domain-security.yml
created: '2026-07-17'
description: Huimei Technology (惠每科技) is a Chinese medical artificial intelligence company whose core hospital-facing platform, Dr.Mayson, delivers clinical decision support systems (CDSS) built on a curated medical knowledge base. Its product suite spans specialty CDSS, single-disease quality management and reporting, medical-record quality control, DRG/DIP insurance cost control, and VTE intelligent prevention, helping hospitals raise clinical quality and safety. Huimei is a portfolio company of Qiming Venture Partners. This profile was surfaced through the VC portfolio graph and enriched by the API Evangelist pipeline; the company publishes no public developer API program at this time.
image: https://www.huimei.com/images/seo_banner.png
layout: provider
modified: '2026-07-19'
name: huimei
nav: Providers
network: true
overview: huimei is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical AI, Clinical Decision Support, and CDSS.
random_paper: 1
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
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
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huimei/huimei-2026-07-25T221632.png
security:
- kind: domain-security
  name: huimei Domain Security
  slug: huimei-domain-security
  summary_line: TLSv1.2
slug: huimei
tags:
- Company
- Healthcare
- Medical AI
- Clinical Decision Support
- CDSS
- Artificial Intelligence
- Health IT
- China
website: https://www.huimei.com
---
