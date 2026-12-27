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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/nativesoil-dev/plans/nativesoil-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nativesoil-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nativesoil-dev/llms/nativesoil-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nativesoil-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/nativesoil-dev/hosts/nativesoil-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nativesoil-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/nativesoil-dev/vendors/nativesoil-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nativesoil-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nativesoil
- group: auth
  href: https://artifacts.apis.io/nativesoil-dev/security/nativesoil-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nativesoil-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nativesoil.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nativesoil.dev/
- group: operate
  title: ''
  type: Support
  url: https://nativesoil.dev/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://nativesoil.dev/pricing
created: '2026-11-19'
description: Native Soil offers a web‑based platform that lets users capture the full working state of AI chat sessions—including decisions, context, plans, and prompts—and later load that state into any other model, client, or provider. Each save is automatically graded, verified, and stripped of secrets to ensure privacy. The service supports both individual free users and teams via a Pro tier with advanced collaboration, versioning, and project‑wide recall checks. Native Soil aims to make AI workflow hand‑offs seamless, secure, and auditable across diverse tools and environments.
image: https://nativesoil.dev/icon-512.png
layout: provider
modified: '2026-11-19'
name: Native Soil
nav: Providers
network: true
overview: 'Native Soil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Collaboration, Software-as-a-Service, and Platform.


  Native Soil''s developer surface includes documentation, support, pricing, and 7 more developer resources.'
plans:
- name: Native Soil Plans Pricing
  plan_count: 1
  slug: nativesoil-dev-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Native Soil Domain Security
  slug: nativesoil-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nativesoil-dev
tags:
- Artificial Intelligence
- Productivity
- Collaboration
- Software-as-a-Service
- Platform
website: https://nativesoil.dev/
---
