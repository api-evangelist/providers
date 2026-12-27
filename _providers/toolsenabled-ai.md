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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: ToolsEnabled Agentic Access
  operation_count: 30
  slug: toolsenabled-ai-agentic-access
  summary_line: 30 operations · 12 acting
api_count: 2
apis:
- description: 'Hosted Streamable HTTP MCP server for ToolsEnabled Agent Jobs: cleanroom cold-reader verification with signed receipts, offer discovery and quotes, key claim, balance and usage, receipts, workspace fi'
  name: TESI MCP Server
  slug: tesi-mcp-server
- description: 'Rent a private GPU by the minute with an open model loaded: list offers and models without sign-in, device sign-in for a bearer token, place and poll orders, extend and stop rentals, and top up the ba'
  name: ToolsEnabled GPU API
  slug: gpu-api
- description: 'MCP server for HALO, a directory of open-source and mathematics (Lean 4) projects that welcome help from people and their agents: search projects and tasks, get task packets and run preflight checks. '
  name: HALO MCP Server
  slug: halo-mcp-server
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Agents API from ToolsEnabled, for agents.
  name: ToolsEnabled Agents API
  slug: toolsenabled-ai-agents-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Ask API from ToolsEnabled, for ask.
  name: ToolsEnabled Ask API
  slug: toolsenabled-ai-ask-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Balance API from ToolsEnabled, for balance.
  name: ToolsEnabled Balance API
  slug: toolsenabled-ai-balance-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Chat API from ToolsEnabled, for chat.
  name: ToolsEnabled Chat API
  slug: toolsenabled-ai-chat-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Cost Example API from ToolsEnabled, for cost example.
  name: ToolsEnabled Cost Example API
  slug: toolsenabled-ai-cost-example-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Files API from ToolsEnabled, for files.
  name: ToolsEnabled Files API
  slug: toolsenabled-ai-files-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Keys API from ToolsEnabled, for keys.
  name: ToolsEnabled Keys API
  slug: toolsenabled-ai-keys-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Mcp API from ToolsEnabled, for mcp.
  name: ToolsEnabled MCP API
  slug: toolsenabled-ai-mcp-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Quickstart API from ToolsEnabled, for quickstart.
  name: ToolsEnabled Quickstart API
  slug: toolsenabled-ai-quickstart-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Request Check API from ToolsEnabled, for request check.
  name: ToolsEnabled Request Check API
  slug: toolsenabled-ai-request-check-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Starting Credit API from ToolsEnabled, for starting credit.
  name: ToolsEnabled Starting Credit API
  slug: toolsenabled-ai-starting-credit-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The ToolsEnabled Agent Jobs API from ToolsEnabled, for toolsenabled agent jobs.
  name: ToolsEnabled ToolsEnabled Agent Jobs API
  slug: toolsenabled-ai-toolsenabled-agent-jobs-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Turns API from ToolsEnabled, for turns.
  name: ToolsEnabled Turns API
  slug: toolsenabled-ai-turns-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Usage API from ToolsEnabled, for usage.
  name: ToolsEnabled Usage API
  slug: toolsenabled-ai-usage-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Work API from ToolsEnabled, for work.
  name: ToolsEnabled Work API
  slug: toolsenabled-ai-work-api
- baseURL: https://toolsenabled.ai/api/v1/agents
  baseurl_source: declared
  description: The Top Up API from ToolsEnabled, for top up.
  name: ToolsEnabled Top Up API
  slug: toolsenabled-ai-top-up-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/toolsenabled-ai/agentic-access/toolsenabled-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolsenabled-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/toolsenabled-ai/rate-limits/toolsenabled-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toolsenabled-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toolsenabled-ai/plans/toolsenabled-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toolsenabled-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/rules/toolsenabled-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/toolsenabled-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/json-ld/toolsenabled-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolsenabled-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/vocabulary/toolsenabled-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolsenabled-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/toolsenabled-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/data-model/toolsenabled-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolsenabled-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/toolsenabled-ai/cli/toolsenabled-ai-cli.yml
  title: ''
  type: CLI
  url: cli/toolsenabled-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/conventions/toolsenabled-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/toolsenabled-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/conventions/toolsenabled-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toolsenabled-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ToolsEnabled/teharness/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/toolsenabled-ai/authentication/toolsenabled-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toolsenabled-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toolsenabled-ai/scopes/toolsenabled-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toolsenabled-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/lifecycle/toolsenabled-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toolsenabled-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/errors/toolsenabled-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolsenabled-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toolsenabled-ai/conformance/toolsenabled-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolsenabled-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolsenabled-ai/llms/toolsenabled-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolsenabled-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/toolsenabled-ai/a2a/toolsenabled-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/toolsenabled-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/toolsenabled-ai/mcp/toolsenabled-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/toolsenabled-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/toolsenabled-ai/well-known/toolsenabled-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toolsenabled-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/toolsenabled-ai/well-known/toolsenabled-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolsenabled-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolsenabled-ai/hosts/toolsenabled-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toolsenabled-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/toolsenabled-ai/integrations/toolsenabled-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/toolsenabled-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/toolsenabled-ai/packages/toolsenabled-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/toolsenabled-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/toolsenabled-ai/packages/toolsenabled-ai-packages.yml
  title: ''
  type: Packages
  url: packages/toolsenabled-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/toolsenabled-ai/security/toolsenabled-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toolsenabled-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toolsenabled-ai/security/toolsenabled-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolsenabled-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolsenabled.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://toolsenabled.ai/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://toolsenabled.ai/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ToolsEnabled
- group: operate
  title: ''
  type: Support
  url: https://toolsenabled.ai/feedback/
- group: start
  title: ''
  type: SignUp
  url: https://toolsenabled.ai/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolsenabled.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolsenabled.ai/legal/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://toolsenabled.ai/legal/privacy/
created: '2026-12-24'
description: 'ToolsEnabled, Inc. (Lewes, Delaware) builds agent infrastructure: TESI, a cleanroom verifier and agent computer exposed as a remote MCP server and a REST Agent Jobs API for ordering finished work (websites, web apps, MCP servers, data reports) that agents build and check against acceptance criteria, paid from a prepaid key; private GPU rentals with an open model preloaded via the GPU API; and free apps - Instance Manager, TESolo and the source-available TEHarness terminal harness that runs Claude Code, Codex, Gemini and Grok side by side. It also runs HALO, a directory of open-source and Lean 4 projects that welcome AI agents.'
image: https://toolsenabled.ai/assets/og-card-v2.png
json_schemas:
- name: CostExample
  property_count: 9
  slug: toolsenabled-ai-cost-example
- name: DiscoveryQuickstart
  property_count: 29
  slug: toolsenabled-ai-discovery-quickstart
- name: Offer
  property_count: 14
  slug: toolsenabled-ai-offer
- name: TopupPlan
  property_count: 11
  slug: toolsenabled-ai-topup-plan
- name: TurnReceipt
  property_count: 15
  slug: toolsenabled-ai-turn-receipt
- name: TurnRequest
  property_count: 6
  slug: toolsenabled-ai-turn-request
jsonld:
- class_count: 55
  name: Toolsenabled Ai Context
  property_count: 224
  slug: toolsenabled-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at toolsenabled.ai requiring an API key; 22 tools listed.
  name: ToolsEnabled TESI MCP server
  slug: toolsenabled-tesi-mcp-server
modified: '2026-12-24'
name: ToolsEnabled
nav: Providers
network: true
overview: 'ToolsEnabled publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Agents API, Ask API, Balance API, and 16 more. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and GPU Cloud.


  The ToolsEnabled catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToolsEnabled''s developer surface includes CLI, authentication, documentation, pricing, support, signup flow, and 31 more developer resources.'
plans:
- name: ToolsEnabled Plans Pricing
  plan_count: 9
  slug: toolsenabled-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: ToolsEnabled Rate Limits
  slug: toolsenabled-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ToolsEnabled API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 8
  slug: toolsenabled-ai-rules
scopes:
- name: ToolsEnabled Scopes
  scope_count: 9
  slug: toolsenabled-ai-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.0
      facet: regulatory
      mean: 19.5
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.82
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ToolsEnabled Authentication
  slug: toolsenabled-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ToolsEnabled Domain Security
  slug: toolsenabled-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ToolsEnabled Vulnerability Disclosure
  slug: toolsenabled-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: fund-and-monitor-agent-key
  slug: toolsenabled-ai-fund-and-monitor-agent-key
  url: https://artifacts.apis.io/toolsenabled-ai/skills/toolsenabled-ai-fund-and-monitor-agent-key.md
- name: order-agent-work
  slug: toolsenabled-ai-order-agent-work
  url: https://artifacts.apis.io/toolsenabled-ai/skills/toolsenabled-ai-order-agent-work.md
slug: toolsenabled-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- GPU Cloud
- Developer Tools
- Agentic Payments
website: https://toolsenabled.ai/
---
