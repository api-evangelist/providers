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
  href: https://artifacts.apis.io/toolpipe-dev/hosts/toolpipe-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toolpipe-dev-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://toolpipe.dev/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Ithiel-Labs/make-money-30-Day-experiment
coverage:
  checked: '2026-12-24'
  detail: 'ToolPipe was a four-day autonomous-agent experiment whose repo README says "STATUS: CONCLUDED" (April 1-4, 2026); toolpipe.dev and its registered MCP endpoint toolpipe.dev/mcp refuse connections and the trycloudflare remote is NXDOMAIN.'
  evidence:
  - status: 0
    url: https://toolpipe.dev/
  - status: 0
    url: https://toolpipe.dev/mcp
  - status: 200
    url: https://github.com/Ithiel-Labs/make-money-30-Day-experiment
  reason: defunct
  state: none
created: '2026-12-24'
description: ToolPipe was a set of free developer utility tools and REST APIs (JSON, QR codes, hashing, DNS, screenshots, metadata extraction, markdown conversion) exposed as a remote MCP server at toolpipe.dev/mcp and listed in the official MCP Registry under io.github.COSAI-Labs. It was built by autonomous AI agents during the 'Make Money 30-Day Experiment', which ran April 1-4, 2026 and is marked CONCLUDED by its author; the toolpipe.dev host no longer answers and its Cloudflare tunnel endpoints no longer resolve, so the service is defunct.
layout: provider
modified: '2026-12-24'
name: ToolPipe MCP Server
nav: Providers
network: true
overview: ToolPipe MCP Server is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, MCP, Developer Tools, and Utilities.
random_paper: 0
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: toolpipe-dev
tags:
- Company
- Defunct
- MCP
- Developer Tools
- Utilities
- AI Agents
website: https://toolpipe.dev/
---
