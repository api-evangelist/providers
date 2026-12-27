---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Rivet Agentic Access
  operation_count: 24
  slug: rivet-agentic-access
  summary_line: 24 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.rivet.dev
  baseurl_source: declared
  description: The Actors API from Rivet — 3 operation(s) for actors.
  name: Rivet Actors API
  phrasing_intents:
  - id: getActors
    intent: List actors
    question: Which actors are defined in my Rivet namespace?
  - id: putActors
    intent: Replace an actor
    question: How do I overwrite an existing actor definition?
  - id: postActors
    intent: Create an actor
    question: How do I define a new actor?
  - id: getActorsNames
    intent: List actor names in a namespace
    question: What actor names exist in a given namespace?
  - id: getActorsByActorIdKvKeysByKey
    intent: Get a key-value entry for an actor
    question: How do I read a single key-value entry from an actor?
  phrasing_ops: 5
  slug: rivet-actors-api
- baseURL: https://api.rivet.dev
  baseurl_source: declared
  description: The Gateway API from Rivet — 12 operation(s) for gateway.
  name: Rivet Gateway API
  phrasing_intents:
  - id: getGatewayByActorIdHealth
    intent: Check an actor's gateway health
    question: Is my actor's gateway up and responding?
  - id: postGatewayByActorIdActionByAction
    intent: Run an action on an actor's gateway
    question: How do I trigger an action on an actor's gateway?
  - id: getGatewayByActorIdRequestByPath
    intent: Forward a GET request to an actor's gateway path
    question: Can I forward a GET request to a path on an actor's gateway?
  - id: postGatewayByActorIdRequestByPath
    intent: Create a path on an actor's gateway
    question: Can I add a new path to an actor's gateway?
  - id: putGatewayByActorIdRequestByPath
    intent: Replace an actor's gateway path
    question: How do I overwrite a path on an actor's gateway?
  - id: deleteGatewayByActorIdRequestByPath
    intent: Delete a path from an actor's gateway
    question: How do I remove a path from an actor's gateway?
  - id: patchGatewayByActorIdRequestByPath
    intent: Update an actor's gateway path
    question: Can I partially update a path on an actor's gateway?
  - id: headGatewayByActorIdRequestByPath
    intent: Check an actor's gateway path exists
    question: Does a path exist on an actor's gateway?
  phrasing_ops: 19
  slug: rivet-gateway-api
artifact_total: 14
collections:
- collection_type: open
  name: RivetKit Actors API
  slug: open-rivet-actors-api
- collection_type: open
  name: RivetKit Actors Gateway API
  slug: open-rivet-gateway-api
common:
- group: agent
  href: https://artifacts.apis.io/rivet/mcp/rivet-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/rivet-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/rivet/plans/rivet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rivet-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://rivet.dev/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://rivet.dev/rss/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.rivet.dev/
- group: other
  href: https://artifacts.apis.io/rivet/overlays/rivet-rivetkit-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rivet-rivetkit-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rivet/agentic-access/rivet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rivet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rivet/security/rivet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivet-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rivet.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.rivet.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.rivet.dev/typedoc
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rivet.dev/docs/actors/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rivet-dev
- group: company
  title: ''
  type: Blog
  url: https://www.rivet.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.rivet.dev/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://rivet.betteruptime.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rivet.dev/cloud
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.rivet.dev
- group: operate
  title: ''
  type: Support
  url: https://www.rivet.dev/discord
- group: build
  href: https://artifacts.apis.io/rivet/packages/rivet-packages.yml
  title: ''
  type: SDKs
  url: packages/rivet-packages.yml
- group: build
  href: https://artifacts.apis.io/rivet/packages/rivet-packages.yml
  title: ''
  type: Packages
  url: packages/rivet-packages.yml
- group: build
  href: https://artifacts.apis.io/rivet/cli/rivet-cli.yml
  title: ''
  type: CLI
  url: cli/rivet-cli.yml
- group: agent
  href: https://artifacts.apis.io/rivet/mcp/rivet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rivet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rivet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rivet/llms/rivet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rivet-llms.txt
- group: docs
  href: https://artifacts.apis.io/rivet/asyncapi/rivet-rivetkit-asyncapi.json
  title: ''
  type: AsyncAPI
  url: asyncapi/rivet-rivetkit-asyncapi.json
- group: design
  href: https://artifacts.apis.io/rivet/lifecycle/rivet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rivet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rivet/conventions/rivet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rivet-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rivet/authentication/rivet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rivet-authentication.yml
- group: design
  href: https://artifacts.apis.io/rivet/errors/rivet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rivet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rivet/conformance/rivet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rivet-conformance.yml
- group: operate
  href: https://artifacts.apis.io/rivet/changelog/rivet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rivet-changelog.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rivet-dev/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rivet-dev/agentos
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rivet-dev/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rivet-dev/riveter
created: '2026-07-17'
description: Rivet is infrastructure for the agentic era, providing durable, stateful compute for AI agents and realtime applications. Its core primitive, Rivet Actors (RivetKit), is a runtime for long-lived processes that co-locate in-memory state with compute, support built-in WebSockets, workflows, queues, scheduling and cron, hibernate when idle, and scale from zero to thousands of instances across a global edge network. Rivet also ships agentOS, a lightweight WebAssembly-powered alternative to sandboxes for running coding agents, and Rivet Cloud, a managed serverless platform. RivetKit is open source (Apache-2.0), self-hostable on Postgres, the file system, or FoundationDB, with client SDKs for JavaScript, React, Rust, Swift and SwiftUI, a CLI, an OpenAPI-described gateway/inspector HTTP API and an AsyncAPI WebSocket protocol. Rivet is backed by Y Combinator and a16z Speedrun.
finops:
- has_sources: true
  method: derived
  name: Rivet Finops
  primary_unit: node / month
  service_category: ''
  slug: rivet-finops
  template: false
image: https://rivet.dev/favicon.ico
layout: provider
modified: '2026-10-06'
name: Rivet
nav: Providers
network: true
overview: 'Rivet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Actors API and Gateway API. Tagged areas include Company, Infrastructure, Actors, Stateful Compute, and AI Agents.


  The Rivet catalog on APIs.io includes 1 Spectral governance ruleset.


  Rivet''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Rivet Plans Pricing
  plan_count: 9
  slug: rivet-plans-pricing
- name: Rivet Price Estimates
  plan_count: 0
  slug: rivet-price-estimates
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Rivet API Rules
  rule_count: 32
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 3
  slug: rivet-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 44.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.27
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 34.4
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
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
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/rivet/rivet-2026-08-17T081626.png
security:
- kind: authentication
  name: Rivet Authentication
  slug: rivet-authentication
  summary_line: bearer/custom-token · 2 schemes
- kind: domain-security
  name: Rivet Domain Security
  slug: rivet-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: ai-agent
  slug: rivet-ai-agent
  url: https://artifacts.apis.io/rivet/skills/rivet-ai-agent.md
- name: chat-room
  slug: rivet-chat-room
  url: https://artifacts.apis.io/rivet/skills/rivet-chat-room.md
- name: rivetkit
  slug: rivet-rivetkit
  url: https://artifacts.apis.io/rivet/skills/rivet-rivetkit.md
slug: rivet
tags:
- Company
- Infrastructure
- Actors
- Stateful Compute
- AI Agents
- Real-Time
- Serverless
- Edge
- WebSocket
- Durable Execution
- Developer Tools
website: https://www.rivet.dev/
---
