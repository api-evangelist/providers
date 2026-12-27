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
  href: https://artifacts.apis.io/amber-box/security/amber-box-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amber-box-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amberbox.com/
- group: company
  title: ''
  type: About
  url: https://amberbox.com/about/company
- group: company
  title: ''
  type: Blog
  url: https://amberbox.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://amberbox.com/about/pricing
- group: operate
  title: ''
  type: Support
  url: https://amberbox.com/about/locations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amberbox.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amberbox.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/amber-box/terms/amber-box-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amber-box-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amber-box/privacy/amber-box-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amber-box-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amber-box/eligibility/amber-box-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amber-box-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amber-box/data-license/amber-box-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amber-box-data-license.yml
created: '2026-07-17'
description: AmberBox is an indoor gunshot detection company (San Francisco, CA) that builds sensor hardware and a response platform for schools, offices, and public buildings. Its patented tri-factor detection algorithm combines percussion, audio, and infrared signatures to identify a firearm discharge with a near-zero false-alarm rate, then automatically notifies on-site security and law enforcement to cut emergency response time by an average of five minutes. AmberBox integrates with existing physical-security estates (access control, IP video/VMS, PSIM, mass-notification, and fire-alarm-style life-safety systems) via closed-contact relay switches and TCP/IP relay input modules rather than a public developer API. Surfaced as an Uncork Capital portfolio company and added to the API Evangelist network for enrichment; the company publishes no public REST/GraphQL API, developer portal, or SDKs at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amber-box.png
layout: provider
modified: '2026-07-17'
name: Amber Box
nav: Providers
network: true
overview: 'Amber Box is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical Security, Gunshot Detection, Life Safety, and IoT.


  Amber Box''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amber-box/amber-box-2026-07-25T200018.png
security:
- kind: domain-security
  name: Amber Box Domain Security
  slug: amber-box-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amber-box
tags:
- Company
- Physical Security
- Gunshot Detection
- Life Safety
- IoT
- Sensors
- Public Safety
website: https://amberbox.com/
---
