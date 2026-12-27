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
  href: https://artifacts.apis.io/instride-health/security/instride-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instride-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instride.health/
- group: company
  title: ''
  type: About
  url: https://instride.health/our-story
- group: company
  title: ''
  type: Careers
  url: https://instride.health/about-us/careers
- group: company
  title: ''
  type: Blog
  url: https://instride.health/resources?tab=Blogs
- group: auth
  title: ''
  type: Compliance
  url: https://instride.health/compliance/hipaa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instride.health/compliance/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instride.health/compliance/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instride-health/
- group: commercial
  href: https://artifacts.apis.io/instride-health/terms/instride-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instride-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instride-health/privacy/instride-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instride-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instride-health/eligibility/instride-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instride-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instride-health/ai-preferences/instride-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instride-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instride-health/data-license/instride-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instride-health-data-license.yml
created: '2026-07-17'
description: InStride Health is a virtual mental health provider delivering specialized, insurance-based treatment for children, teens, and young adults ages 7 to 24 who struggle with anxiety, OCD, panic, phobias, school avoidance, and related disorders. Its structured four-to-eight month program pairs each patient with a coordinated care team of a therapist, a psychiatric prescriber, and an exposure coach, combining evidence-based cognitive behavioral therapy and exposure-and-response prevention delivered over telehealth. The company is backed by General Catalyst and tracked in the API Evangelist network; it operates as a clinical care provider and publishes no public API, developer program, or SDK.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instride-health.png
layout: provider
modified: '2026-07-19'
name: Instride Health
nav: Providers
network: true
overview: 'Instride Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Mental Health, Telehealth, and Pediatrics.


  Instride Health''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instride-health/instride-health-2026-07-25T222620.png
security:
- kind: domain-security
  name: Instride Health Domain Security
  slug: instride-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instride-health
tags:
- Company
- Health
- Mental Health
- Telehealth
- Pediatrics
- Healthcare
- HIPAA
website: https://instride.health/
---
