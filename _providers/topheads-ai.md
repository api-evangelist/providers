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
  - scopes
  - rate-limits
  - security
  trial: true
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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TOPHEADS Agentic Access
  operation_count: 5
  slug: topheads-ai-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server (listed in the official MCP Registry as ai.topheads/executive-search) exposing the Agent API inventory as four tools for AI agents: search_candidates, get_candidate, '
  name: TOPHEADS MCP Server for Companies
  slug: company-mcp-server
- description: Remote MCP connector (MCP Registry ai.topheads/topheads) that lets TOPHEADS candidates with an active subscription or trial sign in with their TOPHEADS account over OAuth and search executive roles, m
  name: TOPHEADS Connector for Claude (candidates)
  slug: candidate-mcp-connector
- baseURL: https://fkfyihitfywcyrxuqtlm.supabase.co/functions/v1/agent-api
  baseurl_source: declared
  description: The Candidates API from TOPHEADS, for candidates.
  name: TOPHEADS Candidates API
  slug: topheads-ai-candidates-api
- baseURL: https://fkfyihitfywcyrxuqtlm.supabase.co/functions/v1/agent-api
  baseurl_source: declared
  description: The Health API from TOPHEADS, for health.
  name: TOPHEADS Health API
  slug: topheads-ai-health-api
- baseURL: https://fkfyihitfywcyrxuqtlm.supabase.co/functions/v1/agent-api
  baseurl_source: declared
  description: The Intro Requests API from TOPHEADS, for intro requests.
  name: TOPHEADS Intro Requests API
  slug: topheads-ai-intro-requests-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/topheads-ai/agentic-access/topheads-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topheads-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/topheads-ai/rate-limits/topheads-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/topheads-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/topheads-ai/plans/topheads-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topheads-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/rules/topheads-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/topheads-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/json-ld/topheads-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/topheads-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/topheads-ai/vocabulary/topheads-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/topheads-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/topheads-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/data-model/topheads-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topheads-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/conventions/topheads-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/topheads-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/conventions/topheads-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/topheads-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/topheads-ai/scopes/topheads-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/topheads-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://topheads.ai/docs/agent-api
- group: design
  href: https://artifacts.apis.io/topheads-ai/lifecycle/topheads-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/topheads-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/errors/topheads-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/topheads-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/topheads-ai/conformance/topheads-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topheads-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/topheads-ai/overlays/topheads-ai-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/topheads-ai-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/topheads-ai/llms/topheads-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topheads-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/topheads-ai/mcp/topheads-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/topheads-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/topheads-ai/mcp/topheads-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/topheads-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/topheads-ai/well-known/topheads-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topheads-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/topheads-ai/hosts/topheads-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topheads-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/topheads-ai/integrations/topheads-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/topheads-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/topheads-ai/vendors/topheads-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topheads-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/topheads-ai/authentication/topheads-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topheads-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/topheads-ai/security/topheads-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topheads-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topheads.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://topheads.ai/docs/agent-api
- group: docs
  title: ''
  type: APIReference
  url: https://topheads.ai/docs/agent-api
- group: commercial
  title: ''
  type: Pricing
  url: https://topheads.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://topheads.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://topheads.ai/saturday/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://topheads.ai/media
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topheads.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topheads.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://topheads.ai/contact
- group: company
  title: ''
  type: About
  url: https://topheads.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://topheads.ai/privacy
created: '2026-12-24'
description: TOPHEADS is an executive career intelligence platform and private talent market for senior leaders earning $150K+, operated by Torchinsky Executive Consulting - FZCO (Dubai, UAE) and founded by executive search consultant Mike Torchinsky. Every member card is reviewed by a person and stays anonymous until the candidate accepts an introduction. For employers, search firms and AI agents it publishes an Agent REST API (OpenAPI 3.1) and a remote MCP server to search the anonymous executive inventory and request introductions with a th_live_ API key, plus an OAuth-protected MCP connector at mcp.topheads.ai for candidates to search roles and track applications from Claude.
image: https://topheads.ai/og-image-58a5efc5.png
json_schemas:
- name: Candidate
  property_count: 29
  slug: topheads-ai-candidate
- name: IntroRequest
  property_count: 7
  slug: topheads-ai-intro-request
jsonld:
- class_count: 3
  name: Topheads Ai Context
  property_count: 35
  slug: topheads-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at fkfyihitfywcyrxuqtlm.supabase.co over streamable HTTP requiring an API key; 4 tools listed.
  name: TOPHEADS MCP Server
  slug: topheads-mcp
modified: '2026-12-24'
name: TOPHEADS
nav: Providers
network: true
overview: 'TOPHEADS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Candidates API, Health API, Intro Requests API, and 2 more. Tagged areas include Company, Executive Search, Recruiting, Talent Marketplace, and Careers.


  The TOPHEADS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TOPHEADS''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 31 more developer resources.'
plans:
- name: TOPHEADS Plans Pricing
  plan_count: 4
  slug: topheads-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: TOPHEADS Rate Limits
  slug: topheads-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: TOPHEADS API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: topheads-ai-rules
scopes:
- name: TOPHEADS Scopes
  scope_count: 4
  slug: topheads-ai-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 18.8
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TOPHEADS Authentication
  slug: topheads-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: TOPHEADS Domain Security
  slug: topheads-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: request-an-introduction
  slug: topheads-ai-request-an-introduction
  url: https://artifacts.apis.io/topheads-ai/skills/topheads-ai-request-an-introduction.md
- name: search-and-shortlist-executives
  slug: topheads-ai-search-and-shortlist-executives
  url: https://artifacts.apis.io/topheads-ai/skills/topheads-ai-search-and-shortlist-executives.md
slug: topheads-ai
tags:
- Company
- Executive Search
- Recruiting
- Talent Marketplace
- Careers
- Human Resources
- MCP
- AI Agents
website: https://topheads.ai/
---
