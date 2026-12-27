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
- description: Studyplus API provides access to study data and learning management features, available after application review.
  name: Studyplus API
  slug: studyplus-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/studyplus/hosts/studyplus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/studyplus-hosts.yml
- group: auth
  href: https://artifacts.apis.io/studyplus/security/studyplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studyplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.studyplus.org
coverage:
  checked: '2026-12-22'
  detail: API access requires application review and approval before use.
  evidence:
  - status: 200
    url: https://form.run/@studyplusapi
  reason: auth-required
  state: gated
created: '2026-12-22'
description: StudyPlus is an educational services provider based in India, offering tutoring and test preparation for school and competitive exams such as SSC, HSC, and JEE. The website lists courses for grades 8‑12, science and commerce streams, as well as career guidance and pricing tables. Contact information includes an email (studyplus.lalbaug@gmail.com) and a phone number (+91 93267 31812). The organization maintains social media profiles on Facebook, Instagram, LinkedIn, and YouTube.
layout: provider
modified: '2026-12-22'
name: StudyPlus
nav: Providers
network: true
overview: StudyPlus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Tutoring, Test Prep, India, and E-Learning.
random_paper: 21
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StudyPlus Domain Security
  slug: studyplus-domain-security
  summary_line: TLSv1.3
slug: studyplus
tags:
- Education
- Tutoring
- Test Prep
- India
- E-Learning
website: https://www.studyplus.org
---
