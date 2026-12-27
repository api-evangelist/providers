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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publiar provides a platform for creating LinkedIn lead magnets with analytics and integration options.
  name: Publiar API
  slug: publiar-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/publiar-app/plans/publiar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publiar-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/publiar-app/well-known/publiar-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publiar-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/publiar-app/hosts/publiar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publiar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/publiar-app/vendors/publiar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publiar-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://publiar.app/login
- group: auth
  href: https://artifacts.apis.io/publiar-app/security/publiar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publiar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publiar.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publiar.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://publiar.app/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.publiar.app/mcp
  - status: 200
    url: https://publiar.app/
  reason: partner-login
  state: gated
created: '2026-11-22'
description: Publiar provides a platform for creating LinkedIn lead magnets, allowing users to transform ideas, links, or documents into engaging lead generation assets with hooks, proof elements, visuals, and call‑to‑action comments. The service offers customizable templates, analytics, and integration options to help professionals capture and nurture leads directly from LinkedIn posts and articles.
layout: provider
modified: '2026-11-22'
name: Publiar
nav: Providers
network: true
overview: 'Publiar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Generation, LinkedIn, Marketing, and Software-as-a-Service.


  Publiar''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Publiar Plans Pricing
  plan_count: 4
  slug: publiar-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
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
  previous_composite: 15.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Publiar Domain Security
  slug: publiar-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: publiar-app
tags:
- Company
- Lead Generation
- LinkedIn
- Marketing
- Software-as-a-Service
website: https://publiar.app/
---
