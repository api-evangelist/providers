---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 6
  name: HarnessRouter Agentic Access
  operation_count: 161
  slug: harnessrouter-agentic-access
  summary_line: 161 operations · 79 acting · 6 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Agent Types API from HarnessRouter, for agent types.
  name: HarnessRouter Agent Types API
  slug: harnessrouter-agent-types-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Arenas API from HarnessRouter, for arenas.
  name: HarnessRouter Arenas API
  slug: harnessrouter-arenas-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Balance API from HarnessRouter, for balance.
  name: HarnessRouter Balance API
  slug: harnessrouter-balance-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Bases API from HarnessRouter, for bases.
  name: HarnessRouter Bases API
  slug: harnessrouter-bases-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Connect API from HarnessRouter, for connect.
  name: HarnessRouter Connect API
  slug: harnessrouter-connect-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Containers API from HarnessRouter, for containers.
  name: HarnessRouter Containers API
  slug: harnessrouter-containers-api
- baseURL: https://your-uhp-server
  baseurl_source: declared
  description: Protocol version and capability discovery (conformance class Core)
  name: HarnessRouter Discovery API
  slug: harnessrouter-discovery-api
- baseURL: https://your-uhp-server
  baseurl_source: declared
  description: A project's files and installed dependencies, built once and read by every session that names it (optional capability `environments`).
  name: HarnessRouter Environments API
  slug: harnessrouter-environments-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Files API from HarnessRouter, for files.
  name: HarnessRouter Files API
  slug: harnessrouter-files-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Harnesses API from HarnessRouter, for harnesses.
  name: HarnessRouter Harnesses API
  slug: harnessrouter-harnesses-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Integrations API from HarnessRouter, for integrations.
  name: HarnessRouter Integrations API
  slug: harnessrouter-integrations-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Kits API from HarnessRouter, for kits.
  name: HarnessRouter Kits API
  slug: harnessrouter-kits-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Mcp Secrets API from HarnessRouter, for mcp secrets.
  name: HarnessRouter Mcp Secrets API
  slug: harnessrouter-mcp-secrets-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Mcp Test API from HarnessRouter, for mcp test.
  name: HarnessRouter Mcp Test API
  slug: harnessrouter-mcp-test-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Me API from HarnessRouter, for me.
  name: HarnessRouter Me API
  slug: harnessrouter-me-api
- baseURL: https://your-uhp-server
  baseurl_source: declared
  description: Packages of tools and skills installed into a harness (capability `plugins`)
  name: HarnessRouter Memories API
  slug: harnessrouter-memories-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Models API from HarnessRouter, for models.
  name: HarnessRouter Models API
  slug: harnessrouter-models-api
- baseURL: https://your-uhp-server
  baseurl_source: declared
  description: Packages of tools and skills installed into a harness (optional capability `plugins`).
  name: HarnessRouter Plugins API
  slug: harnessrouter-plugins-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Responses API from HarnessRouter, for responses.
  name: HarnessRouter Responses API
  slug: harnessrouter-responses-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Sessions API from HarnessRouter, for sessions.
  name: HarnessRouter Sessions API
  slug: harnessrouter-sessions-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Storage API from HarnessRouter, for storage.
  name: HarnessRouter Storage API
  slug: harnessrouter-storage-api
- baseURL: https://your-uhp-server
  baseurl_source: declared
  description: Running work and reading results
  name: HarnessRouter Tasks API
  slug: harnessrouter-tasks-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Traces API from HarnessRouter, for traces.
  name: HarnessRouter Traces API
  slug: harnessrouter-traces-api
- baseURL: https://api.harnessrouter.ai
  baseurl_source: declared
  description: The Uhp API from HarnessRouter, for uhp.
  name: HarnessRouter Uhp API
  slug: harnessrouter-uhp-api
artifact_total: 50
common:
- group: agent
  href: https://artifacts.apis.io/harnessrouter/agentic-access/harnessrouter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harnessrouter-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/harnessrouter/rate-limits/harnessrouter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harnessrouter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harnessrouter/plans/harnessrouter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harnessrouter-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/rules/harnessrouter-rules.yml
  title: ''
  type: Spectral
  url: rules/harnessrouter-rules.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/json-ld/harnessrouter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harnessrouter-context.jsonld
- group: design
  href: https://artifacts.apis.io/harnessrouter/vocabulary/harnessrouter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harnessrouter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/harnessrouter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/data-model/harnessrouter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harnessrouter-data-model.yml
- group: build
  href: https://artifacts.apis.io/harnessrouter/cli/harnessrouter-cli.yml
  title: ''
  type: CLI
  url: cli/harnessrouter-cli.yml
- group: operate
  href: https://artifacts.apis.io/harnessrouter/changelog/harnessrouter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/harnessrouter-changelog.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/conventions/harnessrouter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/harnessrouter-conventions.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/conventions/harnessrouter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harnessrouter-conventions.yml
- group: operate
  href: https://artifacts.apis.io/harnessrouter/lifecycle/harnessrouter-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/harnessrouter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/lifecycle/harnessrouter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harnessrouter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/errors/harnessrouter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harnessrouter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harnessrouter/conformance/harnessrouter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harnessrouter-conformance.yml
- group: other
  href: https://artifacts.apis.io/harnessrouter/overlays/harnessrouter-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/harnessrouter-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/harnessrouter/llms/harnessrouter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harnessrouter-llms.txt
- group: build
  href: https://artifacts.apis.io/harnessrouter/mcp/harnessrouter-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/harnessrouter-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/harnessrouter/mcp/harnessrouter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harnessrouter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harnessrouter/well-known/harnessrouter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harnessrouter-well-known.yml
- group: other
  href: https://artifacts.apis.io/harnessrouter/hosts/harnessrouter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harnessrouter-hosts.yml
- group: build
  href: https://artifacts.apis.io/harnessrouter/integrations/harnessrouter-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/harnessrouter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/harnessrouter/vendors/harnessrouter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harnessrouter-vendors.yml
- group: build
  href: https://artifacts.apis.io/harnessrouter/packages/harnessrouter-packages.yml
  title: ''
  type: SDKs
  url: packages/harnessrouter-packages.yml
- group: build
  href: https://artifacts.apis.io/harnessrouter/packages/harnessrouter-packages.yml
  title: ''
  type: Packages
  url: packages/harnessrouter-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.harnessrouter.ai`
- group: auth
  href: https://artifacts.apis.io/harnessrouter/authentication/harnessrouter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harnessrouter-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://harnessrouter.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://harnessrouter.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://harnessrouter.ai/docs/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://app.harnessrouter.ai/quickstart
- group: start
  title: ''
  type: Sandbox
  url: https://harnessrouter.ai/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://harnessrouter.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://harnessrouter.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://community.harnessrouter.ai/
- group: operate
  title: ''
  type: Roadmap
  url: https://community.harnessrouter.ai/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HarnessRouter
- group: start
  title: ''
  type: Login
  url: https://app.harnessrouter.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.harnessrouter.ai/login?ref=launch-offer
- group: auth
  title: ''
  type: Security
  url: https://harnessrouter.ai/legal/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harnessrouter.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harnessrouter.ai/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/harnessrouter/
- group: other
  title: ''
  type: X
  url: https://x.com/HARNESSROUTER
- group: auth
  href: https://artifacts.apis.io/harnessrouter/security/harnessrouter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harnessrouter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harnessrouter/security/harnessrouter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harnessrouter-domain-security.yml
created: '2026-12-16'
description: HarnessRouter (operated by HarnessRouter Labs, Inc., a Y Combinator-backed company) lets developers plug complete AI agent harnesses such as Codex, Claude Code and Hermes into their own products through one API, running them as agent runtimes inside isolated sandboxes so teams can build agent products without doing their own harness engineering. It publishes developer docs, an API reference, a playground, an open-source Unified Harness Protocol, a community with a public roadmap, and usage-based pricing.
image: https://harnessrouter.ai/brand/harnessrouter-social-card.png
json_schemas:
- name: ArenaBody
  property_count: 3
  slug: harnessrouter-arena-body
- name: CreateResponseBody
  property_count: 21
  slug: harnessrouter-create-response-body
- name: CreateResponseRequest
  property_count: 14
  slug: harnessrouter-create-response-request
- name: Environment
  property_count: 18
  slug: harnessrouter-environment
- name: HarnessBody
  property_count: 25
  slug: harnessrouter-harness-body
- name: Harness
  property_count: 16
  slug: harnessrouter-harness
- name: IntegrationsBody
  property_count: 5
  slug: harnessrouter-integrations-body
- name: KitLaunchBody
  property_count: 4
  slug: harnessrouter-kit-launch-body
- name: MemoryRecord
  property_count: 17
  slug: harnessrouter-memory-record
- name: Plugin
  property_count: 8
  slug: harnessrouter-plugin
- name: PlugsBody
  property_count: 5
  slug: harnessrouter-plugs-body
- name: Response
  property_count: 12
  slug: harnessrouter-response
jsonld:
- class_count: 120
  name: Harnessrouter Context
  property_count: 312
  slug: harnessrouter-context
layout: provider
mcp_servers:
- description: HarnessRouter hosts a Model Context Protocol server for each agent a team publishes ("Publish via MCP"). In the Console an owner opens the agent's setup, then Publish, then Other assistants, and turns
  name: HarnessRouter published-agent MCP server
  slug: harnessrouter-published-agent-mcp-server
modified: '2026-12-16'
name: HarnessRouter
nav: Providers
network: true
overview: 'HarnessRouter publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agent Types API, Arenas API, Balance API, and 21 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Harnesses, and Agent Runtimes.


  The HarnessRouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HarnessRouter''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, sandbox, and 40 more developer resources.'
plans:
- name: HarnessRouter Plans Pricing
  plan_count: 5
  slug: harnessrouter-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: HarnessRouter Rate Limits
  slug: harnessrouter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: HarnessRouter API Rules
  rule_count: 51
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 12
  slug: harnessrouter-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.64
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.9
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.1
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HarnessRouter Authentication
  slug: harnessrouter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HarnessRouter Domain Security
  slug: harnessrouter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HarnessRouter Vulnerability Disclosure
  slug: harnessrouter-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: harnessrouter
  slug: harnessrouter-cloud-builder
  url: https://artifacts.apis.io/harnessrouter/skills/harnessrouter-cloud-builder.md
- name: harnessrouter-run-agent-task
  slug: harnessrouter-run-agent-task
  url: https://artifacts.apis.io/harnessrouter/skills/harnessrouter-run-agent-task.md
- name: harnessrouter-session-files
  slug: harnessrouter-session-files
  url: https://artifacts.apis.io/harnessrouter/skills/harnessrouter-session-files.md
- name: harnessrouter-uhp-build-environment
  slug: harnessrouter-uhp-build-environment
  url: https://artifacts.apis.io/harnessrouter/skills/harnessrouter-uhp-build-environment.md
- name: harnessrouter-uhp-memory
  slug: harnessrouter-uhp-memory
  url: https://artifacts.apis.io/harnessrouter/skills/harnessrouter-uhp-memory.md
slug: harnessrouter
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Harnesses
- Agent Runtimes
- Sandbox
- Developer Tools
- Y Combinator
website: https://harnessrouter.ai/
---
