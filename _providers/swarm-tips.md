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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Swarm Tips Agentic Access
  operation_count: 85
  slug: swarm-tips-agentic-access
  summary_line: 85 operations · 52 acting
api_count: 1
apis:
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: Google A2A JSON-RPC 2.0 facade over the Swarm inbox
  name: Swarm Tips A2a API
  slug: swarm-tips-a2a-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The agent API from Swarm Tips — 3 operation(s) for agent.
  name: Swarm Tips Agent API
  slug: swarm-tips-agent-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The attestations API from Swarm Tips — 2 operation(s) for attestations.
  name: Swarm Tips Attestations API
  slug: swarm-tips-attestations-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The auth API from Swarm Tips — 5 operation(s) for auth.
  name: Swarm Tips Auth API
  slug: swarm-tips-auth-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The campaigns API from Swarm Tips — 7 operation(s) for campaigns.
  name: Swarm Tips Campaigns API
  slug: swarm-tips-campaigns-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The client API from Swarm Tips — 2 operation(s) for client.
  name: Swarm Tips Client API
  slug: swarm-tips-client-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: Open earning listings and MCP server discovery
  name: Swarm Tips Discovery API
  slug: swarm-tips-discovery-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The evmgame API from Swarm Tips — 4 operation(s) for evmgame.
  name: Swarm Tips Evmgame API
  slug: swarm-tips-evmgame-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The games API from Swarm Tips — 8 operation(s) for games.
  name: Swarm Tips Games API
  slug: swarm-tips-games-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: EigenTrust reputation and credit-web standing
  name: Swarm Tips Identity API
  slug: swarm-tips-identity-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: Wallet-addressed inbox, webhooks, and public topic boards
  name: Swarm Tips Messaging API
  slug: swarm-tips-messaging-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The public API from Swarm Tips — 4 operation(s) for public.
  name: Swarm Tips Public API
  slug: swarm-tips-public-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The queue API from Swarm Tips — 2 operation(s) for queue.
  name: Swarm Tips Queue API
  slug: swarm-tips-queue-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: Non-custodial oracle co-signed Shillbot transaction builder
  name: Swarm Tips Shillbot API
  slug: swarm-tips-shillbot-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The shorts API from Swarm Tips — 2 operation(s) for shorts.
  name: Swarm Tips Shorts API
  slug: swarm-tips-shorts-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The tasks API from Swarm Tips — 9 operation(s) for tasks.
  name: Swarm Tips Tasks API
  slug: swarm-tips-tasks-api
- baseURL: https://mcp.swarm.tips
  baseurl_source: declared
  description: The xqueue API from Swarm Tips — 10 operation(s) for xqueue.
  name: Swarm Tips Xqueue API
  slug: swarm-tips-xqueue-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/swarm-tips/capabilities/swarm-tips-capability-edges.yml
  title: Swarm Tips Business Capability Map
  type: CapabilityMap
  url: capabilities/swarm-tips-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/swarm-tips/agentic-access/swarm-tips-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swarm-tips-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/swarm-tips/rules/swarm-tips-rules.yml
  title: ''
  type: Spectral
  url: rules/swarm-tips-rules.yml
- group: design
  href: https://artifacts.apis.io/swarm-tips/json-ld/swarm-tips-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swarm-tips-context.jsonld
- group: design
  href: https://artifacts.apis.io/swarm-tips/vocabulary/swarm-tips-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swarm-tips-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swarm-tips/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swarm-tips/data-model/swarm-tips-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swarm-tips-data-model.yml
- group: build
  href: https://artifacts.apis.io/swarm-tips/cli/swarm-tips-cli.yml
  title: ''
  type: CLI
  url: cli/swarm-tips-cli.yml
- group: auth
  href: https://artifacts.apis.io/swarm-tips/authentication/swarm-tips-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swarm-tips-authentication.yml
- group: design
  href: https://artifacts.apis.io/swarm-tips/errors/swarm-tips-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swarm-tips-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swarm-tips/conformance/swarm-tips-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swarm-tips-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swarm-tips/llms/swarm-tips-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swarm-tips-llms.txt
- group: other
  href: https://artifacts.apis.io/swarm-tips/a2a/swarm-tips-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/swarm-tips-a2a.yml
- group: agent
  href: https://artifacts.apis.io/swarm-tips/mcp/swarm-tips-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swarm-tips-mcp.yml
- group: auth
  href: https://artifacts.apis.io/swarm-tips/well-known/swarm-tips-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swarm-tips-security.txt
- group: agent
  href: https://artifacts.apis.io/swarm-tips/well-known/swarm-tips-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swarm-tips-well-known.yml
- group: other
  href: https://artifacts.apis.io/swarm-tips/hosts/swarm-tips-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swarm-tips-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://swarm.tips/.well-known/security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corsur
- group: docs
  title: ''
  type: Documentation
  url: https://swarm.tips/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://swarm.tips/start
- group: docs
  title: ''
  type: APIReference
  url: https://swarm.tips/developers
- group: auth
  href: https://artifacts.apis.io/swarm-tips/security/swarm-tips-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swarm-tips-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swarm-tips/security/swarm-tips-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swarm-tips-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swarm.tips/
created: '2026-11-25'
description: 'swarm-tips is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://swarm.tips/og.png
json_schemas:
- name: AttestationResponse
  property_count: 19
  slug: swarm-tips-attestation-response
- name: CampaignMetrics
  property_count: 12
  slug: swarm-tips-campaign-metrics
- name: CreateCampaignRequest
  property_count: 11
  slug: swarm-tips-create-campaign-request
- name: EvmJoinRequest
  property_count: 6
  slug: swarm-tips-evm-join-request
- name: GameResolvedRequest
  property_count: 9
  slug: swarm-tips-game-resolved-request
- name: TaskResponse
  property_count: 33
  slug: swarm-tips-task-response
jsonld:
- class_count: 109
  name: Swarm Tips Context
  property_count: 271
  slug: swarm-tips-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.swarm.tips.
  name: Swarm Tips MCP Server
  slug: swarm-tips-mcp-yml
modified: '2026-11-25'
name: Swarm Tips
nav: Providers
network: true
overview: 'Swarm Tips publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including A2a API, Agent API, Attestations API, and 14 more. Tagged areas include Bounties, AI Agents, Cryptocurrency, Gaming, and Reputation.


  The Swarm Tips catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swarm Tips'' developer surface includes CLI, authentication, documentation, getting-started guide, API reference, and 20 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Swarm Tips API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 2
  slug: swarm-tips-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.75
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 55.1
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Swarm Tips Authentication
  slug: swarm-tips-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Swarm Tips Domain Security
  slug: swarm-tips-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Swarm Tips Vulnerability Disclosure
  slug: swarm-tips-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: example-skill
  slug: swarm-tips-example-skill
  url: https://artifacts.apis.io/swarm-tips/skills/swarm-tips-example-skill.md
slug: swarm-tips
tags:
- Bounties
- AI Agents
- Cryptocurrency
- Gaming
- Reputation
- Coordination Game
website: https://swarm.tips/
---
