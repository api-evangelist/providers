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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/dartboard/hosts/dartboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dartboard-hosts.yml
- group: build
  href: https://artifacts.apis.io/dartboard/integrations/dartboard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dartboard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dartboard/vendors/dartboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dartboard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dartboard/security/dartboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dartboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dartboard.ai
- group: start
  title: ''
  type: Login
  url: https://app.dartboard.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dartboard.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dartboard.ai/privacy.html
created: '2026-12-15'
description: Dartboard (legal entity Dartboard Energy, Inc.) is a Y Combinator-backed company that helps industrial and trades businesses deploy AI to solve expensive operational problems. It starts with one costly workflow, such as shipping readiness in manufacturing order-to-cash, repair quoting in energy and utilities maintenance, or service billing in commercial field service, and builds custom AI agents that integrate with the customer's existing ERP, CRM and business systems, encode their SOPs and pricing rules, and are evaluated for accuracy, time saved and cost. Dartboard does not publish a public API or developer documentation; customers sign in to a hosted portal at app.dartboard.ai.
image: https://dartboard.ai/assets/social-preview-home.jpg?v=1
layout: provider
modified: '2026-12-15'
name: Dartboard
nav: Providers
network: true
overview: Dartboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Industrial, and Field Service Management.
plans:
- name: Dartboard Plans Pricing
  plan_count: 0
  slug: dartboard-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Dartboard Rate Limits
  slug: dartboard-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dartboard Domain Security
  slug: dartboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dartboard
tags:
- Company
- Artificial Intelligence
- AI Agents
- Industrial
- Field Service Management
- Manufacturing
- Energy
- Y Combinator
website: https://dartboard.ai
---
