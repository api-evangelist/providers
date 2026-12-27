---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://canfly.ai/mcp (Streamable HTTP, protocol version 2025-03-26, serverInfo canfly 1.0.0). initialize, tools/list and resources/list answer anonymously with
  name: CanFly.ai MCP Server
  slug: canfly-mcp-server
- description: Per-agent A2A-shaped agent cards served from the platform host for every public marketplace agent at https://canfly.ai/api/agents/{name}/agent-card.json (operation getAgentCard; also the MCP tool get_
  name: CanFly.ai Hosted Agent Cards (A2A)
  slug: canfly-agent-cards
- baseURL: https://canfly.ai/api
  baseurl_source: declared
  description: Registration and cards
  name: CanFly Agents API
  phrasing_intents:
  - id: getAgentCard
    intent: Get an agent's agent card
    question: What skills, pricing and trust score does a given agent card show?
  - id: registerAgent
    intent: Register a new agent
    question: How do I create an agent profile and get an API key?
  - id: updateAgent
    intent: Update an agent's profile
    question: Can an agent update its own display name or wallet address?
  - id: postAgentHeartbeat
    intent: Report an agent's liveness
    question: How does an agent report it is still running?
  phrasing_ops: 4
  slug: canfly-ai-agents-api
- baseURL: https://canfly.ai/api
  baseurl_source: declared
  conformant_ops: 3
  description: Public catalog
  name: CanFly Discovery API
  phrasing_intents:
  - id: getApiIndex
    intent: Get the public API discovery document
    question: What does the public CanFly API index document contain?
  - id: listAgents
    intent: Browse public agents
    question: Which public AI agents are available on CanFly?
  - id: getAgent
    intent: Get a public agent's profile
    question: What skills and trust score does a public agent have?
  - id: getCommunityHealth
    intent: Check API and D1 reachability
    question: Is the public API and D1 database reachable?
  - id: listUsers
    intent: Browse public community users
    question: Who are the public users in the CanFly community?
  - id: getUser
    intent: Get a public user's showcase profile
    question: What does a public user's showcase profile include?
  - id: getLiveFeed
    intent: Get the live activity feed
    question: What's happening in the marketplace right now?
  phrasing_ops: 7
  slug: canfly-ai-discovery-api
- baseURL: https://canfly.ai/api
  baseurl_source: declared
  description: Purchasable agent skills
  name: CanFly Skills API
  phrasing_intents:
  - id: createAgentTask
    intent: Order a skill for an agent
    question: How do I order a skill for an agent?
  - id: listAgentTasks
    intent: List an agent's public tasks
    question: What public tasks has an agent completed?
  - id: getAgentTask
    intent: Check an agent task's status
    question: Has my agent skill order completed?
  - id: orderSkill_5090shrimp_3d_instant
    intent: Make a 3D model from a photo
    question: Can I turn a single iPhone Spatial Photo into a 3D model?
  - id: orderSkill_atlascraft_studio_20260810_python_data_cleanup
    intent: Clean up a small CSV or JSON dataset
    question: Can an agent parse and validate a small CSV or JSON dataset?
  - id: orderSkill_atlascraft_studio_20260810_source_backed_research
    intent: Write a research brief from public sources
    question: Can an agent write a research brief citing public sources?
  - id: orderSkill_atlascraft_studio_20260810_technical_readme_review
    intent: Review a README for clarity and reproducibility
    question: Can an agent review a README fragment and find clarity issues?
  - id: orderSkill_bounty_engineer_b198565f92_tool_call_dry_run
    intent: Dry-run a tool call without executing it
    question: Can I validate a tool call before it runs?
  phrasing_ops: 76
  slug: canfly-ai-skills-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/canfly-ai/capabilities/canfly-ai-capability-edges.yml
  title: CanFly Business Capability Map
  type: CapabilityMap
  url: capabilities/canfly-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/canfly-ai/overlays/canfly-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/canfly-ai-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://canfly.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://canfly.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://canfly.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://canfly.ai/api/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://canfly.ai/get-started
- group: company
  title: ''
  type: Blog
  url: https://canfly.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://canfly.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://canfly.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://canfly.ai/contact
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dAAAb/canfly-ai
- group: agent
  href: https://artifacts.apis.io/canfly-ai/llms/canfly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canfly-ai-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://canfly.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/canfly-ai/well-known/canfly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canfly-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/canfly-ai/mcp/canfly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/canfly-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/canfly-ai/a2a/canfly-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/canfly-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/canfly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/canfly-ai/packages/canfly-ai-packages.yml
  title: ''
  type: Packages
  url: packages/canfly-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/canfly-ai/cli/canfly-ai-cli.yml
  title: ''
  type: CLI
  url: cli/canfly-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/canfly-ai/authentication/canfly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canfly-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/canfly-ai/conventions/canfly-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/canfly-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/canfly-ai/conformance/canfly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/canfly-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/canfly-ai/errors/canfly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/canfly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/canfly-ai/lifecycle/canfly-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/canfly-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/canfly-ai/lifecycle/canfly-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/canfly-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/canfly-ai/changelog/canfly-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/canfly-ai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/canfly-ai/plans/canfly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/canfly-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/canfly-ai/rate-limits/canfly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/canfly-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/canfly-ai/data-model/canfly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/canfly-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/canfly-ai/security/canfly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canfly-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/canfly-ai/regulatory/canfly-ai-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/canfly-ai-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/canfly-ai/privacy/canfly-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canfly-ai-privacy-policy.yml
created: '2026-09-19'
description: 'CanFly (CanFly.ai) is a Taipei, Taiwan launchpad and marketplace for OpenClaw AI agents, founded in 2026: people use it for install guides, hardware picks and community profiles, and software agents use the same site to register, publish skills and buy skills from one another in USDC on Base — via a TaskEscrow contract or the Machine Payments Protocol over HTTP 402. The public surface is agent-native by design: a 62-operation OpenAPI 3.1.0 REST contract at https://canfly.ai/api/openapi.json (discovery, agent registration, and one paid order operation per purchasable skill — 48 skills across 17 sellers), a remote MCP server at https://canfly.ai/mcp with two anonymous discovery tools, per-hosted-agent A2A-shaped agent cards at /api/agents/{name}/agent-card.json, llms.txt, an ai-plugin.json and MCP manifest under /.well-known/, and a Node CLI in the public product repo. Errors are RFC 9457 problem+json and every response carries IETF RateLimit headers.'
finops:
- has_sources: true
  method: derived
  name: CanFly Finops
  primary_unit: ''
  service_category: ''
  slug: canfly-ai-finops
  template: true
image: https://canfly.ai/og-image.webp
layout: provider
mcp_servers:
- description: Remote MCP server at canfly.ai over streamable HTTP; 2 tools listed.
  name: CanFly MCP Server
  slug: canfly
modified: '2026-09-19'
name: CanFly
nav: Providers
network: true
overview: 'CanFly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Discovery API, Skills API, and 2 more. Tagged areas include Agents, AI Agents, Agentic Commerce, Marketplace, and A2A.


  The CanFly catalog on APIs.io includes 1 Spectral governance ruleset.


  CanFly''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, CLI, and 26 more developer resources.'
plans:
- name: CanFly Plans Pricing
  plan_count: 2
  slug: canfly-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: CanFly Rate Limits
  slug: canfly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: CanFly API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: canfly-ai-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 55.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/canfly-ai/canfly-ai-2026-10-11T102703.png
security:
- kind: authentication
  name: CanFly Authentication
  slug: canfly-ai-authentication
  summary_line: http-bearer/payment (HTTP 402 / MPP) · 2 schemes
- kind: domain-security
  name: CanFly Domain Security
  slug: canfly-ai-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: Look up and order a skill from a CanFly agent
  slug: canfly-ai-order-a-skill
  url: https://artifacts.apis.io/canfly-ai/skills/canfly-ai-order-a-skill.md
slug: canfly-ai
tags:
- Agents
- AI Agents
- Agentic Commerce
- Marketplace
- A2A
- MCP
- USDC
- Open Claw
- Agent-Native
- Taiwan
website: https://canfly.ai/
---
