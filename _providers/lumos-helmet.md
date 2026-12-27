---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://lumoshelmet.co/'', ''status'': 301, ''note'': ''declared website redirects to https://ridelumos.com/ — a different registrable domain (lumoshelmet.co -> ridelumos.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/lumos-helmet/security/lumos-helmet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumos-helmet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumoshelmet.co/
- group: operate
  title: ''
  type: Support
  url: https://lumoshelmetsupport.zendesk.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridelumos.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ridelumos.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/lumos-helmet/terms/lumos-helmet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumos-helmet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumos-helmet/privacy/lumos-helmet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumos-helmet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumos-helmet/eligibility/lumos-helmet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumos-helmet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lumos-helmet/data-license/lumos-helmet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumos-helmet-data-license.yml
created: '2026-07-17'
description: Lumos (Lumos Helmet) is a consumer hardware company that designs and manufactures smart bike helmets and connected bike lights with integrated safety features such as turn signals, brake lights, and high-visibility LED lighting. Its product line spans commuter, e-bike, and kids' helmets plus standalone smart bike lights, controlled through companion iOS and Android mobile apps. Backed by Techstars, Lumos sells direct-to-consumer through an online store; it does not currently publish a public API, developer platform, or SDK. This profile was enriched by the API Evangelist pipeline, which confirmed no programmatic API surface and captured the company's identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumos-helmet.png
layout: provider
modified: '2026-07-20'
name: Lumos Helmet
nav: Providers
network: true
overview: 'Lumos Helmet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Hardware, Wearables, Cycling, and Bike Safety.


  Lumos Helmet''s developer surface includes support and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/lumos-helmet/lumos-helmet-2026-08-07T171846.png
security:
- kind: domain-security
  name: Lumos Helmet Domain Security
  slug: lumos-helmet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lumos-helmet
tags:
- Company
- Consumer Hardware
- Wearables
- Cycling
- Bike Safety
- Smart Helmets
- IoT
- Mobile App
website: https://lumoshelmet.co/
---
