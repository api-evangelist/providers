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
- group: auth
  href: https://artifacts.apis.io/cartwheel-care/security/cartwheel-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartwheel-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cartwheel.org/
- group: start
  title: ''
  type: Login
  url: https://app.cartwheel.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.google.com/document/d/1l5gOrq96EgB_h1USO1nULtEYDi0Zvj8SnhP2ieI9VHQ/edit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/d/1dpH5f_QRildgG1Kg8faBJGfGyltOuZo-iIJSe9UWAdg/edit
- group: company
  title: ''
  type: Careers
  url: https://jobs.gem.com/cartwheel-1
created: '2026-07-17'
description: Cartwheel (Cartwheel Care) is a school-based youth mental health provider that partners with K-12 school districts to deliver rapid-access, evidence-based therapy and psychiatric care to students. Through licensed clinicians it offers individual and group therapy, medication management, and parent guidance, with Care Coordinators contacting families within 24 hours of a school referral and initial appointments typically available within 7-10 days; a course of care generally lasts two to six months. The company is backed by General Catalyst and operates across 25+ school districts in multiple states. Cartwheel publishes no public API or developer surface; its software footprint is a school- and family-facing web application at app.cartwheel.org, hosted on the HIPAA-compliant Aptible platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cartwheel-care.png
layout: provider
modified: '2026-07-18'
name: Cartwheel Care
nav: Providers
network: true
overview: Cartwheel Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Behavioral Health, and Telehealth.
random_paper: 15
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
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
screenshot: https://apis.io/screenshots/cartwheel-care/cartwheel-care-2026-07-25T204703.png
security:
- kind: domain-security
  name: Cartwheel Care Domain Security
  slug: cartwheel-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cartwheel-care
tags:
- Company
- Healthcare
- Mental Health
- Behavioral Health
- Telehealth
- Youth
- Education
website: https://www.cartwheel.org/
---
