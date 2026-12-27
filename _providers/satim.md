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
- group: company
  title: ''
  type: Blog
  url: https://satim.co/news/
- group: company
  title: ''
  type: Website
  url: https://satim.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satim.co/privacy-policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satim.co/terms-and-conditions.pdf
- group: auth
  href: https://artifacts.apis.io/satim/security/satim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satim-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/satim/terms/satim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/satim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/satim/privacy/satim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/satim/eligibility/satim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/satim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/satim/ai-preferences/satim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/satim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/satim/data-license/satim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/satim-data-license.yml
created: '2026-07-17'
description: SATIM provides AI-powered analysis of Synthetic Aperture Radar (SAR) imagery for intelligence, surveillance, and reconnaissance (ISR) operations. Its OREC analytics engine performs automated object detection and classification on satellite and airborne SAR data (accuracy up to 95%), deployable in cloud, edge, or air-gapped environments and integrable into C2 and C4ISR workflows. OREC-Intelligence adds persistent monitoring with real-time area-of-interest change alerts and activity pattern analysis. Headquartered in Krakow, Poland, with offices in Dover, Delaware and London. Surfaced as a Techstars portfolio company; no public API surface, developer portal, SDKs, or documentation are published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/satim.png
layout: provider
modified: '2026-10-06'
name: SATIM
nav: Providers
network: true
overview: 'SATIM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Intelligence, Geospatial, and Synthetic Aperture Radar.


  SATIM''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/satim/satim-2026-09-02T154427.png
security:
- kind: domain-security
  name: SATIM Domain Security
  slug: satim-domain-security
  summary_line: TLSv1.3 · DMARC
slug: satim
tags:
- Company
- Defense
- Intelligence
- Geospatial
- Synthetic Aperture Radar
- Satellite Imagery
- Artificial Intelligence
- ISR
- Remote Sensing
website: https://satim.co/
---
