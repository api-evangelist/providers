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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: ctxstore.ai Agentic Access
  operation_count: 19
  slug: ctxstore-ai-agentic-access
  summary_line: 19 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Streamable HTTP Model Context Protocol server (serverInfo emily-context 1.0.0) exposing 33 memory tools (store_fact, get_fact, search_facts, load_context, watch_events, invite and more). Bearer emk_ A
  name: ctxstore.ai MCP Server
  slug: ctxstore-ai-mcp-server
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Account API from ctxstore.ai — 5 operation(s) for account.
  name: ctxstore.ai Account API
  slug: ctxstore-ai-account-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Admin API from ctxstore.ai — 3 operation(s) for admin.
  name: ctxstore.ai Admin API
  slug: ctxstore-ai-admin-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Context API from ctxstore.ai — 1 operation(s) for context.
  name: ctxstore.ai Context API
  slug: ctxstore-ai-context-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Events API from ctxstore.ai — 1 operation(s) for events.
  name: ctxstore.ai Events API
  slug: ctxstore-ai-events-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Facts API from ctxstore.ai — 3 operation(s) for facts.
  name: ctxstore.ai Facts API
  slug: ctxstore-ai-facts-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from ctxstore.ai — 1 operation(s) for openapi.json.
  name: ctxstore.ai Openapi.json API
  slug: ctxstore-ai-openapi-json-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Search API from ctxstore.ai — 1 operation(s) for search.
  name: ctxstore.ai Search API
  slug: ctxstore-ai-search-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Stats API from ctxstore.ai — 1 operation(s) for stats.
  name: ctxstore.ai Stats API
  slug: ctxstore-ai-stats-api
- baseURL: https://ctxstore.ai
  baseurl_source: declared
  description: The Users API from ctxstore.ai — 1 operation(s) for users.
  name: ctxstore.ai Users API
  slug: ctxstore-ai-users-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/capabilities/ctxstore-ai-capability-edges.yml
  title: ctxstore.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/ctxstore-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/ctxstore-ai/integrations/ctxstore-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ctxstore-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ctxstore-ai/agentic-access/ctxstore-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ctxstore-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ctxstore-ai/rate-limits/ctxstore-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ctxstore-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ctxstore-ai/plans/ctxstore-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ctxstore-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/rules/ctxstore-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ctxstore-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/json-ld/ctxstore-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ctxstore-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/vocabulary/ctxstore-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ctxstore-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ctxstore-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/data-model/ctxstore-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ctxstore-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/conventions/ctxstore-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctxstore-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/ctxstore-ai/sandbox/ctxstore-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ctxstore-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ctxstore-ai/scopes/ctxstore-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ctxstore-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/ctxstore-ai/lifecycle/ctxstore-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ctxstore-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/lifecycle/ctxstore-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctxstore-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/errors/ctxstore-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ctxstore-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ctxstore-ai/conformance/ctxstore-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctxstore-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/overlays/ctxstore-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ctxstore-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ctxstore-ai/llms/ctxstore-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctxstore-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/a2a/ctxstore-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ctxstore-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/ctxstore-ai/mcp/ctxstore-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ctxstore-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ctxstore-ai/mcp/ctxstore-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctxstore-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ctxstore-ai/well-known/ctxstore-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctxstore-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/hosts/ctxstore-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ctxstore-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/vendors/ctxstore-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ctxstore-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/ctxstore-ai/packages/ctxstore-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ctxstore-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ctxstore-ai/packages/ctxstore-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ctxstore-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/ctxstore-ai/authentication/ctxstore-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctxstore-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ctxstore.ai/
- group: auth
  href: https://artifacts.apis.io/ctxstore-ai/security/ctxstore-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctxstore-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ctxstore.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://ctxstore.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ctxstore.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ctxstore-ai
- group: operate
  title: ''
  type: Support
  url: https://ctxstore.ai/support
- group: auth
  title: ''
  type: Security
  url: https://ctxstore.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ctxstore.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ctxstore.ai/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://ctxstore.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/ctxstore-ai/terms/ctxstore-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ctxstore-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/privacy/ctxstore-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctxstore-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ctxstore-ai/eligibility/ctxstore-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ctxstore-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ctxstore-ai/ai-preferences/ctxstore-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ctxstore-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ctxstore-ai/data-license/ctxstore-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ctxstore-ai-data-license.yml
created: '2026-11-04'
description: ctxstore.ai, operated by PAAMT LLC, is persistent shared memory for AI agents delivered over the Model Context Protocol (MCP). It gives a person one memory they own that follows them across Claude, ChatGPT, Grok, Gemini, Cursor, Codex and any MCP app, connected through a Streamable HTTP MCP server at mcp.ctxstore.ai with bearer API key or OAuth 2.1 authentication. Solo use is free; collaboration is $19 a month per person.
examples:
- key_count: 3
  name: ctxstore.ai Mcp Tools List
  slug: ctxstore-ai-mcp-tools-list
image: https://ctxstore.ai/static/og-image-2026-09.png
json_schemas:
- name: ContextResult
  property_count: 8
  slug: ctxstore-ai-context-result
- name: Fact
  property_count: 5
  slug: ctxstore-ai-fact
jsonld:
- class_count: 3
  name: Ctxstore Ai Context
  property_count: 10
  slug: ctxstore-ai-context
layout: provider
mcp_servers:
- description: Official ctxstore.ai Streamable HTTP MCP server providing persistent shared memory for AI agents. initialize probed 2026-11-04 returned HTTP 200, protocolVersion 2025-06-18, serverInfo emily-context 1
  name: ctxstore.ai MCP Server
  slug: ctxstore-ai-mcp-server
modified: '2026-11-04'
name: ctxstore.ai
nav: Providers
network: true
overview: 'ctxstore.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Admin API, Context API, and 7 more. Tagged areas include Company, AI Agents, Memory, MCP, and Context Management.


  The ctxstore.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ctxstore.ai''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, support, and 38 more developer resources.'
plans:
- name: ctxstore.ai Plans Pricing
  plan_count: 3
  slug: ctxstore-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: ctxstore.ai Rate Limits
  slug: ctxstore-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ctxstore.ai API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 5
  slug: ctxstore-ai-rules
scopes:
- name: ctxstore.ai Scopes
  scope_count: 2
  slug: ctxstore-ai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.14
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ctxstore.ai Authentication
  slug: ctxstore-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: ctxstore.ai Domain Security
  slug: ctxstore-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: share-namespace
  slug: ctxstore-ai-share-namespace
  url: https://artifacts.apis.io/ctxstore-ai/skills/ctxstore-ai-share-namespace.md
- name: store-and-recall-memory
  slug: ctxstore-ai-store-and-recall-memory
  url: https://artifacts.apis.io/ctxstore-ai/skills/ctxstore-ai-store-and-recall-memory.md
- name: wake-context
  slug: ctxstore-ai-wake-context
  url: https://artifacts.apis.io/ctxstore-ai/skills/ctxstore-ai-wake-context.md
- name: watch-and-audit
  slug: ctxstore-ai-watch-and-audit
  url: https://artifacts.apis.io/ctxstore-ai/skills/ctxstore-ai-watch-and-audit.md
slug: ctxstore-ai
tags:
- Company
- AI Agents
- Memory
- MCP
- Context Management
- Developer Tools
website: https://ctxstore.ai/
---
