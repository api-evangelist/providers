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
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/sornflow-com/security/sornflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sornflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sornflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sornflow.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sornflow.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sornflow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sornflow.com/privacy
created: '2026-11-25'
description: SORNFlow provides an online document approval system that integrates with LINE and email for e‑signatures. Users can build forms, automate approval workflows, and generate auditable PDF signatures. The platform offers AI‑enhanced features, tiered pricing plans, and a free tier for small teams, targeting companies, schools, and organizations seeking streamlined document management.
layout: provider
modified: '2026-11-25'
name: SORNFlow
nav: Providers
network: true
overview: 'SORNFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Document Management, Workflow Automation, E-Signature, Artificial Intelligence, and Software-as-a-Service.


  SORNFlow''s developer surface includes documentation, pricing, and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.38
  coverage:
    artifact_dirs: 3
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SORNFlow Domain Security
  slug: sornflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sornflow-com
tags:
- Document Management
- Workflow Automation
- E-Signature
- Artificial Intelligence
- Software-as-a-Service
website: https://sornflow.com/
---
