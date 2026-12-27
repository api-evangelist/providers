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
- description: ProdReady provides a free readiness scan integrated into coding tools, offering automated code analysis, risk assessment, and a full software development lifecycle (SDLC) service.
  name: ProdReady API
  slug: prodready-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/prodready-si/plans/prodready-si-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prodready-si-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prodready-si/conformance/prodready-si-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prodready-si-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prodready-si/well-known/prodready-si-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prodready-si-well-known.yml
- group: other
  href: https://artifacts.apis.io/prodready-si/hosts/prodready-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prodready-si-hosts.yml
- group: other
  href: https://artifacts.apis.io/prodready-si/vendors/prodready-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prodready-si-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prodready-si/security/prodready-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodready-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prodready.si/
- group: docs
  title: ''
  type: Documentation
  url: https://prodready.si/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://prodready.si/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prodready.si/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prodready.si/terms/
- group: operate
  title: ''
  type: Contact
  url: https://prodready.si/contact/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.prodready.si/mcp
  - status: 200
    url: https://prodready.si/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: ProdReady provides a free readiness scan integrated into coding tools, offering automated code analysis, risk assessment, and a full software development lifecycle (SDLC) service. Users can quickly identify security, reliability, and performance issues, then apply guided fixes through an enterprise‑grade SDLC, all without installing additional software.
image: https://prodready.si/assets/brand/og.png?v=3
layout: provider
modified: '2026-11-21'
name: ProdReady
nav: Providers
network: true
overview: 'ProdReady is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Code Analysis, Security, Automation, and Software-as-a-Service.


  ProdReady''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: ProdReady Plans Pricing
  plan_count: 2
  slug: prodready-si-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProdReady Domain Security
  slug: prodready-si-domain-security
  summary_line: TLSv1.3 · HSTS
slug: prodready-si
tags:
- Developer Tools
- Code Analysis
- Security
- Automation
- Software-as-a-Service
- Company
website: https://prodready.si/
---
