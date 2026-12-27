---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/topography/security/topography-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topography-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jointopo.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/topographyhealth
created: '2026-07-17'
description: 'Topography (Topography Health, Inc.) was a full-stack clinical trials platform that empowered community and private-practice physicians to run clinical drug trials in their local communities across North America, reducing the administrative burden of becoming a clinical trialist. Founded in 2020 by Alexander Saint-Amand, Mac Parish, and Andrew Kirchner and based in New York and Los Angeles, the company launched in January 2022 with $27.5M in funding, including a $21.5M Series A led by Bain Capital Ventures and Andreessen Horowitz (a16z). In 2026 Topography Health''s Site Business Unit was acquired by FOMAT Medical Research, and the company''s public site is now a single-page acquisition announcement. Topography was a B2B clinical-research SaaS, not a developer-facing API company: no public developer portal, API documentation, OpenAPI, SDKs, or other machine-readable API surface was ever published, and none exists today.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/topography.png
layout: provider
modified: '2026-07-21'
name: Topography
nav: Providers
network: true
overview: Topography is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Clinical Research, Healthcare, and Life Sciences.
random_paper: 21
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.0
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
screenshot: https://apis.io/screenshots/topography/topography-2026-09-02T163923.png
security:
- kind: domain-security
  name: Topography Domain Security
  slug: topography-domain-security
  summary_line: TLSv1.3 · DMARC
slug: topography
tags:
- Company
- Clinical Trials
- Clinical Research
- Healthcare
- Life Sciences
- Acquired
website: https://www.jointopo.com/
---
