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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FGAC AI provides a REST API for policy enforcement and data routing.
  name: FGAC AI API
  slug: fgac-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fgac-ai/plans/fgac-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fgac-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fgac-ai/well-known/fgac-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fgac-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fgac-ai/hosts/fgac-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fgac-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fgac-ai/vendors/fgac-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fgac-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fgac.ai/terms
- group: auth
  href: https://artifacts.apis.io/fgac-ai/security/fgac-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fgac-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fgac.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fgac.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fgac.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fgac.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://fgac.ai/setup
created: '2026-11-07'
description: FGAC.ai provides fine‑grain access control for AI agents, acting as a proxy that enforces policies when AI services call Google APIs and other cloud resources. The platform offers a developer‑friendly interface, documentation, pricing plans, and quick‑start guides to help integrate secure AI workflows. It aims to protect data and manage permissions across multiple AI models and services.
layout: provider
modified: '2026-11-07'
name: FGAC.ai
nav: Providers
network: true
overview: 'FGAC.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Access Control, Proxy, and Platform.


  FGAC.ai''s developer surface includes documentation, pricing, getting-started guide, and 8 more developer resources.'
plans:
- name: FGAC.ai Plans Pricing
  plan_count: 3
  slug: fgac-ai-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: derived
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
  name: FGAC.ai Domain Security
  slug: fgac-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fgac-ai
tags:
- Artificial Intelligence
- Security
- Access Control
- Proxy
- Platform
website: https://fgac.ai/
---
