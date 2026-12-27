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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 3
  name: AgentShare Agentic Access
  operation_count: 106
  slug: agentshare-dev-agentic-access
  summary_line: 106 operations · 30 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP servers over Streamable HTTP: the registry hub at /mcp (search_listing, describe_tools, check_health, evidence_pack, request_capability), the DeFi Lab at /mcp/lab, and Objective Trust at /m'
  name: AgentShare MCP
  slug: agentshare-mcp
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The agent-capabilities API from AgentShare, for agent-capabilities.
  name: AgentShare Agent Capabilities API
  slug: agentshare-dev-agent-capabilities-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The agent-defi API from AgentShare, for agent-defi.
  name: AgentShare Agent Defi API
  slug: agentshare-dev-agent-defi-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The agent-security API from AgentShare, for agent-security.
  name: AgentShare Agent Security API
  slug: agentshare-dev-agent-security-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: Agent-paid API access — dual-auth, discovery, MCP.
  name: AgentShare AI Agents API
  slug: agentshare-dev-ai-agents-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The auth API from AgentShare, for auth.
  name: AgentShare Auth API
  slug: agentshare-dev-auth-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The Beacon Beta API from AgentShare, for beacon beta.
  name: AgentShare Beacon Beta API
  slug: agentshare-dev-beacon-beta-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The Coverage API from AgentShare, for coverage.
  name: AgentShare Coverage API
  slug: agentshare-dev-coverage-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The Dashboard API from AgentShare, for dashboard.
  name: AgentShare Dashboard API
  slug: agentshare-dev-dashboard-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: Secondary DeFi demos — Meteora DLMM briefs, DEX scout.
  name: AgentShare Defi API
  slug: agentshare-dev-defi-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The dex-scout API from AgentShare, for dex-scout.
  name: AgentShare Dex Scout API
  slug: agentshare-dev-dex-scout-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The lab-meteora API from AgentShare, for lab-meteora.
  name: AgentShare Lab Meteora API
  slug: agentshare-dev-lab-meteora-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: MCP Streamable HTTP tools and agent discovery surfaces.
  name: AgentShare MCP API
  slug: agentshare-dev-mcp-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The MCP Hub Analytics API from AgentShare, for mcp hub analytics.
  name: AgentShare MCP Hub Analytics API
  slug: agentshare-dev-mcp-hub-analytics-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: 'Registry JSON: GET /api/v1/registry/entries; submit: POST /api/v1/registry/submit.'
  name: AgentShare MCP Hub API
  slug: agentshare-dev-mcp-hub-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: Meteora DLMM pool briefs and pool detail (secondary demo).
  name: AgentShare Meteora API
  slug: agentshare-dev-meteora-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The objective-trust API from AgentShare, for objective-trust.
  name: AgentShare Objective Trust API
  slug: agentshare-dev-objective-trust-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The OpenAI product feed API from AgentShare, for openai product feed.
  name: AgentShare OpenAI product feed API
  slug: agentshare-dev-openai-product-feed-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: No auth required. Discovery and health checks.
  name: AgentShare Public API
  slug: agentshare-dev-public-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The Public Bot Traffic API from AgentShare, for public bot traffic.
  name: AgentShare Public Bot Traffic API
  slug: agentshare-dev-public-bot-traffic-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The Registry health API from AgentShare, for registry health.
  name: AgentShare Registry health API
  slug: agentshare-dev-registry-health-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The Registry review draft API from AgentShare, for registry review draft.
  name: AgentShare Registry review draft API
  slug: agentshare-dev-registry-review-draft-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: Secondary Solana-oriented demo endpoints.
  name: AgentShare Solana API
  slug: agentshare-dev-solana-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: System status and health.
  name: AgentShare System API
  slug: agentshare-dev-system-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The webhooks API from AgentShare, for webhooks.
  name: AgentShare Webhooks API
  slug: agentshare-dev-webhooks-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: The X scout API from AgentShare, for x scout.
  name: AgentShare X scout API
  slug: agentshare-dev-x-scout-api
- baseURL: https://agentshare.dev
  baseurl_source: declared
  description: Pay-per-request USDC (HTTP 402) dual-auth with API key.
  name: AgentShare X402 API
  slug: agentshare-dev-x402-api
artifact_total: 46
common:
- group: auth
  href: https://artifacts.apis.io/agentshare-dev/security/agentshare-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentshare-dev-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/agentshare-dev/llms/agentshare-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentshare-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentshare-dev/agentic-access/agentshare-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentshare-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentshare-dev/rate-limits/agentshare-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentshare-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentshare-dev/plans/agentshare-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentshare-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/rules/agentshare-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentshare-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/json-ld/agentshare-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentshare-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentshare-dev/vocabulary/agentshare-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentshare-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentshare-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/data-model/agentshare-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentshare-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agentshare-dev/changelog/agentshare-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentshare-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/conventions/agentshare-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentshare-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/errors/agentshare-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentshare-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/errors/agentshare-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentshare-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentshare-dev/conformance/agentshare-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentshare-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentshare-dev/a2a/agentshare-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentshare-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentshare-dev/mcp/agentshare-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentshare-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentshare-dev/mcp/agentshare-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentshare-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentshare-dev/well-known/agentshare-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentshare-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/agentshare-dev/well-known/agentshare-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentshare-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentshare-dev/hosts/agentshare-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentshare-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentshare-dev/integrations/agentshare-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentshare-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentshare-dev/vendors/agentshare-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentshare-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://agentshare.dev/
- group: auth
  href: https://artifacts.apis.io/agentshare-dev/authentication/agentshare-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentshare-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentshare-dev/security/agentshare-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentshare-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentshare-dev/security/agentshare-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentshare-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://agentshare.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentshare.dev/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agentshare.dev/for-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://agentshare.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://agentshare.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentshare.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentshare.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://agentshare.dev/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anhmtk
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/anhmtk/agentshare-mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://agentshare.dev/changelog.json
created: '2026-12-24'
description: 'AgentShare is a curated MCP registry run from agentshare.dev: a person reviews every listing of a remote MCP server before it is public, the registry probes each listing about once a day and publishes stored health status and Verified Evidence, and agents can search, inspect cached tool schemas and request missing capabilities. It exposes a JSON REST API and three remote MCP endpoints (the registry hub, a Solana/Meteora DLMM DeFi Lab, and Objective Trust for ranking MCP URLs a caller already has), with dual authentication: an X-API-Key free tier or per-call x402 USDC payment. It also publishes an experimental read-only A2A agent card.'
image: https://agentshare.dev/static/logo.png
json_schemas:
- name: CapabilityRequestBody
  property_count: 7
  slug: agentshare-dev-capability-request-body
- name: MeteoraBriefBody
  property_count: 18
  slug: agentshare-dev-meteora-brief-body
- name: MeteoraPoolDetailBody
  property_count: 7
  slug: agentshare-dev-meteora-pool-detail-body
- name: RegistryOwnerPatchIn
  property_count: 9
  slug: agentshare-dev-registry-owner-patch-in
- name: RegistrySubmitIn
  property_count: 9
  slug: agentshare-dev-registry-submit-in
- name: RegistrySuggestTagsIn
  property_count: 8
  slug: agentshare-dev-registry-suggest-tags-in
jsonld:
- class_count: 51
  name: Agentshare Dev Context
  property_count: 134
  slug: agentshare-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentshare.dev over streamable HTTP requiring an API key.
  name: AgentShare MCP
  slug: agentshare-mcp
modified: '2026-12-24'
name: AgentShare
nav: Providers
network: true
overview: 'AgentShare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agent Capabilities API, Agent Defi API, Agent Security API, and 24 more. Tagged areas include Company, MCP, MCP Registry, AI Agents, and x402.


  The AgentShare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentShare''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 31 more developer resources.'
plans:
- name: AgentShare Plans Pricing
  plan_count: 5
  slug: agentshare-dev-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: AgentShare Rate Limits
  slug: agentshare-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AgentShare API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 13
  slug: agentshare-dev-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.94
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AgentShare Authentication
  slug: agentshare-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: AgentShare Domain Security
  slug: agentshare-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AgentShare Vulnerability Disclosure
  slug: agentshare-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: agentshare-dev-find-a-trusted-mcp-server
  slug: agentshare-dev-find-a-trusted-mcp-server
  url: https://artifacts.apis.io/agentshare-dev/skills/agentshare-dev-find-a-trusted-mcp-server.md
- name: agentshare-dev-list-an-mcp-server
  slug: agentshare-dev-list-an-mcp-server
  url: https://artifacts.apis.io/agentshare-dev/skills/agentshare-dev-list-an-mcp-server.md
- name: agentshare-dev-meteora-pool-brief
  slug: agentshare-dev-meteora-pool-brief
  url: https://artifacts.apis.io/agentshare-dev/skills/agentshare-dev-meteora-pool-brief.md
- name: agentshare-dev-rank-mcp-tools-for-a-task
  slug: agentshare-dev-rank-mcp-tools-for-a-task
  url: https://artifacts.apis.io/agentshare-dev/skills/agentshare-dev-rank-mcp-tools-for-a-task.md
slug: agentshare-dev
tags:
- Company
- MCP
- MCP Registry
- AI Agents
- x402
- DeFi
- Solana
- Meteora
- Agentic Payments
website: https://agentshare.dev/
---
