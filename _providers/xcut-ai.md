---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: XCut AI Agentic Access
  operation_count: 5
  slug: xcut-ai-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://mcp.xcut.ai
  baseurl_source: declared
  description: The Claude API from XCut AI — 1 operation(s) for claude.
  name: XCut AI Claude API
  slug: xcut-ai-claude-api
- baseURL: https://mcp.xcut.ai
  baseurl_source: declared
  description: The Healthz API from XCut AI — 1 operation(s) for healthz.
  name: XCut AI Healthz API
  slug: xcut-ai-healthz-api
- baseURL: https://mcp.xcut.ai
  baseurl_source: declared
  description: The Mcp API from XCut AI — 1 operation(s) for mcp.
  name: XCut AI MCP API
  slug: xcut-ai-mcp-api
- baseURL: https://mcp.xcut.ai
  baseurl_source: declared
  description: The .well Known API from XCut AI — 2 operation(s) for .well known.
  name: XCut AI .well Known API
  slug: xcut-ai-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/xcut-ai/capabilities/xcut-ai-capability-edges.yml
  title: XCut AI Business Capability Map
  type: CapabilityMap
  url: capabilities/xcut-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xcut-ai/agentic-access/xcut-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xcut-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xcut-ai/plans/xcut-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xcut-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xcut-ai/rules/xcut-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/xcut-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/xcut-ai/json-ld/xcut-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xcut-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/xcut-ai/vocabulary/xcut-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xcut-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xcut-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xcut-ai/data-model/xcut-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xcut-ai-data-model.yml
- group: start
  href: https://artifacts.apis.io/xcut-ai/sandbox/xcut-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xcut-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/xcut-ai/authentication/xcut-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xcut-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/xcut-ai/errors/xcut-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xcut-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xcut-ai/conformance/xcut-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xcut-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xcut-ai/llms/xcut-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xcut-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/xcut-ai/mcp/xcut-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xcut-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xcut-ai/well-known/xcut-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xcut-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/xcut-ai/hosts/xcut-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xcut-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/xcut-ai/vendors/xcut-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xcut-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xcut.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xcut.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://xcut.ai/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.xcut.ai/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://xcut.ai/mcp
- group: auth
  href: https://artifacts.apis.io/xcut-ai/scopes/xcut-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xcut-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/xcut-ai/security/xcut-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xcut-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xcut.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://xcut.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://xcut.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://xcut.ai/pricing.md
- group: docs
  title: ''
  type: OpenAPI
  url: https://xcut.ai/openapi.json
- group: agent
  title: ''
  type: llms
  url: https://xcut.ai/llms.txt
created: '2026-11-28'
description: XCut AI is an AI‑powered content creation platform that helps creators, founders and marketers discover high‑performing social media hooks, analyze why they succeed, and automatically generate scripts, carousels and ads in the user’s own voice. The service scans niche posts across Instagram, TikTok, YouTube and other platforms, offering a 7‑day trial and tiered pricing for individuals and teams.
image: https://xcut.ai/og-image-v2.jpg
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: xcut-ai-json-rpc-request
- name: ProtectedResourceMetadata
  property_count: 6
  slug: xcut-ai-protected-resource-metadata
jsonld:
- class_count: 8
  name: Xcut Ai Context
  property_count: 23
  slug: xcut-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.xcut.ai.
  name: XCut AI MCP Server
  slug: xcut-ai-mcp-yml
modified: '2026-11-28'
name: XCut AI
nav: Providers
network: true
overview: 'XCut AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Claude API, Healthz API, MCP API, and 1 more. Tagged areas include Artificial Intelligence, Content Creation, Marketing, Social Media, and Automation.


  The XCut AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XCut AI''s developer surface includes sandbox, authentication, engineering blog, signup flow, getting-started guide, documentation, pricing, and 23 more developer resources.'
plans:
- name: XCut AI Plans Pricing
  plan_count: 5
  slug: xcut-ai-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: XCut AI API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: xcut-ai-rules
scopes:
- name: XCut AI Scopes
  scope_count: 3
  slug: xcut-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XCut AI Authentication
  slug: xcut-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: XCut AI Domain Security
  slug: xcut-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: xcut-ai
tags:
- Artificial Intelligence
- Content Creation
- Marketing
- Social Media
- Automation
- Company
website: https://xcut.ai/
---
