---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://opalcamera.com/'', ''status'': 301, ''note'': ''declared website redirects to https://op.al/ — a different registrable domain (opalcamera.com -> op.al), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://opalcamera.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://op.al/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://op.al/privacy
- group: auth
  href: https://artifacts.apis.io/opalcamera/security/opalcamera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opalcamera-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/opalcamera/terms/opalcamera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opalcamera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opalcamera/privacy/opalcamera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opalcamera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opalcamera/eligibility/opalcamera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opalcamera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opalcamera/ai-preferences/opalcamera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opalcamera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opalcamera/data-license/opalcamera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opalcamera-data-license.yml
created: '2026-07-17'
description: Opal Electronics is an original hardware company based in California specializing in the design and engineering of premium webcams and creator-focused camera devices. Its products include the Opal C1, a professional-grade webcam built around a large image sensor and DSLR-style optics, and the Opal Tadpole, an ultra-compact clip-on webcam for laptops, paired with the Opal Composer desktop software that adds virtual-camera, scene, and streaming controls. The company is backed by Kindred Ventures. Opal runs a consumer hardware business and does not currently publish a public developer API, SDK, or partner platform; this profile captures its public web presence and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opalcamera.png
layout: provider
modified: '2026-07-20'
name: Opalcamera
nav: Providers
network: true
overview: Opalcamera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Consumer Electronics, Webcam, and Camera.
random_paper: 5
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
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
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opalcamera/opalcamera-2026-08-07T190442.png
security:
- kind: domain-security
  name: Opalcamera Domain Security
  slug: opalcamera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opalcamera
tags:
- Company
- Hardware
- Consumer Electronics
- Webcam
- Camera
- Video
- Streaming
- Creator Tools
website: https://opalcamera.com/
---
