---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self-service developer platform for accessing blood glucose data resources from MicroTech Medical's AiDEX continuous glucose monitoring (CGM) devices. Developers register, log in, and are issued API c
  name: AiDEX API Platform
  slug: aidex-api-platform
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/microtechmd/security/microtechmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microtechmd-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aidexapi.microtechmd.com/home
- group: docs
  title: ''
  type: Documentation
  url: https://aidexapi.microtechmd.com/doc/Overview
- group: operate
  title: ''
  type: Support
  url: https://microtechmd.com/support/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://microtechmd.com/support/faq
- group: company
  title: ''
  type: Blog
  url: https://microtechmd.com/about/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://microtechmd.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://microtechmd.com
- group: other
  href: https://artifacts.apis.io/microtechmd/privacy/microtechmd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microtechmd-privacy-policy.yml
created: '2026-07-17'
description: MicroTech Medical (Hangzhou) develops user-friendly diabetes glucose monitoring devices — blood glucose monitoring systems (BGMS), the AiDEX continuous glucose monitoring (CGM) system, the Equil patch insulin pump, a closed-loop artificial pancreas, point-of-care testing (POCT), and LinX. Its AiDEX API Platform (aidexapi.microtechmd.com) is a self-service developer portal that registers developers and issues API credentials for accessing blood glucose data resources from AiDEX CGM devices, with separate global and China regional endpoints. The company was surfaced as a portfolio company of Qiming Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microtechmd.png
layout: provider
modified: '2026-07-20'
name: MicroTech Medical
nav: Providers
network: true
overview: 'MicroTech Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Diabetes, and Glucose Monitoring.


  MicroTech Medical''s developer surface includes documentation, support, engineering blog, and 6 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 12.1
      score: 8.4
      weight: 0.15
    base: 12.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/microtechmd/microtechmd-2026-08-07T172842.png
security:
- kind: authentication
  name: MicroTech Medical Authentication
  slug: microtechmd-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: MicroTech Medical Domain Security
  slug: microtechmd-domain-security
  summary_line: TLSv1.3 · DMARC
slug: microtechmd
tags:
- Company
- Healthcare
- Medical Devices
- Diabetes
- Glucose Monitoring
- Continuous Glucose Monitoring
- Blood Glucose Data
website: https://microtechmd.com
---
