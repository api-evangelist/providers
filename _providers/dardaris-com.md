---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: API for Dardaris property management platform, as documented in the support docs.
  name: Dardaris API
  slug: dardaris-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dardaris-com/plans/dardaris-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dardaris-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dardaris-com/well-known/dardaris-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dardaris-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dardaris-com/hosts/dardaris-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dardaris-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dardaris-com/vendors/dardaris-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dardaris-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dardaris.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.dardaris.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dardaris.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dardaris.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.dardaris.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://www.dardaris.com/support/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dardaris.com/support/docs/getting-started/what-is-dardaris
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dardaris
- group: auth
  href: https://artifacts.apis.io/dardaris-com/security/dardaris-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dardaris-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dardaris.com/
coverage:
  checked: '2026-11-04'
  detail: Docs are served as a JavaScript single-page app with no machine‑readable spec.
  evidence:
  - status: 404
    url: https://www.dardaris.com/redoc
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-04'
description: Dardaris provides an AI‑powered property management platform for private landlords. It automates rent collection, bank reconciliation, repair triage and tenant communication, allowing owners to retain decision‑making while reducing daily operational workload. The service promises to handle all routine tasks for each building, scaling from a single unit to larger portfolios.
image: https://www.dardaris.com/og/home.png
layout: provider
modified: '2026-11-04'
name: Dardaris
nav: Providers
network: true
overview: 'Dardaris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Artificial Intelligence, Real Estate, Software-as-a-Service, and Landlords.


  Dardaris'' developer surface includes support, pricing, documentation, getting-started guide, and 10 more developer resources.'
plans:
- name: Dardaris Plans Pricing
  plan_count: 3
  slug: dardaris-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.81
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Dardaris Domain Security
  slug: dardaris-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dardaris-com
tags:
- Property Management
- Artificial Intelligence
- Real Estate
- Software-as-a-Service
- Landlords
website: https://dardaris.com/
---
