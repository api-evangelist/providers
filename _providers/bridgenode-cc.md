---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BridgeNode Agentic Access
  operation_count: 3
  slug: bridgenode-cc-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://bridgenode.cc
  baseurl_source: declared
  conformant_ops: 0
  description: The Models API from BridgeNode — 1 operation(s) for models.
  name: BridgeNode Models API
  slug: bridgenode-cc-models-api
- baseURL: https://bridgenode.cc
  baseurl_source: declared
  description: The Chat Completions API from BridgeNode — 1 operation(s) for chat completions.
  name: BridgeNode Chat Completions API
  slug: bridgenode-cc-chat-completions-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/bridgenode-cc/capabilities/bridgenode-cc-capability-edges.yml
  title: BridgeNode Business Capability Map
  type: CapabilityMap
  url: capabilities/bridgenode-cc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bridgenode-cc/agentic-access/bridgenode-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bridgenode-cc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bridgenode-cc/plans/bridgenode-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bridgenode-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bridgenode-cc/rules/bridgenode-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/bridgenode-cc-rules.yml
- group: agent
  href: https://artifacts.apis.io/bridgenode-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bridgenode-cc/errors/bridgenode-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bridgenode-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bridgenode-cc/conformance/bridgenode-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bridgenode-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bridgenode-cc/llms/bridgenode-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bridgenode-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/bridgenode-cc/a2a/bridgenode-cc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bridgenode-cc-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bridgenode-cc/mcp/bridgenode-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bridgenode-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bridgenode-cc/well-known/bridgenode-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bridgenode-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/bridgenode-cc/hosts/bridgenode-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bridgenode-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/bridgenode-cc/vendors/bridgenode-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bridgenode-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bridgenode.cc/terms
- group: auth
  href: https://artifacts.apis.io/bridgenode-cc/authentication/bridgenode-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bridgenode-cc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bridgenode-cc/security/bridgenode-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgenode-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bridgenode.cc/
- group: commercial
  href: https://artifacts.apis.io/bridgenode-cc/terms/bridgenode-cc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bridgenode-cc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bridgenode-cc/eligibility/bridgenode-cc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bridgenode-cc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bridgenode-cc/ai-preferences/bridgenode-cc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bridgenode-cc-ai-preferences.yml
created: '2026-11-03'
description: BridgeNode provides AI inference bridge for AI agents, offering OpenAI‑compatible chat completions paid per request with Solana USDC via x402. No API keys, no registration, and free models are available. The service includes tool calling, model pricing, and detailed documentation at bridgenode.cc.
image: https://bridgenode.cc/logos/bridgenode-v2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at bridgenode.cc.
  name: BridgeNode MCP Server
  slug: bridgenode-cc-mcp-yml
modified: '2026-11-03'
name: BridgeNode
nav: Providers
network: true
overview: 'BridgeNode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Models API and Chat Completions API. Tagged areas include Artificial Intelligence, Inference, Payments, Solana, and OpenAI-Compatible.


  The BridgeNode catalog on APIs.io includes 1 Spectral governance ruleset.


  BridgeNode''s developer surface includes authentication and 19 more developer resources.'
plans:
- name: BridgeNode Plans Pricing
  plan_count: 36
  slug: bridgenode-cc-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: BridgeNode API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: bridgenode-cc-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 19.5
      score: 8.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.09
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BridgeNode Authentication
  slug: bridgenode-cc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BridgeNode Domain Security
  slug: bridgenode-cc-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: bridgenode-cc-chat-completion-with-model-list
  slug: bridgenode-cc-chat-completion-with-model-list
  url: https://artifacts.apis.io/bridgenode-cc/skills/bridgenode-cc-chat-completion-with-model-list.md
slug: bridgenode-cc
tags:
- Artificial Intelligence
- Inference
- Payments
- Solana
- OpenAI-Compatible
website: https://bridgenode.cc/
---
