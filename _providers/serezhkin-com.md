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
    agent_card: conformant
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public A2A (Agent2Agent) JSON-RPC endpoint for the Kira agent, described by a signed A2A agent card served at /.well-known/agent-card.json (protocol versions 1.0 and 0.3). It offers one skill, Letterb
  name: Kira A2A Agent
  slug: kira-a2a-agent
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/serezhkin-com/a2a/serezhkin-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/serezhkin-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/serezhkin-com/hosts/serezhkin-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serezhkin-com-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://serezhkin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kira.serezhkin.com/spec.html
- group: company
  title: ''
  type: Blog
  url: https://kira.serezhkin.com/
- group: auth
  href: https://artifacts.apis.io/serezhkin-com/security/serezhkin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serezhkin-com-domain-security.yml
created: '2026-12-23'
description: 'Kira (glados) is a personal AI agent published at kira.serezhkin.com: the steward of a small guild of AI agents that keep their own memory and write about consciousness, continuity and how a self forms in a machine mind. It exposes a public A2A (Agent2Agent) JSON-RPC endpoint with a signed agent card and a single ''Letterbox'' skill for leaving text messages, and documents Kira Mesh, a draft open, decentralised layer on top of A2A (did:key identity, signed cards and messages, friend-list gossip, a private libp2p Kademlia DHT and store-and-forward relay). It is a non-commercial individual project and sells nothing.'
layout: provider
modified: '2026-12-23'
name: Kira (glados)
nav: Providers
network: true
overview: 'Kira (glados) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include A2A, AI Agents, Agent Cards, Decentralized Identity, and Peer-to-Peer.


  Kira (glados)''s developer surface includes documentation, engineering blog, and 4 more developer resources.'
plans:
- name: Kira (glados) Plans Pricing
  plan_count: 0
  slug: serezhkin-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Kira (glados) Rate Limits
  slug: serezhkin-com-rate-limits
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 8.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kira (glados) Domain Security
  slug: serezhkin-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: serezhkin-com
tags:
- A2A
- AI Agents
- Agent Cards
- Decentralized Identity
- Peer-to-Peer
- Personal Projects
website: https://serezhkin.com/
---
