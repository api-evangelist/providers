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
  href: https://artifacts.apis.io/emtethal/security/emtethal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emtethal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emtethal.com.sa
- group: commercial
  title: ''
  type: Pricing
  url: https://emtethal.com.sa/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emtethal.com.sa/privacy
- group: operate
  title: ''
  type: Support
  url: https://emtethal.com.sa/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://emtethal.com.sa/contact-us
- group: other
  title: Emtethal for iOS
  type: MobileApp
  url: https://apps.apple.com/sa/app/emtethal/id6756307905
- group: other
  title: Emtethal for Android
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.emtethal.app
- group: other
  href: https://artifacts.apis.io/emtethal/privacy/emtethal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emtethal-privacy-policy.yml
created: '2026-07-17'
description: Emtethal is a Riyadh, Saudi Arabia based smart compliance and inspection management platform for the food service and hospitality sectors, backed by 500 Global. The platform automates inspection scheduling and distribution, provides custom checklists per facility type, captures photo documentation with automatic timestamps and GPS location, detects and categorizes violations automatically, and pushes real-time alerts for critical issues. It layers analytics and compliance reporting on top of an offline-capable mobile field-inspection app (iOS and Android) and AI-powered camera and sensor monitoring. Emtethal serves both individual food facilities and consulting firms managing multiple client sites, offering a 14-day free trial. There is no public API, developer portal, or documented developer surface at this time; this profile is an API Evangelist company lead maintained for enrichment and monitoring.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emtethal.png
layout: provider
modified: '2026-07-19'
name: Emtethal
nav: Providers
network: true
overview: 'Emtethal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Inspection, Food Service, and Hospitality.


  Emtethal''s developer surface includes pricing, support, signup flow, and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.84
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emtethal/emtethal-2026-07-25T213258.png
security:
- kind: domain-security
  name: Emtethal Domain Security
  slug: emtethal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emtethal
tags:
- Company
- Compliance
- Inspection
- Food Service
- Hospitality
- RegTech
- Saudi Arabia
- Mobile
website: https://emtethal.com.sa
---
