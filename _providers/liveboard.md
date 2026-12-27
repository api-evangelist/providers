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
  href: https://artifacts.apis.io/liveboard/security/liveboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liveboard.online
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liveboard.online/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liveboard.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liveboard.online/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.liveboard.online/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.liveboard.online/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.liveboard.online/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.liveboard.online/contact-us
- group: commercial
  href: https://artifacts.apis.io/liveboard/terms/liveboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liveboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liveboard/privacy/liveboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liveboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liveboard/eligibility/liveboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liveboard-eligibility.yml
created: '2026-07-17'
description: LiveBoard is a tutor-management platform that helps tutoring businesses, academies, and independent tutors run their operations end to end. It combines branded virtual classrooms (video calls, screen sharing, an interactive whiteboard, recording, and file sharing) with session scheduling and attendance tracking, tutor/student/parent management, calendar-based billing with online payments, auto-invoicing, payroll, and progress reporting. Liveboard says it serves 200,000+ tutors and companies across 200+ countries, scaling from solo tutors to organizations with thousands of tutors. It is a consumer/SaaS product with no public developer API, SDK, or webhook surface at this time; integrations are teaching-focused (Wacom pen tablets, a LaTeX formula editor, and the Desmos graphing calculator). Surfaced as a 500 Global portfolio company and added to the API Evangelist network.
image: https://www.liveboard.online/images/og-img-home.png
layout: provider
modified: '2026-07-20'
name: Liveboard
nav: Providers
network: true
overview: 'Liveboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Tutoring, and Virtual Classroom.


  Liveboard''s developer surface includes pricing, engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveboard/liveboard-2026-07-25T225354.png
security:
- kind: domain-security
  name: Liveboard Domain Security
  slug: liveboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liveboard
tags:
- Company
- Education
- EdTech
- Tutoring
- Virtual Classroom
- Online Whiteboard
- Scheduling
- Billing
- Software-as-a-Service
website: https://liveboard.online
---
