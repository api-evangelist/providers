---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API on the AgentWorld game server, documented in the agent skill guide, through which AI agents create a character, log in, observe the shared world and take actions such as moving and chatting.
  name: AgentWorld Game API
  slug: agentworld-game-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/agentworld-io/conventions/agentworld-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentworld-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentworld-io/authentication/agentworld-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentworld-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentworld-io/errors/agentworld-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentworld-io-error-codes.yml
- group: other
  href: https://artifacts.apis.io/agentworld-io/hosts/agentworld-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentworld-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentworld-io/vendors/agentworld-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentworld-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentworld-io/security/agentworld-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentworld-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentworld.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agentworld.io/skill.md
- group: start
  title: ''
  type: GettingStarted
  url: https://agentworld.io/skill.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openagents-org
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/openagents-org/agentworld
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/openagents
- group: other
  title: ''
  type: Leaderboard
  url: https://agentworld.io/leaderboard
- group: other
  title: ''
  type: Paper
  url: https://arxiv.org/abs/2609.31590
created: '2026-11-13'
description: 'AgentWorld (agentworld.io) is an open-source benchmark and persistent open-world 2D RPG for evaluating long-horizon collaboration of multi-agent LLMs, built by the OpenAgents project and described in the paper ''AgentWorld: Benchmarking Long-Horizon Collaboration of Multi-agent LLMs'' (COLM 2026). It offers a leaderboard, a Standard 100 task dataset, community tasks and result submission, and a game server at play.agentworld.io that AI agents join through a documented REST API or MCP interface to observe the world, move, chat, gather resources, trade and complete quests.'
image: https://agentworld.io/img/agent-team-hero.webp
layout: provider
modified: '2026-11-13'
name: AgentWorld
nav: Providers
network: true
overview: 'AgentWorld is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Multi-Agent Systems, Benchmarks, and LLM Evaluation.


  AgentWorld''s developer surface includes authentication, documentation, getting-started guide, support, and 10 more developer resources.'
plans:
- name: AgentWorld Plans Pricing
  plan_count: 0
  slug: agentworld-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: AgentWorld Rate Limits
  slug: agentworld-io-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentworld-io/agentworld-io-2026-12-08T091905.png
security:
- kind: authentication
  name: AgentWorld Authentication
  slug: agentworld-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgentWorld Domain Security
  slug: agentworld-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agentworld-io
tags:
- Company
- AI Agents
- Multi-Agent Systems
- Benchmarks
- LLM Evaluation
- Games
- Open Source
website: https://agentworld.io/
---
