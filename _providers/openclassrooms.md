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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://openclassrooms.edu/fr/security
- group: other
  href: https://artifacts.apis.io/openclassrooms/hosts/openclassrooms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openclassrooms-hosts.yml
- group: other
  href: https://artifacts.apis.io/openclassrooms/vendors/openclassrooms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openclassrooms-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.openclassrooms.com/
- group: auth
  href: https://artifacts.apis.io/openclassrooms/security/openclassrooms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openclassrooms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openclassrooms/security/openclassrooms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openclassrooms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openclassrooms.com
coverage:
  checked: '2026-12-17'
  detail: OpenClassrooms provides no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API specifications on its documented hosts.
  evidence:
  - status: 404
    url: https://api.openclassrooms.edu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OpenClassrooms is an online education platform that provides a wide range of professional courses, degree programs, and certifications. It partners with universities and industry experts to deliver interactive learning experiences, career coaching, and job placement assistance. The platform focuses on helping learners acquire digital skills and advance their careers through flexible, self‑paced study.
layout: provider
modified: '2026-12-17'
name: OpenClassrooms
nav: Providers
network: true
overview: 'OpenClassrooms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, Courses, Career Development, and Professional Skills.


  OpenClassrooms'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenClassrooms Domain Security
  slug: openclassrooms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OpenClassrooms Trust Center
  slug: openclassrooms-trust-center
  summary_line: ISO 27001, ISO 27017
slug: openclassrooms
tags:
- Education
- E-Learning
- Courses
- Career Development
- Professional Skills
- Company
website: https://openclassrooms.com
---
