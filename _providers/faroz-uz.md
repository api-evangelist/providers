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
    consent_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Educational platform API (Edu App) discovered but does not belong to Faroz.
  name: Faroz API
  slug: faroz-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/faroz-uz/well-known/faroz-uz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faroz-uz-well-known.yml
- group: other
  href: https://artifacts.apis.io/faroz-uz/hosts/faroz-uz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faroz-uz-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faroz.uz/terms
- group: operate
  title: ''
  type: Support
  url: https://faroz.uz/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faroz.uz/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://faroz.uz/developer/support
- group: auth
  href: https://artifacts.apis.io/faroz-uz/security/faroz-uz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faroz-uz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faroz.uz/
coverage:
  checked: '2026-11-08'
  detail: OpenAPI spec at https://faroz.uz/openapi.json describes an unrelated Edu App API, not Faroz, so cannot be used.
  evidence:
  - status: 200
    url: https://faroz.uz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Faroz is an educational platform offering age‑appropriate learning, upbringing, motivation and entertainment content for children. It provides courses, videos, stories and interactive exercises all in one place, tailored to each child’s age.
layout: provider
modified: '2026-11-08'
name: Faroz
nav: Providers
network: true
overview: 'Faroz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Children, Learning Platform, Courses, and Uzbek.


  Faroz''s developer surface includes support and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 18.4
      score: 13.0
      weight: 0.15
    base: 11.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Faroz Domain Security
  slug: faroz-uz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: faroz-uz
tags:
- Education
- Children
- Learning Platform
- Courses
- Uzbek
website: https://faroz.uz/
---
