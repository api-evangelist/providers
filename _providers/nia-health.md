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
  url: https://www.niahealth.ai/feed/
- group: auth
  href: https://artifacts.apis.io/nia-health/security/nia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.niahealth.ai/
- group: other
  title: ''
  type: Imprint
  url: https://www.niahealth.ai/imprint/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nia-health/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/eczema-app-nia/id1493690952
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=de.niahealth.niaapp
created: '2026-07-17'
description: Nia Health GmbH is a Berlin-based digital health company and spin-off of Charité Universitätsmedizin Berlin that develops Nia, a mobile medical application supporting people living with atopic dermatitis (neurodermatitis) and other chronic skin conditions. Nia was the first atopic dermatitis app approved as a medical device, helping patients document flare-ups, identify triggers such as stress or fragrances, and manage their therapy day to day. The company builds a patient-engagement platform that turns real-world behavioral and symptom data into insights for patients, physicians, and research partners including pharmaceutical companies such as Sanofi. Nia Health is a consumer- and clinician-facing mobile product; it exposes no public developer API, developer portal, SDK, or machine-readable API surface. This profile was surfaced as a portfolio company of Version One Ventures and enriched from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nia-health.png
layout: provider
modified: '2026-10-06'
name: Nia Health
nav: Providers
network: true
overview: Nia Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Medical Devices, and Dermatology.
random_paper: 27
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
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
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nia-health/nia-health-2026-08-07T185243.png
security:
- kind: domain-security
  name: Nia Health Domain Security
  slug: nia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nia-health
tags:
- Company
- Health
- Digital Health
- Medical Devices
- Dermatology
- Patient Engagement
- Mobile App
- Berlin
website: https://www.niahealth.ai/
---
