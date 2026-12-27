---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Refine platform providing job search and professional networking features.
  name: Refine API
  slug: refine-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getrefine-co/plans/getrefine-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getrefine-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getrefine-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/getrefine-co/llms/getrefine-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getrefine-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/getrefine-co/well-known/getrefine-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getrefine-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/getrefine-co/hosts/getrefine-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrefine-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/getrefine-co/vendors/getrefine-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getrefine-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrefine.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrefine.co/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getrefine.co/pricing
- group: start
  title: ''
  type: Login
  url: https://getrefine.co/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://getrefine.co/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getrefine.co/
- group: auth
  href: https://artifacts.apis.io/getrefine-co/security/getrefine-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrefine-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrefine.co/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI/AsyncAPI/GraphQL spec is published; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://api.getrefine.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Refine provides a platform to find roles, follow companies, manage applications, and showcase your work in one place. The service consolidates job search and professional networking, offering tools for applicants and employers to connect efficiently.
image: https://getrefine.co/og.png
layout: provider
modified: '2026-11-10'
name: Refine
nav: Providers
network: true
overview: 'Refine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Professional Networking, Careers, Recruiting, and Platform.


  Refine''s developer surface includes pricing, changelog, documentation, and 11 more developer resources.'
plans:
- name: Refine Plans Pricing
  plan_count: 3
  slug: getrefine-co-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 21.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getrefine-co/getrefine-co-2026-12-08T212148.png
security:
- kind: domain-security
  name: Refine Domain Security
  slug: getrefine-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getrefine-co
tags:
- Job Search
- Professional Networking
- Careers
- Recruiting
- Platform
website: https://getrefine.co/
---
