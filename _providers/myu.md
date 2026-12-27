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
  href: https://artifacts.apis.io/myu/security/myu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myu.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myu.co/terms
- group: start
  title: ''
  type: Login
  url: https://app.myu.co/en/login
- group: operate
  title: ''
  type: Support
  url: https://myu.co/contact
- group: commercial
  href: https://artifacts.apis.io/myu/terms/myu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myu/eligibility/myu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myu-eligibility.yml
created: '2026-07-17'
description: Myu (MyU Interactive Learning) is an education-technology company offering an integrated learning management system (LMS) and school management platform that unifies class delivery, a student information system (SIS), grading and academic reporting, attendance and compliance tracking, and parent/teacher communication in a single interface. It serves early-childhood centers, K-12 schools, higher-education institutions, training institutes, and individual teachers across 1,000+ institutions worldwide, with a notable presence in the GCC region. Myu is delivered as web and mobile (iOS/Android) applications and, as of this profiling, exposes no public developer API, SDK, or documentation surface. Surfaced as a 500 Global portfolio company and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myu.png
layout: provider
modified: '2026-07-20'
name: Myu
nav: Providers
network: true
overview: 'Myu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, LMS, and Student Information System.


  Myu''s developer surface includes support and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myu/myu-2026-08-07T184550.png
security:
- kind: domain-security
  name: Myu Domain Security
  slug: myu-domain-security
  summary_line: TLSv1.3 · HSTS
slug: myu
tags:
- Company
- Education
- EdTech
- LMS
- Student Information System
- K-12
- Higher Education
- Software-as-a-Service
website: https://myu.co
---
