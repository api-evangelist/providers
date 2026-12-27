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
- description: API reference discovered on the provider's documentation site, but no machine‑readable contract was found.
  name: Matriyeacademy API
  slug: matriyeacademy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/matriyeacademy/hosts/matriyeacademy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matriyeacademy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matriyeacademy.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matriyeacademy.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.matriyeacademy.com/top-department-courses/management
- group: docs
  title: ''
  type: Documentation
  url: https://docs.matriyeacademy.com/
- group: auth
  href: https://artifacts.apis.io/matriyeacademy/security/matriyeacademy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matriyeacademy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.matriyeacademy.com
coverage:
  checked: '2026-12-15'
  detail: Documentation site is a JavaScript‑rendered SPA with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://docs.matriyeacademy.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Matriye Academy provides a wide range of academic and professional courses, including undergraduate degrees, postgraduate programs, and certificate courses across fields such as engineering, science, arts, business, and technology. It targets students and professionals who want to gain skills for career advancement or transition into new roles. The catalogue lists programs like B.Tech, B.Sc, MBA, and various certification tracks in areas such as AI, data analytics, and digital marketing.
layout: provider
modified: '2026-12-15'
name: Matriyeacademy
nav: Providers
network: true
overview: 'Matriyeacademy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Degree Programs, Certificate Courses, Professional Training, and Online Courses.


  Matriyeacademy''s developer surface includes documentation and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 18.4
      score: 8.8
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Matriyeacademy Domain Security
  slug: matriyeacademy-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: matriyeacademy
tags:
- Education
- Degree Programs
- Certificate Courses
- Professional Training
- Online Courses
- Engineering
- Business
website: https://www.matriyeacademy.com
---
