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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/preparalapaes-cl/well-known/preparalapaes-cl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preparalapaes-cl-well-known.yml
- group: other
  href: https://artifacts.apis.io/preparalapaes-cl/hosts/preparalapaes-cl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preparalapaes-cl-hosts.yml
- group: other
  href: https://artifacts.apis.io/preparalapaes-cl/vendors/preparalapaes-cl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preparalapaes-cl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.preparalapaes.cl/legal/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.preparalapaes.cl/legal/privacidad
- group: start
  title: ''
  type: Login
  url: https://www.preparalapaes.cl/login
- group: auth
  href: https://artifacts.apis.io/preparalapaes-cl/security/preparalapaes-cl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preparalapaes-cl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preparalapaes.cl/
coverage:
  checked: '2026-11-21'
  detail: The provider's website offers no public API documentation or developer portal.
  evidence:
  - status: 200
    url: https://www.preparalapaes.cl/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: PRO Universitas offers a personalized training platform for Chilean university entrance exams (PAES), providing diagnostic tests, adaptive training plans, and instant feedback to help students improve their scores. The service includes a free app, customizable study paths, and a community of educators supporting over 55 years of academic preparation.
image: https://www.preparalapaes.cl/og/app-gratis.jpg
layout: provider
modified: '2026-11-21'
name: PRO Universitas
nav: Providers
network: true
overview: PRO Universitas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 29
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PRO Universitas Domain Security
  slug: preparalapaes-cl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: preparalapaes-cl
tags:
- Company
website: https://preparalapaes.cl/
---
