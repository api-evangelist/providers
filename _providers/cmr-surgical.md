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
  href: https://artifacts.apis.io/cmr-surgical/security/cmr-surgical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmr-surgical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://us.cmrsurgical.com/
- group: company
  title: News
  type: Blog
  url: https://us.cmrsurgical.com/news
- group: operate
  title: Contact Us
  type: Support
  url: https://us.cmrsurgical.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.cmrsurgical.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.cmrsurgical.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cmr-surgical/terms/cmr-surgical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cmr-surgical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cmr-surgical/privacy/cmr-surgical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cmr-surgical-privacy-policy.yml
created: '2026-07-17'
description: CMR Surgical is a British medical-device company headquartered in Cambridge, UK, founded in 2014 (as Cambridge Medical Robotics). It develops Versius, a small, modular and portable robot-assisted surgical system used across urology, general, gynaecological and thoracic surgery, and Versius Plus, its next-generation platform cleared by the US FDA in December 2025. More than 45,000 patients have been treated globally, making Versius one of the most widely used soft-tissue robotic surgery platforms. CMR reached unicorn status in 2019 and raised a $600M Series D at a $3B valuation in 2021, backed by SoftBank Vision Fund 2, GE Healthcare, ABB Technology Ventures and others. Its digital ecosystem (Versius Connect, Versius Team, Versius Clinical Insights) is a login-gated clinical surface; CMR publishes no public developer API, OpenAPI, SDKs or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cmr-surgical.png
layout: provider
modified: '2026-07-18'
name: CMR Surgical
nav: Providers
network: true
overview: 'CMR Surgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Medical Devices, Surgical Robotics, and Robotics.


  CMR Surgical''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cmr-surgical/cmr-surgical-2026-07-25T205754.png
security:
- kind: domain-security
  name: CMR Surgical Domain Security
  slug: cmr-surgical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cmr-surgical
tags:
- Company
- Health Tech
- Medical Devices
- Surgical Robotics
- Robotics
- Healthcare
- Medical Technology
website: https://us.cmrsurgical.com/
---
