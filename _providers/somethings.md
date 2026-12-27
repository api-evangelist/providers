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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/somethings/security/somethings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somethings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.somethings.com
- group: company
  title: ''
  type: Blog
  url: https://www.somethings.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.somethings.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.somethings.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.somethings.com/hipaa
- group: start
  title: ''
  type: SignUp
  url: https://form.typeform.com/to/Fu2Dnmlx
- group: commercial
  href: https://artifacts.apis.io/somethings/terms/somethings-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/somethings-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/somethings/privacy/somethings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/somethings-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/somethings/compliance/somethings-compliance.yml
  title: ''
  type: Attestations
  url: compliance/somethings-compliance.yml
- group: other
  href: https://artifacts.apis.io/somethings/eligibility/somethings-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/somethings-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/somethings/data-license/somethings-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/somethings-data-license.yml
created: '2026-07-17'
description: Somethings is a teen mental health support platform that connects adolescents with Certified Peer Specialist Mentors through a mobile app for iOS and Android. Rather than traditional therapy or AI chatbots, teens can call or chat anytime with trained mentors who have personal lived experience overcoming challenges like anxiety, depression, self-harm, eating disorders, and ADHD, backed by clinical supervision. The service is HIPAA-compliant and sold to health plans, insurers, employers, and directly to parents. Somethings is a venture-backed company in the API Evangelist network; it operates a consumer/clinical mobile product and does not currently publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/somethings.png
layout: provider
modified: '2026-07-21'
name: Somethings
nav: Providers
network: true
overview: 'Somethings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Teen, and Peer Support.


  Somethings'' developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.4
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
screenshot: https://apis.io/screenshots/somethings/somethings-2026-09-02T160155.png
security:
- kind: domain-security
  name: Somethings Domain Security
  slug: somethings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: somethings
tags:
- Company
- Mental Health
- Healthcare
- Teen
- Peer Support
- Wellness
- Telehealth
- HIPAA
website: https://www.somethings.com
---
