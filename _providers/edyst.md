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
    rate_limit_signal: documented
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/edyst/hosts/edyst-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edyst-hosts.yml
- group: other
  href: https://artifacts.apis.io/edyst/vendors/edyst-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edyst-vendors.yml
- group: auth
  href: https://artifacts.apis.io/edyst/security/edyst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edyst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edyst.com/
created: '2026-12-15'
description: 'Edyst was a Y Combinator-backed (Winter 2019) edtech company based in Hyderabad, India, that ran a peer-to-peer online learning platform and coding bootcamp helping college students build programming skills and find jobs. The company has been discontinued: its website, www.edyst.com, now carries only a shutdown notice from Team Edyst with a contact address. No public API, developer portal or documentation is published.'
layout: provider
modified: '2026-12-15'
name: Edyst
nav: Providers
network: true
overview: Edyst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Coding Bootcamp.
plans:
- name: Edyst Plans Pricing
  plan_count: 0
  slug: edyst-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Edyst Rate Limits
  slug: edyst-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edyst Domain Security
  slug: edyst-domain-security
  summary_line: no transport/DNS hardening detected
slug: edyst
tags:
- Company
- Education
- EdTech
- E-Learning
- Coding Bootcamp
- Employability
- Discontinued
website: https://www.edyst.com/
---
