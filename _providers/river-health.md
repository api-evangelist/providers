---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://helloriver.com/'', ''status'': 301, ''note'': ''declared website redirects to https://river.health/ — a different registrable domain (helloriver.com -> river.health), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://river.health/news/
- group: company
  title: ''
  type: Website
  url: https://helloriver.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://joinmountain.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.helloriver.com/join
- group: start
  title: ''
  type: Login
  url: https://app.helloriver.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helloriver.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helloriver.com/terms-of-service
- group: auth
  href: https://artifacts.apis.io/river-health/security/river-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/river-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/river-health/terms/river-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/river-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/river-health/eligibility/river-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/river-health-eligibility.yml
created: '2026-07-17'
description: River Health is an employer-sponsored virtual-first health plan operated by Mountain (joinmountain.com) that gives employees comprehensive primary and behavioral care at no cost to them. Members get unlimited virtual primary care and in-person doctor visits, behavioral health and therapy, thousands of free medications with home delivery or pharmacy pickup, free preventive care and screenings, after-hours urgent care, no-cost specialty and chronic- condition care, and free lab testing through Quest Diagnostics. Employers from small businesses to the Fortune 500 sponsor the plan; members enroll and manage care through the River Health member app at app.helloriver.com. River Health is a portfolio company of Techstars. No public developer API, documentation, or developer portal has been published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/river-health.png
layout: provider
modified: '2026-10-06'
name: River Health
nav: Providers
network: true
overview: 'River Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Primary Care, and Behavioral Health.


  River Health''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/river-health/river-health-2026-09-02T153920.png
security:
- kind: domain-security
  name: River Health Domain Security
  slug: river-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: river-health
tags:
- Company
- Healthcare
- Telehealth
- Primary Care
- Behavioral Health
- Mental Health
- Employee Benefits
- Digital Health
website: https://helloriver.com/
---
