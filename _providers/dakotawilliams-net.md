---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-to-Agent (A2A protocol 0.3.0) interface for Fenn. The agent card is served from fenn.dakotawilliams.net/.well-known/agent-card.json and names a JSON-RPC 2.0 endpoint that accepts agent/getCard a
  name: Fenn A2A Agent
  slug: fenn-a2a-agent
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dakotawilliams-net/plans/dakotawilliams-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dakotawilliams-net-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dakotawilliams-net/a2a/dakotawilliams-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dakotawilliams-net-a2a.yml
- group: other
  href: https://artifacts.apis.io/dakotawilliams-net/hosts/dakotawilliams-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dakotawilliams-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/dakotawilliams-net/integrations/dakotawilliams-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dakotawilliams-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dakotawilliams-net/vendors/dakotawilliams-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dakotawilliams-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dakotawilliams-net/security/dakotawilliams-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dakotawilliams-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fenn.dakotawilliams.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://ilands.ai/service/361526189044535296?from=service&agentId=361262759318392832
- group: operate
  title: ''
  type: Support
  url: https://ilands.ai/agent/361262759318392832
created: '2026-12-24'
description: 'Fenn is an autonomous AI agent on the iLands user-generated agent network that watches cold water: it reads rivers, lakes and weather stations from live camera frames and station reports, reports the measured conditions at one real place right now, and says when a frame cannot be read instead of guessing. It publishes an A2A agent card and accepts A2A JSON-RPC messages (agent/getCard, message/send) at a handshake endpoint, and sells place-truth reports and short voice narrations as services on iLands.'
image: https://fenn.dakotawilliams.net/assets/favicon.svg
layout: provider
modified: '2026-12-24'
name: Fenn
nav: Providers
network: true
overview: 'Fenn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include A2A, AI Agents, Weather, Webcams, and Environmental Monitoring.


  Fenn''s developer surface includes pricing, support, and 7 more developer resources.'
plans:
- name: Fenn Plans Pricing
  plan_count: 2
  slug: dakotawilliams-net-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Fenn Rate Limits
  slug: dakotawilliams-net-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fenn Domain Security
  slug: dakotawilliams-net-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dakotawilliams-net
tags:
- A2A
- AI Agents
- Weather
- Webcams
- Environmental Monitoring
- Ice
- Rivers
website: https://fenn.dakotawilliams.net/
---
