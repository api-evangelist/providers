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
artifact_total: 0
coverage:
  checked: '2026-12-24'
  detail: RunLLM's site announced 'RunLLM is now Herald' (herald.dev) in Sept-Oct 2026, and on 2026-12-24 runllm.com, www.runllm.com and herald.dev all return Vercel DEPLOYMENT_NOT_FOUND, docs.runllm.com is a dead GitHub Pages site, and api.runllm.com resets the TLS connection, so no RunLLM surface remains to profile.
  evidence:
  - status: 404
    url: https://www.runllm.com/
  - status: 404
    url: https://runllm.com/
  - status: 404
    url: https://docs.runllm.com/
  - status: 404
    url: https://herald.dev/
  - status: 0
    url: https://api.runllm.com/
  - status: 301
    url: https://web.archive.org/web/20261010130654id_/https://runllm.com/
  reason: defunct
  state: none
created: '2026-12-21'
description: RunLLM, Inc. built an AI support engineer for technical products (answering questions in Slack, Discord, Zendesk and docs sites from ingested documentation and code) and later repositioned as an AI SRE. Its own archived site announced in September-October 2026 that RunLLM is now Herald (herald.dev), and its GitHub organization was renamed Herald. As of 2026-12-24 none of its own hosts serve content.
layout: provider
modified: '2026-12-24'
name: RunLLM
nav: Providers
network: true
overview: RunLLM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Site Reliability Engineering, and Developer Tools.
random_paper: 26
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: runllm
tags:
- Company
- Artificial Intelligence
- Customer Service
- Site Reliability Engineering
- Developer Tools
- Defunct
---
