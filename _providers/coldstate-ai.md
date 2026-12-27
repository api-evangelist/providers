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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 3
  name: ColdState Agentic Access
  operation_count: 44
  slug: coldstate-ai-agentic-access
  summary_line: 44 operations · 19 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: Accounts, sessions, API keys
  name: ColdState Auth API
  slug: coldstate-ai-auth-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: Stripe subscription management
  name: ColdState Billing API
  slug: coldstate-ai-billing-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: Zero-knowledge custom indexes
  name: ColdState Indexes API
  slug: coldstate-ai-indexes-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: 'Global knowledge base: search, fetch, cite, verify, related, resolve'
  name: ColdState Knowledge API
  slug: coldstate-ai-knowledge-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: Model Context Protocol endpoint
  name: ColdState MCP API
  slug: coldstate-ai-mcp-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Health and discovery
  name: ColdState Meta API
  slug: coldstate-ai-meta-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: Search custom indexes
  name: ColdState Search API
  slug: coldstate-ai-search-api
- baseURL: https://cold-api.coldstate.ai
  baseurl_source: declared
  description: Metering
  name: ColdState Usage API
  slug: coldstate-ai-usage-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/coldstate-ai/capabilities/coldstate-ai-capability-edges.yml
  title: ColdState Business Capability Map
  type: CapabilityMap
  url: capabilities/coldstate-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coldstate-ai/agentic-access/coldstate-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coldstate-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coldstate-ai/rate-limits/coldstate-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coldstate-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coldstate-ai/plans/coldstate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coldstate-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/rules/coldstate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/coldstate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/json-ld/coldstate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coldstate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/coldstate-ai/vocabulary/coldstate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coldstate-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coldstate-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/data-model/coldstate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coldstate-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/conventions/coldstate-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coldstate-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/coldstate-ai/lifecycle/coldstate-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coldstate-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/lifecycle/coldstate-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coldstate-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/errors/coldstate-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coldstate-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coldstate-ai/conformance/coldstate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coldstate-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/coldstate-ai/overlays/coldstate-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coldstate-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coldstate-ai/llms/coldstate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldstate-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/coldstate-ai/mcp/coldstate-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coldstate-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coldstate-ai/mcp/coldstate-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coldstate-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coldstate-ai/well-known/coldstate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coldstate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/coldstate-ai/hosts/coldstate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coldstate-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/coldstate-ai/integrations/coldstate-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coldstate-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coldstate-ai/vendors/coldstate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coldstate-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coldstate-ai/authentication/coldstate-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coldstate-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coldstate-ai/security/coldstate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coldstate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coldstate.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://services.coldstate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://services.coldstate.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cold-api.coldstate.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://services.coldstate.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://services.coldstate.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://services.coldstate.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://services.coldstate.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://services.coldstate.ai/privacy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coldstateinc
- group: commercial
  href: https://artifacts.apis.io/coldstate-ai/terms/coldstate-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coldstate-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coldstate-ai/privacy/coldstate-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coldstate-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coldstate-ai/eligibility/coldstate-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coldstate-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coldstate-ai/ai-preferences/coldstate-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coldstate-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coldstate-ai/data-license/coldstate-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coldstate-ai-data-license.yml
created: '2026-11-04'
description: 'ColdState (ColdState Inc., an Ohio corporation, operating ColdState.ai) builds deterministic knowledge infrastructure for AI: a REST Knowledge API and a remote MCP server that AI agents call to search, fetch, cite and verify facts. It searches a global knowledge base of about 48.4M entries across 35 domains, or custom bring-your-own-data indexes, using a 2.8M whole-word vocabulary with no LLM embeddings and no per-query inference, so the same query against the same snapshot returns the same result every time.'
image: https://coldstate.ai/opengraph-image?2e8d53afbaf8eacf
json_schemas:
- name: AuthResponse
  property_count: 5
  slug: coldstate-ai-auth-response
- name: Citation
  property_count: 7
  slug: coldstate-ai-citation
- name: CreateIndexRequest
  property_count: 8
  slug: coldstate-ai-create-index-request
- name: GlobalSearchResponse
  property_count: 7
  slug: coldstate-ai-global-search-response
- name: IndexSearchResponse
  property_count: 6
  slug: coldstate-ai-index-search-response
- name: LoginRequest
  property_count: 2
  slug: coldstate-ai-login-request
- name: RegisterRequest
  property_count: 3
  slug: coldstate-ai-register-request
- name: RelatedResponse
  property_count: 3
  slug: coldstate-ai-related-response
- name: ResolveResponse
  property_count: 5
  slug: coldstate-ai-resolve-response
jsonld:
- class_count: 27
  name: Coldstate Ai Context
  property_count: 60
  slug: coldstate-ai-context
layout: provider
mcp_servers:
- description: Official hosted ColdState MCP server (registry name ai.coldstate/knowledge, serverInfo coldstate 0.1.0). Stateless Streamable HTTP, JSON-RPC 2.0. The docs say each tool call is forwarded to the matchi
  name: ColdState MCP Server
  slug: coldstate-mcp-server
modified: '2026-11-04'
name: ColdState
nav: Providers
network: true
overview: 'ColdState publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Billing API, Indexes API, and 5 more. Tagged areas include Company, Artificial Intelligence, Knowledge Base, Search, and Deterministic Retrieval.


  The ColdState catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ColdState''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: ColdState Plans Pricing
  plan_count: 5
  slug: coldstate-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 13
  name: ColdState Rate Limits
  slug: coldstate-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ColdState API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 8
  slug: coldstate-ai-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.24
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ColdState Authentication
  slug: coldstate-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ColdState Domain Security
  slug: coldstate-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: coldstate-custom-index-search
  slug: coldstate-ai-custom-index-search
  url: https://artifacts.apis.io/coldstate-ai/skills/coldstate-ai-custom-index-search.md
- name: coldstate-resolve-and-explore
  slug: coldstate-ai-resolve-and-explore
  url: https://artifacts.apis.io/coldstate-ai/skills/coldstate-ai-resolve-and-explore.md
- name: coldstate-search-cite-verify
  slug: coldstate-ai-search-cite-verify
  url: https://artifacts.apis.io/coldstate-ai/skills/coldstate-ai-search-cite-verify.md
slug: coldstate-ai
tags:
- Company
- Artificial Intelligence
- Knowledge Base
- Search
- Deterministic Retrieval
- MCP
- AI Agents
- Citations
website: https://coldstate.ai/
---
