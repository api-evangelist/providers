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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mercy-bioanalytics/security/mercy-bioanalytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercy-bioanalytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mercybio.com/
- group: operate
  title: ''
  type: Support
  url: https://mercybio.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mercybio.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/mercy-bioanalytics/privacy/mercy-bioanalytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mercy-bioanalytics-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: Mercy BioAnalytics sells a lab-run blood test (the Mercy Halo extracellular-vesicle liquid biopsy), not software — no api/developer/docs/portal/app subdomain of mercybio.com resolves in DNS, no GitHub org exists under mercybio or mercy-bioanalytics, no package is published to npm or PyPI, and every /openapi, /graphql and /.well-known path on mercybio.com is answered by a 169-byte SiteGround `sg-captcha` interstitial (HTTP 202) rather than a document.
  evidence:
  - status: 202
    url: https://mercybio.com/openapi.json
  - status: 202
    url: https://mercybio.com/.well-known/api-catalog
  - status: 202
    url: https://mercybio.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/mercybio
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'Mercy BioAnalytics, Inc. is a Waltham, Massachusetts clinical-stage cancer diagnostics company, founded in 2018, developing extracellular-vesicle (EV) based liquid biopsy tests for the early detection of cancer. Its patented Mercy Halo platform uses biomarker co-localization — the simultaneous detection of multiple cancer-related biomarkers on the surface of individual tumor-derived extracellular vesicles — to read a small volume of serum or plasma with a simple PCR-based readout. The company''s initial programs target ovarian cancer screening in asymptomatic post-menopausal women and lung cancer detection in average and high-risk individuals; the Mercy Halo Ovarian Cancer Screening Test received FDA Breakthrough Device Designation in May 2024. Mercy BioAnalytics raised a $41M Series A in April 2023 led by Novalis LifeSciences and a $59M Series B in September 2025. The product is a laboratory-developed blood test, not software: as of this profile the company publishes no public
  developer program, API, SDK, or machine-readable API contract of any kind.'
layout: provider
modified: '2026-08-25'
name: Mercy BioAnalytics
nav: Providers
network: true
overview: 'Mercy BioAnalytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Diagnostics, and Biotechnology.


  Mercy BioAnalytics'' developer surface includes support and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mercy-bioanalytics/mercy-bioanalytics-2026-09-02T150515.png
security:
- kind: domain-security
  name: Mercy BioAnalytics Domain Security
  slug: mercy-bioanalytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mercy-bioanalytics
tags:
- Company
- Healthcare
- Health
- Diagnostics
- Biotechnology
- Life Sciences
- Cancer Screening
- Liquid Biopsy
- Laboratory
website: https://mercybio.com/
---
