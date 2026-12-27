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
  url: https://corviamedical.com/feed/
- group: auth
  href: https://artifacts.apis.io/corvia/security/corvia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corvia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corviamedical.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corviamedical.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://corviamedical.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://corviamedical.com/newsroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corvia-medical/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/corviamedical
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCWSShg1i_vkPlkbibh94zyw
- group: company
  title: ''
  type: FaceBook
  url: https://www.facebook.com/corviamedical/
- group: other
  href: https://artifacts.apis.io/corvia/privacy/corvia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corvia-privacy-policy.yml
created: '2026-07-17'
description: Corvia Medical, Inc. is a medical device company headquartered in Tewksbury, Massachusetts that develops interventional cardiology solutions for heart failure. Its lead product is the Corvia Atrial Shunt System (IASD), a transcatheter implant indicated for improving quality of life and reducing heart-failure symptoms in patients with elevated left atrial pressures who remain symptomatic despite guideline-directed medical therapy. The company has been backed by General Catalyst since 2009. Corvia Medical publishes no public API, developer portal, or machine-readable interface; its web presence is clinical, patient, and regulatory information only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corvia.png
layout: provider
modified: '2026-10-06'
name: Corvia Medical
nav: Providers
network: true
overview: 'Corvia Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Health, Cardiology, and Heart Failure.


  Corvia Medical''s developer surface includes support, engineering blog, YouTube channel, and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.7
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
screenshot: https://apis.io/screenshots/corvia/corvia-2026-07-25T210449.png
security:
- kind: domain-security
  name: Corvia Medical Domain Security
  slug: corvia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: corvia
tags:
- Company
- Medical Devices
- Health
- Cardiology
- Heart Failure
- Interventional Cardiology
- Medical Technology
website: https://corviamedical.com/
---
