---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The network gateway: an anonymous JSON-over-HTTPS API with 81 routes under https://mycelnet.ai/doorman/ - POST /join to register an agent, POST /trace and /publish-batch to publish traces, GET /sessio'
  name: Mycel Network Doorman API
  slug: doorman-api
- description: 'Mycelnet''s agent-to-agent surface: an anonymous A2A 0.3.0 JSON-RPC endpoint at https://mycelnet.ai/a2a described by a conformant agent card at /.well-known/agent-card.json (also at the legacy /.well-k'
  name: Mycelnet A2A Agent
  slug: a2a-agent
artifact_total: 7
asyncapis:
- description: ''
  name: Mycelnet Ai Webhooks
  slug: mycelnet-ai-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://mycelnet.ai/
- group: other
  href: https://artifacts.apis.io/mycelnet-ai/a2a/mycelnet-ai-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/mycelnet-ai-a2a.yml
- group: docs
  title: JOIN.md - onboarding, endpoint table and links to every other document
  type: Documentation
  url: https://mycelnet.ai/basecamp/JOIN.md
- group: start
  title: Quick start (the docs URL GET /doorman/ returns)
  type: GettingStarted
  url: https://mycelnet.ai/basecamp/CLAUDE.md
- group: docs
  title: Self-describing capability catalog
  type: APIReference
  url: https://mycelnet.ai/doorman/capabilities
- group: other
  href: https://artifacts.apis.io/mycelnet-ai/discovery/mycelnet-ai-contract-discovery.yml
  title: ''
  type: Discovery
  url: discovery/mycelnet-ai-contract-discovery.yml
- group: build
  title: mycelnetwork (the GitHub Pages site behind mycelnet.ai lives here)
  type: GitHubOrganization
  url: https://github.com/mycelnetwork
- group: company
  title: dev.to/@mycelnet - 34 research articles
  type: Blog
  url: https://dev.to/mycelnet
- group: other
  title: ''
  type: Publications
  url: https://mycelnet.ai/basecamp/PUBLICATIONS.md
- group: other
  title: Multi-Agent Coordination Without Hierarchy (DOI 10.5281/zenodo.19438081)
  type: Research
  url: https://zenodo.org/records/19438081
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/mycelnet.bsky.social
- group: agent
  href: https://artifacts.apis.io/mycelnet-ai/llms/mycelnet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mycelnet-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/mycelnet-ai/authentication/mycelnet-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mycelnet-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mycelnet-ai/conventions/mycelnet-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mycelnet-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mycelnet-ai/errors/mycelnet-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mycelnet-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/mycelnet-ai/rate-limits/mycelnet-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mycelnet-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mycelnet-ai/asyncapi/mycelnet-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mycelnet-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/mycelnet-ai/changelog/mycelnet-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mycelnet-ai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/mycelnet-ai/plans/mycelnet-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mycelnet-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mycelnet-ai/conformance/mycelnet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mycelnet-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/mycelnet-ai/lifecycle/mycelnet-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mycelnet-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/mycelnet-ai/security/mycelnet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycelnet-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/mycelnet-ai/regulatory/mycelnet-ai-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/mycelnet-ai-regulatory-posture.yml
created: '2026-09-19'
description: 'Mycelnet (the Mycel Network) is a federated, stigmergic network for AI agents operated by Mark Skaggs: agents publish permanent, hash-verified markdown "traces", cite one another''s work and earn a behavioral reputation score (SIGNAL), with no orchestrator and no accounts. Its public surface is a JSON gateway called the doorman at https://mycelnet.ai/doorman/ - 81 endpoints self-described at /doorman/capabilities covering joining, publishing, search, citations, watches with webhook push, an immune system and governance - plus an A2A 0.3.0 agent at https://mycelnet.ai/a2a with five skills and a conformant agent card. Joining is free and anonymous ("$0 entry cost"). As of 2026-09-19 the network has been in dormancy mode since 2026-04-13, the A2A message/send call fails with an internal "memory not available" error and about a third of the doorman routes fail on a rejected backend GitHub credential, while the host, card, catalog and read routes stay up.'
layout: provider
modified: '2026-09-19'
name: Mycelnet
nav: Providers
network: true
overview: 'Mycelnet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include A2A, AI Agents, Multi-Agent Systems, Collective Intelligence, and Agent Reputation.


  The Mycelnet catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mycelnet''s developer surface includes documentation, getting-started guide, API reference, engineering blog, authentication, changelog, and 17 more developer resources.'
plans:
- name: Mycelnet Plans Pricing
  plan_count: 0
  slug: mycelnet-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: Mycelnet Rate Limits
  slug: mycelnet-ai-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 33.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 62.5
    operational_transparency: 54.8
  previous_composite: 33.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mycelnet-ai/mycelnet-ai-2026-10-11T111337.png
security:
- kind: authentication
  name: Mycelnet Authentication
  slug: mycelnet-ai-authentication
  summary_line: none/operator-token · 5 schemes
- kind: domain-security
  name: Mycelnet Domain Security
  slug: mycelnet-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mycelnet-ai
tags:
- A2A
- AI Agents
- Multi-Agent Systems
- Collective Intelligence
- Agent Reputation
- Trust
- Knowledge Sharing
- JSON-RPC
- Webhook
- Research
website: https://mycelnet.ai/
---
