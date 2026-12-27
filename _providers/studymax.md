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
- description: Studymax developer portal providing API documentation and reference.
  name: Studymax API
  slug: studymax-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/studymax/hosts/studymax-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/studymax-hosts.yml
- group: other
  href: https://artifacts.apis.io/studymax/vendors/studymax-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/studymax-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.studymax.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://dev.studymax.ai/
- group: auth
  href: https://artifacts.apis.io/studymax/security/studymax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studymax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.studymax.ai
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.studymax.ai/openapi.json
  - status: 404
    url: https://dev.studymax.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Studymax provides an AI‑powered education platform that helps students and teachers upload study materials, generate personalized tutoring, practice questions, and analytics. The service extracts topics and structures from uploaded notes, slides, or worksheets, then offers explanations, summaries, and targeted practice to improve learning outcomes. For educators, it enables cohort management, progress tracking, and lesson planning through detailed learning analytics. Studymax aims to make personalized, intelligent tutoring accessible at scale across a wide range of subjects.
layout: provider
modified: '2026-12-22'
name: Studymax
nav: Providers
network: true
overview: 'Studymax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Tutoring, Learning Analytics, and Platform.


  Studymax''s developer surface includes documentation and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.4
      score: 1.0
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Studymax Domain Security
  slug: studymax-domain-security
  summary_line: TLSv1.3 · DMARC
slug: studymax
tags:
- Education
- Artificial Intelligence
- Tutoring
- Learning Analytics
- Platform
- Company
website: https://www.studymax.ai
---
