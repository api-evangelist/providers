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
- group: company
  title: ''
  type: Website
  url: https://www.snout.com/
- group: company
  title: ''
  type: Blog
  url: https://www.snout.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.snout.com/pet-owner-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snout.com/platform-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snout.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/snout/security/snout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snout-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/snout/terms/snout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snout/privacy/snout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snout/eligibility/snout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snout/ai-preferences/snout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snout/data-license/snout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snout-data-license.yml
created: '2026-07-17'
description: Snout provides affordable veterinary wellness subscription plans that help pet owners access preventive and routine care without financial stress, while enabling veterinary clinics to increase visit frequency and revenue. Clinics offer monthly membership plans covering unlimited exams and preventative care tailored to each pet's life stage (puppy, adult, senior), and receive upfront payment at the time of service. Snout supports partner practices with dedicated Clinic Success Managers, custom marketing, and staff training, serving 2,500+ providers nationwide. Backed by 500 Global. No public API, developer portal, or developer documentation was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snout.png
layout: provider
modified: '2026-07-21'
name: Snout
nav: Providers
network: true
overview: 'Snout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Pet Care, Wellness Plans, and Subscription.


  Snout''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/snout/snout-2026-09-02T160021.png
security:
- kind: domain-security
  name: Snout Domain Security
  slug: snout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snout
tags:
- Company
- Veterinary
- Pet Care
- Wellness Plans
- Subscription
- Payments
- Healthcare
website: https://www.snout.com/
---
