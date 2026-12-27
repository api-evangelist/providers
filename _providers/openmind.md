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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified chat-completions endpoint that proxies multiple LLM providers (OpenAI, Anthropic via OpenRouter, Google Gemini, X.AI, DeepSeek, NEAR.AI) through a single OpenAI-compatible interface authentica
  name: OpenMind LLM API
  slug: openmind-llm-api
- description: Account and API-key management API (create/delete/list keys, account OMCU balance) at api.openmind.com/api/core, authenticated with a Clerk-issued JWT bearer token.
  name: OpenMind Core API
  slug: openmind-core-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://openmind.com/blog/
- group: company
  title: ''
  type: Website
  url: https://openmind.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.openmind.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openmind.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openmind.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openmind.com/developing/1_get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.openmind.com/api-reference/api_pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.openmind.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@openmind.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenMind
- group: agent
  href: https://artifacts.apis.io/openmind/llms/openmind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openmind-llms.txt
- group: build
  href: https://artifacts.apis.io/openmind/packages/openmind-packages.yml
  title: ''
  type: Packages
  url: packages/openmind-packages.yml
- group: build
  href: https://artifacts.apis.io/openmind/packages/openmind-packages.yml
  title: ''
  type: SDKs
  url: packages/openmind-packages.yml
- group: build
  href: https://artifacts.apis.io/openmind/cli/openmind-cli.yml
  title: ''
  type: CLI
  url: cli/openmind-cli.yml
- group: agent
  href: https://artifacts.apis.io/openmind/mcp/openmind-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/openmind-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openmind/authentication/openmind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openmind-authentication.yml
- group: design
  href: https://artifacts.apis.io/openmind/conventions/openmind-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openmind-conventions.yml
- group: design
  href: https://artifacts.apis.io/openmind/errors/openmind-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openmind-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openmind/lifecycle/openmind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openmind-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/openmind/changelog/openmind-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openmind-changelog.yml
- group: design
  href: https://artifacts.apis.io/openmind/conformance/openmind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openmind-conformance.yml
- group: design
  href: https://artifacts.apis.io/openmind/data-model/openmind-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openmind-data-model.yml
- group: start
  href: https://artifacts.apis.io/openmind/sandbox/openmind-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/openmind-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/openmind/rate-limits/openmind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openmind-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openmind/plans/openmind-plans.yml
  title: ''
  type: Plans
  url: plans/openmind-plans.yml
- group: agent
  href: https://artifacts.apis.io/openmind/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/openmind/security/openmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmind-domain-security.yml
created: '2026-07-17'
description: OpenMind builds open-source software that makes robots useful. Its flagship product, OM1, is a modular AI Hardware Abstraction Layer (HAL) and agent runtime for robots that unifies perception, LLM reasoning, and action across hardware platforms such as the Unitree Go2 quadruped, Unitree G1 humanoid, TurtleBot4, Raspberry Pi, and Tesla. OpenMind operates a cloud API at api.openmind.com that provides a unified multi-provider LLM endpoint (OpenAI, Anthropic via OpenRouter, Google Gemini, X.AI, DeepSeek, NEAR.AI), speech services (Google/ElevenLabs ASR, ElevenLabs/Riva TTS), a ViLA vision-language model, and account/API-key management. Usage is metered in OMCU (OpenMind Computational Units) across free, standard, builder, pro, and enterprise plans. Premium REST APIs (Orchestrator and Nav2) provide remote SLAM, navigation, patrol, docking, and map management for the OM1 ROS2 SDK. OpenMind is backed by Pantera Capital and also develops the FABRIC decentralized robot coordination layer
  and Asimov blockchain-based governance for robots.
image: https://openmind.com/logo.png
layout: provider
modified: '2026-10-06'
name: OpenMind
nav: Providers
network: true
overview: 'OpenMind is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Robotics, Robots, and Artificial Intelligence.


  OpenMind''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: OpenMind Plans
  plan_count: 6
  slug: openmind-plans
random_paper: 18
rate_limits:
- limit_count: 5
  name: OpenMind Rate Limits
  slug: openmind-rate-limits
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 35.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 34.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openmind/openmind-2026-08-07T190620.png
security:
- kind: authentication
  name: OpenMind Authentication
  slug: openmind-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: OpenMind Domain Security
  slug: openmind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run a multi-provider LLM chat completion
  slug: openmind-llm-chat
  url: https://artifacts.apis.io/openmind/skills/openmind-llm-chat.md
- name: Manage OpenMind API keys and balance
  slug: openmind-manage-api-keys
  url: https://artifacts.apis.io/openmind/skills/openmind-manage-api-keys.md
- name: Map and navigate a robot with the OM1 ROS2 SDK
  slug: openmind-robot-navigation
  url: https://artifacts.apis.io/openmind/skills/openmind-robot-navigation.md
slug: openmind
tags:
- Company
- Cryptocurrency
- Robotics
- Robots
- Artificial Intelligence
- Agents
- LLM
- ROS 2
- Machine Learning
- Autonomy
website: https://openmind.com/
---
