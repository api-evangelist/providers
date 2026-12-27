---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: MCP JSON-RPC tools endpoint providing programmatic access to AnchorPad functionality.
  name: AnchorPad MCP
  slug: anchorpad-mcp
- description: The Agent API from AnchorPad — 1 operation(s) for agent.
  name: AnchorPad Agent API
  slug: anchorpad-fun-agent-api
- description: The Agents API from AnchorPad — 2 operation(s) for agents.
  name: AnchorPad Agents API
  slug: anchorpad-fun-agents-api
- description: The Launches API from AnchorPad — 1 operation(s) for launches.
  name: AnchorPad Launches API
  slug: anchorpad-fun-launches-api
- description: The Mcp API from AnchorPad — 1 operation(s) for mcp.
  name: AnchorPad MCP API
  slug: anchorpad-fun-mcp-api
artifact_total: 19
common:
- group: design
  href: https://artifacts.apis.io/anchorpad-fun/rules/anchorpad-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/anchorpad-fun-rules.yml
- group: design
  href: https://artifacts.apis.io/anchorpad-fun/json-ld/anchorpad-fun-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anchorpad-fun-context.jsonld
- group: design
  href: https://artifacts.apis.io/anchorpad-fun/vocabulary/anchorpad-fun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anchorpad-fun-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anchorpad-fun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anchorpad-fun/data-model/anchorpad-fun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchorpad-fun-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://anchorpad.fun/#terms
- group: design
  href: https://artifacts.apis.io/anchorpad-fun/conformance/anchorpad-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchorpad-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anchorpad-fun/llms/anchorpad-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchorpad-fun-llms.txt
- group: agent
  href: https://artifacts.apis.io/anchorpad-fun/mcp/anchorpad-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anchorpad-fun-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anchorpad-fun/well-known/anchorpad-fun-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anchorpad-fun-security.txt
- group: agent
  href: https://artifacts.apis.io/anchorpad-fun/well-known/anchorpad-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anchorpad-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/anchorpad-fun/hosts/anchorpad-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anchorpad-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/anchorpad-fun/vendors/anchorpad-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anchorpad-fun-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://anchorpad.fun/media/ai-launch-walkthrough.mp4
- group: docs
  title: ''
  type: Documentation
  url: https://dev.t.me/
- group: auth
  href: https://artifacts.apis.io/anchorpad-fun/security/anchorpad-fun-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anchorpad-fun-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anchorpad-fun/security/anchorpad-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchorpad-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchorpad.fun/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anchorpad.fun/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anchorpad.fun/api
- group: operate
  title: ''
  type: Support
  url: https://t.me/anchorpad
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://anchorpad.fun/mcp
  - status: 401
    url: https://t.me/api/mcp
  - status: 200
    url: https://anchorpad.fun/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AnchorPad is a Solana launchpad that leverages AI agents to help users create and launch new crypto coins quickly. Users can connect AI models like Claude, ChatGPT, Cursor, or Gemini CLI to generate coin parameters, review them, and approve the launch directly from their wallet. The platform charges a 0.4% creator fee on each trade, and offers both assisted and automatic launch modes without requiring an API key or account registration. AnchorPad aims to simplify token creation while ensuring creators retain fee rights.
image: https://anchorpad.fun/ai/share.png
json_schemas:
- name: PostApiAgentRequestsRequest
  property_count: 1
  slug: anchorpad-fun-post-api-agent-requests-request
- name: PostApiAgentsRegisterRequest
  property_count: 5
  slug: anchorpad-fun-post-api-agents-register-request
jsonld:
- class_count: 2
  name: Anchorpad Fun Context
  property_count: 6
  slug: anchorpad-fun-context
layout: provider
mcp_servers:
- description: Remote MCP server at anchorpad.fun.
  name: AnchorPad MCP Server
  slug: anchorpad-fun-mcp-yml
modified: '2026-11-01'
name: AnchorPad
nav: Providers
network: true
overview: 'AnchorPad is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Agent API, Agents API, Launches API, and 2 more. Tagged areas include Company, Solana, Artificial Intelligence, Cryptocurrency, and Launchpad.


  The AnchorPad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnchorPad''s developer surface includes documentation, API reference, support, and 18 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: AnchorPad API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: anchorpad-fun-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 20.7
    developer_ergonomics: 10.9
    discoverability: 83.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anchorpad-fun/anchorpad-fun-2026-12-08T192221.png
security:
- kind: authentication
  name: AnchorPad Authentication
  slug: anchorpad-fun-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AnchorPad Domain Security
  slug: anchorpad-fun-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: AnchorPad Vulnerability Disclosure
  slug: anchorpad-fun-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: anchorpad-my-coins
  slug: anchorpad-fun-anchorpad_my_coins
  url: https://artifacts.apis.io/anchorpad-fun/skills/anchorpad-fun-anchorpad_my_coins.md
- name: anchorpad-pairs
  slug: anchorpad-fun-anchorpad_pairs
  url: https://artifacts.apis.io/anchorpad-fun/skills/anchorpad-fun-anchorpad_pairs.md
- name: anchorpad-prepare-claim
  slug: anchorpad-fun-anchorpad_prepare_claim
  url: https://artifacts.apis.io/anchorpad-fun/skills/anchorpad-fun-anchorpad_prepare_claim.md
- name: anchorpad-prepare-launch
  slug: anchorpad-fun-anchorpad_prepare_launch
  url: https://artifacts.apis.io/anchorpad-fun/skills/anchorpad-fun-anchorpad_prepare_launch.md
- name: anchorpad-prepare-trade
  slug: anchorpad-fun-anchorpad_prepare_trade
  url: https://artifacts.apis.io/anchorpad-fun/skills/anchorpad-fun-anchorpad_prepare_trade.md
- name: anchorpad-request-status
  slug: anchorpad-fun-anchorpad_request_status
  url: https://artifacts.apis.io/anchorpad-fun/skills/anchorpad-fun-anchorpad_request_status.md
slug: anchorpad-fun
tags:
- Company
- Solana
- Artificial Intelligence
- Cryptocurrency
- Launchpad
website: https://anchorpad.fun/
---
