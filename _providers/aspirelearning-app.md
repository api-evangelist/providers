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
api_count: 1
apis:
- description: ASPIRE app is a unique way to develop, digitalize and add dynamics to individual students or classrooms.
  name: Aspire Learning API
  slug: aspire-learning-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/aspirelearning-app/security/aspirelearning-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aspirelearning-app-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/aspirelearning-app/hosts/aspirelearning-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aspirelearning-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/aspirelearning-app/vendors/aspirelearning-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aspirelearning-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aspirelearning-app/security/aspirelearning-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aspirelearning-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aspirelearning-app/security/aspirelearning-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspirelearning-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aspirelearning.app/
- group: start
  title: ''
  type: Login
  url: https://aspirelearning.app/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aspirelearning.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aspirelearning.app/terms-and-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://aspirelearning.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://aspirelearning.app/support
- group: company
  title: ''
  type: Blog
  url: https://aspirelearning.app/blog
- group: commercial
  href: https://artifacts.apis.io/aspirelearning-app/terms/aspirelearning-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aspirelearning-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aspirelearning-app/privacy/aspirelearning-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aspirelearning-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aspirelearning-app/eligibility/aspirelearning-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aspirelearning-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aspirelearning-app/data-license/aspirelearning-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aspirelearning-app-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Developer docs at https://api.aspirelearning.app/docs redirect to a sign‑in page, requiring authentication to view the API reference.
  evidence:
  - status: 307
    url: https://api.aspirelearning.app/docs
  reason: auth-required
  state: gated
created: '2026-11-01'
description: Aspire Learning is a SaaS platform that provides personalized, affordable digital learning experiences for students and classrooms. Leveraging technology, community, and traditional education, Aspire aims to increase social mobility through education by offering systematic, customizable courses and tools for both individual learners and institutions.
image: https://aspirelearning.app/images/home-og-image.png
layout: provider
modified: '2026-11-01'
name: Aspire Learning
nav: Providers
network: true
overview: 'Aspire Learning is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Learning, Software-as-a-Service, Platform, and Students.


  Aspire Learning''s developer surface includes pricing, support, engineering blog, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aspirelearning-app/aspirelearning-app-2026-12-08T193024.png
security:
- kind: authentication
  name: Aspire Learning Authentication
  slug: aspirelearning-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aspire Learning Domain Security
  slug: aspirelearning-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Aspire Learning Vulnerability Disclosure
  slug: aspirelearning-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: aspirelearning-app
tags:
- Education
- Learning
- Software-as-a-Service
- Platform
- Students
website: https://aspirelearning.app/
---
