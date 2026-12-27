---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://clutchprep.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.pearson.com/channels?CEP=Clutch_SEO — a different registrable domain (clutchprep.com -> pearson.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/clutch-learning/security/clutch-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clutch-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clutchprep.com
created: '2026-07-17'
description: Clutch Learning (Clutch Prep) was a Miami-based education-technology startup founded in 2011 that helped more than two million college students learn through thousands of short-form, topic-based video tutorials and practice problems across subjects such as chemistry, physics, biology, accounting, and calculus. Backed by 500 Global (500 Startups), the company was acquired by Pearson in 2022 and folded into the Pearson+ study platform, where the offering now lives as Pearson Channels. The standalone clutchprep.com product is no longer independently operated. The domain 301-redirects to pearson.com/channels, and the company exposes no independent developer portal, public API, SDKs, or event surface. This profile is retained in the API Evangelist network as an acquired-company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clutch-learning.png
layout: provider
modified: '2026-07-18'
name: Clutch Learning
nav: Providers
network: true
overview: Clutch Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Test Prep, and Video Courses.
random_paper: 16
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clutch-learning/clutch-learning-2026-07-25T205747.png
security:
- kind: domain-security
  name: Clutch Learning Domain Security
  slug: clutch-learning-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clutch-learning
tags:
- Company
- Education
- EdTech
- Test Prep
- Video Courses
- Higher Education
- Acquired
website: https://clutchprep.com
---
