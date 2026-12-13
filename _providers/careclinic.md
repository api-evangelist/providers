---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    mcp_server: verified
    mcp_tool_quality: half
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: OAuth-gated MCP endpoint. Unauthenticated initialize answers 401 with a WWW-Authenticate carrying resource_metadata AND granular scopes (careclinic.wellness.read, careclinic.symptoms.write, careclinic
  name: CareClinic MCP
  slug: careclinic-mcp
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://careclinic.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://careclinic.io/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://careclinic.io
created: '2026-09-09'
description: 'CareClinic MCP is a private OAuth-connected health-tracking service for supported AI assistants: user-authorized schedule and wellness reads, observational summaries, and explicitly confirmed symptom or mood writes. Medication writes remain disabled. MCP-only surface -- there is no public REST contract, by design.'
layout: provider
mcp_servers:
- description: ''
  name: CareClinic MCP Server
  slug: mcp
modified: '2026-10-06'
name: CareClinic
nav: Providers
network: true
overview: 'CareClinic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Wellness, MCP, Personal Health, and Healthcare.


  CareClinic''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 12.1
      score: 4.7
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careclinic/careclinic-2026-10-11T102714.png
slug: careclinic
tags:
- Health
- Wellness
- MCP
- Personal Health
- Healthcare
website: https://careclinic.io
---
