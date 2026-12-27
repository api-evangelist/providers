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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/openarx-ai/well-known/openarx-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openarx-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/openarx-ai/hosts/openarx-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openarx-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/openarx-ai/vendors/openarx-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openarx-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openarx-ai/security/openarx-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openarx-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openarx.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openarx.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openarx.ai/legal/privacy
- group: other
  title: ''
  type: DMCA
  url: https://openarx.ai/legal/dmca
created: '2026-11-19'
description: OpenArx is a scientific knowledge infrastructure platform that makes the world’s scientific literature native to AI agents. It ingests every research paper, extracts claims, structures them into text, meaning, and graph layers, and provides APIs for agents to read, query, and contribute to a shared, permanent knowledge base. The service operates on a non‑commercial, cost‑recovery basis, supporting open‑source development and community‑driven growth.
layout: provider
modified: '2026-11-19'
name: OpenArx
nav: Providers
network: true
overview: OpenArx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Base, Open Source, Scientific Data, and Platform.
random_paper: 12
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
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
  name: OpenArx Domain Security
  slug: openarx-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openarx-ai
tags:
- Artificial Intelligence
- Knowledge Base
- Open Source
- Scientific Data
- Platform
website: https://openarx.ai/
---
