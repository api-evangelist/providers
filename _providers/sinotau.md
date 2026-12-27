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
  type: BlogRSS
  url: https://www.sinotau.com/feed/
- group: auth
  href: https://artifacts.apis.io/sinotau/security/sinotau-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinotau-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sinotau.com
- group: company
  title: English site
  type: Website
  url: https://www.sinotau.com/en/
created: '2026-07-17'
description: Sinotau (先通医药) is a Chinese pharmaceutical innovator specializing in the research, development, production, clinical application, and academic promotion of radiopharmaceuticals (nuclear medicine). Formally established in 2014, the company focuses on three therapeutic areas — oncology, neurology, and cardiology — and has brought its first innovative product, 欧韦宁 (Florbetaben Fluorine-18 injection for PET brain imaging), to market alongside a pipeline of 10+ products in development. Sinotau operates multiple R&D and production facilities, employs 400+ staff, and holds 80+ authorized patents. It was surfaced as a portfolio company of Qiming Venture Partners. As a corporate radiopharmaceutical manufacturer, Sinotau publishes a corporate marketing website but no public developer platform, API, or technical documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sinotau.png
layout: provider
modified: '2026-10-06'
name: Sinotau
nav: Providers
network: true
overview: Sinotau is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Radiopharmaceuticals, Nuclear Medicine, and Healthcare.
random_paper: 11
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sinotau/sinotau-2026-09-02T155633.png
security:
- kind: domain-security
  name: Sinotau Domain Security
  slug: sinotau-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sinotau
tags:
- Company
- Pharmaceuticals
- Radiopharmaceuticals
- Nuclear Medicine
- Healthcare
- Biotechnology
- Oncology
- China
website: https://sinotau.com
---
