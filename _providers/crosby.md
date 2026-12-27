---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/crosby/security/crosby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crosby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crosby.ai/
- group: company
  title: ''
  type: Blog
  url: https://crosby.ai/blog
created: '2026-07-17'
description: Crosby is an agentic law firm that combines AI legal agents with barred attorneys to review commercial contracts in about an hour. Built for sales teams, it accelerates contract negotiation and time-to-signature with fixed, upfront per-document pricing, and integrates into existing workflows via Slack, email, and CLM/CRM triggers. Beyond contract review it offers business-specific knowledge agents and aggregated market data to improve negotiation outcomes. NYC-based, founded by Ryan Daniels and John Sarihan, and backed by Bain Capital Ventures, Index Ventures, and Lux Capital. Crosby publishes no public developer API, SDKs, or OpenAPI surface as of this profiling.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crosby.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.crosby.ai over HTTP.
  name: Crosby MCP Server
  slug: crosby
modified: '2026-07-18'
name: Crosby
nav: Providers
network: true
overview: 'Crosby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Legal Tech, Contract Review, and Legal.


  Crosby''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/crosby/crosby-2026-07-25T210749.png
security:
- kind: domain-security
  name: Crosby Domain Security
  slug: crosby-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crosby
tags:
- Company
- Ai Apps
- Legal Tech
- Contract Review
- Legal
- Artificial Intelligence
- AI Agents
website: https://crosby.ai/
---
