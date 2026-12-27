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
- description: Mentorshow provides online masterclass programs; the API documentation is not publicly machine‑readable.
  name: Mentorshow API
  slug: mentorshow-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/mentorshow/hosts/mentorshow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentorshow-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentorshow/vendors/mentorshow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentorshow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentorshow.com/mentions-legales
- group: company
  title: ''
  type: Blog
  url: https://mentorshow.com/blog
- group: auth
  href: https://artifacts.apis.io/mentorshow/security/mentorshow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentorshow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentorshow.com
coverage:
  checked: '2026-12-16'
  detail: The API docs pages return JavaScript‑rendered HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.mentorshow.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Mentorshow offers online masterclass programs featuring experts in personal development, mental health, and wellbeing. The platform provides video courses, guided practices, and community support to help users improve confidence, resilience, stress management, and relationships. It operates primarily in French and English, targeting individuals seeking self‑improvement through structured learning experiences.
image: https://cdn.sanity.io/images/lqqtx8on/production/db124b02237ef2edc040c6092145b775422ea8a6-1600x905.webp?rect=0,33,1600,840&w=1200&h=630&fit=crop&auto=format
layout: provider
modified: '2026-12-15'
name: Mentorshow
nav: Providers
network: true
overview: 'Mentorshow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Personal Development, Wellbeing, Online Courses, and French.


  Mentorshow''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 18.4
      score: 6.5
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mentorshow Domain Security
  slug: mentorshow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mentorshow
tags:
- Education
- Personal Development
- Wellbeing
- Online Courses
- French
website: https://mentorshow.com
---
