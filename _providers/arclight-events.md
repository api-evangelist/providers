---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: signal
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arclight provides read‑only event search and retrieval tools via its MCP endpoint.
  name: Arclight Events API
  slug: arclight-events-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/arclight-events/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/arclight-events/llms/arclight-events-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arclight-events-llms.txt
- group: other
  href: https://artifacts.apis.io/arclight-events/hosts/arclight-events-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arclight-events-hosts.yml
- group: other
  href: https://artifacts.apis.io/arclight-events/vendors/arclight-events-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arclight-events-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arclight-events/security/arclight-events-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arclight-events-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arclight.events/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arclight.events/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arclight.events/
- group: commercial
  href: https://artifacts.apis.io/arclight-events/terms/arclight-events-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arclight-events-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arclight-events/eligibility/arclight-events-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arclight-events-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arclight-events/ai-preferences/arclight-events-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arclight-events-ai-preferences.yml
created: '2026-11-01'
description: Arclight aggregates AI and tech event calendars across cities, using an AI concierge to present three curated events per day. It offers a free, real-time planner that turns natural language queries into personalized itineraries, pulling from verified listings without inventing events.
image: https://arclight.events/og-card.png
layout: provider
modified: '2026-11-01'
name: Arclight
nav: Providers
network: true
overview: Arclight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Artificial Intelligence, Tech, Concierge, and Planner.
random_paper: 32
rate_limits:
- limit_count: 0
  name: Arclight Rate Limits
  slug: arclight-events-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Arclight Authentication
  slug: arclight-events-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Arclight Domain Security
  slug: arclight-events-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arclight-events
tags:
- Event
- Artificial Intelligence
- Tech
- Concierge
- Planner
website: https://arclight.events/
---
