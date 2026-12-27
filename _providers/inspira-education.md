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
api_count: 1
apis:
- description: Provides access to Inspira Education services such as speech, debate, and test preparation programs.
  name: Inspira Education API
  slug: inspira-education-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/inspira-education/hosts/inspira-education-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inspira-education-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.inspira.education/login
- group: auth
  href: https://artifacts.apis.io/inspira-education/security/inspira-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspira-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inspira.education/
- group: docs
  title: ''
  type: Documentation
  url: https://inspira.education/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inspira.education/en/policy-pages/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inspira.education/en/policy-pages/terms-conditions/
- group: company
  title: ''
  type: Blog
  url: https://inspira.education/en/blog/
- group: operate
  title: ''
  type: Contact
  url: https://inspira.education/en/contact/
coverage:
  checked: '2026-12-04'
  detail: Documentation pages are static HTML without downloadable OpenAPI or other machine‑readable contracts.
  evidence:
  - status: 200
    url: https://inspira.education/en/services/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Inspira Education is a private education services provider focused on developing speech, debate, reading, writing, test preparation, and college admissions programs for K‑12 students. Their mission is to raise future leaders by offering comprehensive curricula, personalized coaching, and extracurricular activities that build confidence, critical thinking, and communication skills. The company operates through a network of learning centers and online platforms, delivering tailored instruction and support to help students achieve academic success and personal growth.
image: https://inspira.education/storage/2022/12/Students-Group-1920.png
layout: provider
modified: '2026-12-04'
name: Inspira Education
nav: Providers
network: true
overview: 'Inspira Education is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Speech & Debate, Test Preparation, and College Admissions.


  Inspira Education''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/inspira-education/inspira-education-2026-12-08T220749.png
security:
- kind: domain-security
  name: Inspira Education Domain Security
  slug: inspira-education-domain-security
  summary_line: TLSv1.3 · HSTS
slug: inspira-education
tags:
- Education
- K-12
- Speech & Debate
- Test Preparation
- College Admissions
website: https://inspira.education/
---
