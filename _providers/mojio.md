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
  href: https://artifacts.apis.io/mojio/security/mojio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moj.io
- group: other
  title: ''
  type: Platform
  url: https://moj.io/connected-car-platform/
- group: operate
  title: ''
  type: Support
  url: https://moj.io/support/
- group: company
  title: ''
  type: Blog
  url: https://moj.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moj.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moj.io/privacy/
- group: commercial
  href: https://artifacts.apis.io/mojio/terms/mojio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mojio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mojio/privacy/mojio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mojio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mojio/eligibility/mojio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mojio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mojio/ai-preferences/mojio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mojio-ai-preferences.yml
created: '2026-07-17'
description: Mojio (moj.io) is a connected-car and connected-mobility platform that collects, processes, and monetizes vehicle telematics data at scale for mobile network operators, automotive OEMs, insurers, and fleet/field-service businesses. Its "Mobility Studio" platform exposes REST endpoints for vehicle data, a PUSH API for real-time insights, mobile SDKs, and a vehicle simulator, alongside a white-label consumer app (Motion) and a services ecosystem (Alexa, Google Maps, Bosch, and others). Mojio has processed 15+ billion miles of driving data. As of this pass the API and SDK surface is partner-gated — there is no public developer portal, published OpenAPI specification, or self-serve API documentation. Surfaced as a 500 Global portfolio company and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mojio.png
layout: provider
modified: '2026-07-20'
name: Moj.io
nav: Providers
network: true
overview: 'Moj.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connected Vehicles, Telematics, Mobility, and Automotive.


  Moj.io''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mojio/mojio-2026-08-07T184049.png
security:
- kind: domain-security
  name: Moj.io Domain Security
  slug: mojio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mojio
tags:
- Company
- Connected Vehicles
- Telematics
- Mobility
- Automotive
- Fleet Management
- Vehicle Data
- IoT
website: https://moj.io
---
