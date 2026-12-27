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
- description: API for CalmBoard AI-powered project management platform.
  name: CalmBoard API
  slug: calmboard-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/calmboard-ai/well-known/calmboard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calmboard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/calmboard-ai/hosts/calmboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calmboard-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calmboard.ai/terms
- group: auth
  href: https://artifacts.apis.io/calmboard-ai/security/calmboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calmboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calmboard.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://calmboard.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://calmboard.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://calmboard.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calmboard.ai/privacy.html
- group: commercial
  href: https://artifacts.apis.io/calmboard-ai/terms/calmboard-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calmboard-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calmboard-ai/privacy/calmboard-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calmboard-ai-privacy-policy.yml
coverage:
  checked: '2026-11-04'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) found on calmboard.ai or its API host.
  evidence:
  - status: 200
    url: https://calmboard.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: CalmBoard provides an AI‑powered project management platform for Scrum and Kanban teams, offering a focused five‑state board, explainable AI delivery insights, reports, and integrations. Users can start a 14‑day free trial with no credit card, access APIs and MCP server for automation, and benefit from AI agents that assist sprint planning, retrospectives, and coaching.
layout: provider
modified: '2026-11-04'
name: CalmBoard
nav: Providers
network: true
overview: 'CalmBoard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project Management, Scrum, Kanban, and Collaboration.


  CalmBoard''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.8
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
screenshot: https://apis.io/screenshots/calmboard-ai/calmboard-ai-2026-12-08T195231.png
security:
- kind: domain-security
  name: CalmBoard Domain Security
  slug: calmboard-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calmboard-ai
tags:
- Artificial Intelligence
- Project Management
- Scrum
- Kanban
- Collaboration
website: https://calmboard.ai/
---
