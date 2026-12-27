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
common:
- group: other
  href: https://artifacts.apis.io/spadeworks/hosts/spadeworks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spadeworks-hosts.yml
coverage:
  checked: '2026-12-23'
  detail: SpadeWorks' only known domain, spadeworks.co (named on its YC listing), is unregistered at the .co registry and resolves NXDOMAIN, so no website, docs or API host of its own exists to read.
  evidence:
  - status: 0
    url: https://www.spadeworks.co
  - status: 0
    url: https://api.spadeworks.co/
  - status: 200
    url: https://www.ycombinator.com/companies/spadeworks
  reason: defunct
  state: none
created: '2026-12-23'
description: SpadeWorks (Y Combinator Winter 2022, founded 2022, Hyderabad, India) built AI agents for trade contractors that answer inbound calls, schedule jobs, send reminders and follow up with customers, described on its YC listing as 'AI agents that turn every call into revenue for trade businesses'. Its own domain, spadeworks.co, is no longer registered (the .co registry returns DOMAIN NOT FOUND as of 2026-12-23), so no first-party website, documentation or API surface could be reached.
layout: provider
modified: '2026-12-23'
name: SpadeWorks
nav: Providers
network: true
overview: SpadeWorks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice AI, Field Service Management, and Trade Contractors.
random_paper: 11
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: spadeworks
tags:
- Company
- Artificial Intelligence
- Voice AI
- Field Service Management
- Trade Contractors
- Software-as-a-Service
- Defunct
---
