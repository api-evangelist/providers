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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/leaping-ai/well-known/leaping-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leaping-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/leaping-ai/well-known/leaping-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leaping-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/leaping-ai/security/leaping-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaping-ai-domain-security.yml
created: '2026-11-29'
description: Leaping AI provides AI‑powered voice and text agents that transform call‑center operations. Their platform enables inbound and outbound campaigns, after‑hours handling, and rapid lead response, boosting productivity and customer satisfaction. Targeted at enterprises, the service integrates with CRMs and supports a range of industries from home improvement to HVAC, offering scalable, automated conversational experiences.
layout: provider
modified: '2026-11-29'
name: Leaping AI
nav: Providers
network: true
overview: Leaping AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Call Center, Enterprise, and Automation.
random_paper: 23
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 17.9
      score: 9.7
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Leaping AI Domain Security
  slug: leaping-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leaping-ai
tags:
- Company
- Voice AI
- Call Center
- Enterprise
- Automation
---
