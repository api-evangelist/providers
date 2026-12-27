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
  href: https://artifacts.apis.io/ams-osram/security/ams-osram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ams-osram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ams-osram.com/
- group: operate
  title: ''
  type: Support
  url: https://ams-osram.com/support/product-support
- group: docs
  title: ''
  type: Documentation
  url: https://ams-osram.com/support/download-center
- group: company
  title: ''
  type: Blog
  url: https://ams-osram.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ams-osram.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ams-osram.com/terms-of-use
- group: other
  title: ''
  type: Imprint
  url: https://ams-osram.com/imprint
- group: commercial
  href: https://artifacts.apis.io/ams-osram/terms/ams-osram-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ams-osram-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ams-osram/privacy/ams-osram-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ams-osram-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ams-osram/eligibility/ams-osram-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ams-osram-eligibility.yml
created: '2026-07-17'
description: ams OSRAM (ams-OSRAM AG) is a global leader in innovative optical solutions, designing and manufacturing intelligent sensors, emitters, and light-based semiconductors. Formed from the 2020 combination of ams AG (Austria) and OSRAM (Germany), the company builds LEDs, VCSEL and edge-emitting lasers, CMOS image sensors, ambient light and proximity sensors, direct time-of-flight (dToF) sensors, photodiodes, and LED/VCSEL driver ICs. Its sensing, illumination, and visualization technologies serve automotive and mobility (headlamps, interior lighting, ADAS), industrial automation and robotics, medical and healthcare devices, mobile and wearable devices, computing, and general lighting. Headquartered in Premstaetten, Austria and Munich, Germany, ams OSRAM employs roughly 18,500 people across 25 R&D sites and holds over 12,000 patents. This profile was surfaced as a portfolio company of iconiq-capital and enriched from ams OSRAM public web pages; the company exposes product/design support
  and a download center rather than a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ams-osram.png
layout: provider
modified: '2026-07-17'
name: ams OSRAM
nav: Providers
network: true
overview: 'ams OSRAM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Semiconductors, Sensors, and LEDs.


  ams OSRAM''s developer surface includes support, documentation, engineering blog, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ams-osram/ams-osram-2026-07-25T200144.png
security:
- kind: domain-security
  name: ams OSRAM Domain Security
  slug: ams-osram-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ams-osram
tags:
- Company
- Hardware
- Semiconductors
- Sensors
- LEDs
- Optical
- Photonics
- Lighting
- Automotive
- Industrial
- Medical
- Wearables
- Computing
website: https://ams-osram.com/
---
