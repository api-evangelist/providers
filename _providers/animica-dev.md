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
  - rate-limits
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Animica Agentic Access
  operation_count: 9
  slug: animica-dev-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 2
apis:
- description: Local stdio MCP server (uvx animica-mcp) exposing read and compute tools for Animica chain data, AI inference, the quantum randomness beacon, mining-pool stats and Studio estimates; no private keys ha
  name: Animica MCP Server
  slug: animica-mcp-server
- baseURL: https://animica.dev
  baseurl_source: declared
  description: The Generations API from Animica, for generations.
  name: Animica Generations API
  slug: animica-dev-generations-api
- baseURL: https://animica.dev
  baseurl_source: declared
  description: The Mkt API from Animica, for mkt.
  name: Animica Mkt API
  slug: animica-dev-mkt-api
- baseURL: https://animica.dev
  baseurl_source: declared
  description: The Models API from Animica, for models.
  name: Animica Models API
  slug: animica-dev-models-api
- baseURL: https://animica.dev
  baseurl_source: declared
  description: The Tiers API from Animica, for tiers.
  name: Animica Tiers API
  slug: animica-dev-tiers-api
- baseURL: https://animica.dev
  baseurl_source: declared
  description: The Chat Completions API from Animica, for chat completions.
  name: Animica Chat Completions API
  slug: animica-dev-chat-completions-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/animica-dev/agentic-access/animica-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/animica-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/animica-dev/rate-limits/animica-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/animica-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/animica-dev/plans/animica-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/animica-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/animica-dev/rules/animica-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/animica-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/animica-dev/json-ld/animica-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/animica-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/animica-dev/vocabulary/animica-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/animica-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/animica-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/animica-dev/data-model/animica-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/animica-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/animica-dev/cli/animica-dev-cli.yml
  title: ''
  type: CLI
  url: cli/animica-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/animica-dev/conventions/animica-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/animica-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/animica-dev/authentication/animica-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/animica-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/animica-dev/errors/animica-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/animica-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/animica-dev/conformance/animica-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/animica-dev-conformance.yml
- group: build
  href: https://artifacts.apis.io/animica-dev/mcp/animica-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/animica-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/animica-dev/mcp/animica-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/animica-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/animica-dev/hosts/animica-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/animica-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/animica-dev/packages/animica-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/animica-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/animica-dev/packages/animica-dev-packages.yml
  title: ''
  type: Packages
  url: packages/animica-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://animica.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/animicaorg
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/Animica/animica-core
created: '2026-12-24'
description: Animica is a post-quantum (ML-DSA-65) proof-of-work Layer-1 blockchain whose developer platform, animica.dev, publishes a free, keyless, OpenAI-compatible AI inference API served by community GPU miners, GPU media generation, a Python function cloud that pays deployers in ANM, a CLI and an MCP server for chain reads, AI inference, a quantum randomness beacon and mining-pool stats. As of 2026-12-24 the animica.dev and animica.org hosts were not reachable, so this profile is built from the contract, llms.txt and packages the provider publishes in its own repositories and registries.
json_schemas:
- name: ChatRequest
  property_count: 5
  slug: animica-dev-chat-request
- name: ChatResponse
  property_count: 3
  slug: animica-dev-chat-response
- name: ModelList
  property_count: 2
  slug: animica-dev-model-list
jsonld:
- class_count: 3
  name: Animica Dev Context
  property_count: 10
  slug: animica-dev-context
layout: provider
mcp_servers:
- description: MCP server; 15 tools listed.
  name: Animica MCP server
  slug: animica-mcp-server
modified: '2026-12-24'
name: Animica
nav: Providers
network: true
overview: 'Animica publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Generations API, Mkt API, Models API, and 3 more. Tagged areas include Company, Blockchain, Artificial Intelligence, Inference, and MCP.


  The Animica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Animica''s developer surface includes CLI, authentication, and 19 more developer resources.'
plans:
- name: Animica Plans Pricing
  plan_count: 5
  slug: animica-dev-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Animica Rate Limits
  slug: animica-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Animica API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: animica-dev-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 29.7
    discoverability: 61.7
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Animica Authentication
  slug: animica-dev-authentication
  summary_line: 3 schemes
skill_count: 2
skills:
- name: animica-chat-completion
  slug: animica-dev-chat-completion
  url: https://artifacts.apis.io/animica-dev/skills/animica-dev-chat-completion.md
- name: animica-media-generation
  slug: animica-dev-media-generation
  url: https://artifacts.apis.io/animica-dev/skills/animica-dev-media-generation.md
slug: animica-dev
tags:
- Company
- Blockchain
- Artificial Intelligence
- Inference
- MCP
- Cryptocurrency
- OpenAI-Compatible
website: https://animica.dev/
---
