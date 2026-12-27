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
- group: other
  href: https://artifacts.apis.io/keet/hosts/keet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keet-hosts.yml
- group: other
  href: https://artifacts.apis.io/keet/vendors/keet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trykeet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trykeet.com/privacy
- group: auth
  href: https://artifacts.apis.io/keet/security/keet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trykeet.com
coverage:
  checked: '2026-12-18'
  detail: No public developer documentation or API specification was found on the provider's website.
  evidence:
  - status: 404
    url: https://api.trykeet.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Keet provides a platform for creating personalized, interactive courses on any topic, featuring short explainer videos and Duolingo‑style games. Backed by Y Combinator, the service lets users generate custom learning experiences with AI‑driven content generation, adaptive quizzes, and progress tracking, aiming to make learning engaging and accessible for individuals and organizations alike.
layout: provider
modified: '2026-12-18'
name: Keet
nav: Providers
network: true
overview: Keet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, Artificial Intelligence, Interactive, and Courses.
random_paper: 25
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Keet Domain Security
  slug: keet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keet
tags:
- Education
- E-Learning
- Artificial Intelligence
- Interactive
- Courses
website: https://trykeet.com
---
