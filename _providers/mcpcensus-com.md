---
access_model:
  confidence: medium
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MCP Census Agentic Access
  operation_count: 15
  slug: mcpcensus-com-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Audit API from MCP Census — 1 operation(s) for audit.
  name: MCP Census Audit API
  slug: mcpcensus-com-audit-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Changes API from MCP Census — 1 operation(s) for changes.
  name: MCP Census Changes API
  slug: mcpcensus-com-changes-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Coverage API from MCP Census — 1 operation(s) for coverage.
  name: MCP Census Coverage API
  slug: mcpcensus-com-coverage-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Evaluations API from MCP Census — 2 operation(s) for evaluations.
  name: MCP Census Evaluations API
  slug: mcpcensus-com-evaluations-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Policies API from MCP Census — 1 operation(s) for policies.
  name: MCP Census Policies API
  slug: mcpcensus-com-policies-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Preflight API from MCP Census — 1 operation(s) for preflight.
  name: MCP Census Preflight API
  slug: mcpcensus-com-preflight-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Recent API from MCP Census — 1 operation(s) for recent.
  name: MCP Census Recent API
  slug: mcpcensus-com-recent-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Resolve API from MCP Census — 1 operation(s) for resolve.
  name: MCP Census Resolve API
  slug: mcpcensus-com-resolve-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Search API from MCP Census — 1 operation(s) for search.
  name: MCP Census Search API
  slug: mcpcensus-com-search-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Server API from MCP Census — 1 operation(s) for server.
  name: MCP Census Server API
  slug: mcpcensus-com-server-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Stats API from MCP Census — 1 operation(s) for stats.
  name: MCP Census Stats API
  slug: mcpcensus-com-stats-api
- baseURL: https://api.mcpcensus.com
  baseurl_source: declared
  description: The Watch API from MCP Census — 1 operation(s) for watch.
  name: MCP Census Watch API
  slug: mcpcensus-com-watch-api
artifact_total: 28
asyncapis:
- description: ''
  name: Mcpcensus Com Webhooks
  slug: mcpcensus-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mcpcensus-com/capabilities/mcpcensus-com-capability-edges.yml
  title: MCP Census Business Capability Map
  type: CapabilityMap
  url: capabilities/mcpcensus-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mcpcensus-com/agentic-access/mcpcensus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcpcensus-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mcpcensus-com/plans/mcpcensus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpcensus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/rules/mcpcensus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpcensus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/json-ld/mcpcensus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpcensus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/vocabulary/mcpcensus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpcensus-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcpcensus-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/asyncapi/mcpcensus-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mcpcensus-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/data-model/mcpcensus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpcensus-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/conventions/mcpcensus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mcpcensus-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mcpcensus-com/authentication/mcpcensus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpcensus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/errors/mcpcensus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcpcensus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcpcensus-com/conformance/mcpcensus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpcensus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpcensus-com/llms/mcpcensus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpcensus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcpcensus-com/mcp/mcpcensus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcpcensus-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mcpcensus-com/well-known/mcpcensus-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcpcensus-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mcpcensus-com/well-known/mcpcensus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpcensus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpcensus-com/hosts/mcpcensus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpcensus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpcensus-com/vendors/mcpcensus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpcensus-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpcensus.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mcpcensus.com/status
- group: auth
  title: ''
  type: Security
  url: https://mcpcensus.com/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpcensus.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpcensus.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mcpcensus.com/server/ai.ankra/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcpcensus.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://mcpcensus.com/developers
- group: auth
  href: https://artifacts.apis.io/mcpcensus-com/security/mcpcensus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpcensus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpcensus-com/security/mcpcensus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpcensus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpcensus.com/
created: '2026-11-18'
description: The MCP Census checks public evidence for an MCP server and returns PASS, REVIEW, BLOCK, or UNKNOWN. It offers a free tier of 10 lookups per day without signup, providing REST and MCP endpoints for agents. The service helps users verify health and ownership of over 56,000 MCP servers, and includes audit capabilities for whole MCP configurations.
image: https://mcpcensus.com/og.png?v=2
json_schemas:
- name: AuditInput
  property_count: 9
  slug: mcpcensus-com-audit-input
- name: AuditResult
  property_count: 16
  slug: mcpcensus-com-audit-result
- name: EvaluationDetailResponse
  property_count: 2
  slug: mcpcensus-com-evaluation-detail-response
- name: HealthCard
  property_count: 10
  slug: mcpcensus-com-health-card
- name: PreflightResult
  property_count: 16
  slug: mcpcensus-com-preflight-result
- name: ResolveResult
  property_count: 5
  slug: mcpcensus-com-resolve-result
jsonld:
- class_count: 18
  name: Mcpcensus Com Context
  property_count: 101
  slug: mcpcensus-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.mcpcensus.com.
  name: MCP Census MCP Server
  slug: mcpcensus-com-mcp-yml
modified: '2026-11-18'
name: MCP Census
nav: Providers
network: true
overview: 'MCP Census publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Audit API, Changes API, Coverage API, and 9 more. Tagged areas include MCP, Census, Verification, and Public Evidence.


  The MCP Census catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MCP Census'' developer surface includes authentication, pricing, documentation, changelog, API reference, and 25 more developer resources.'
plans:
- name: MCP Census Plans Pricing
  plan_count: 4
  slug: mcpcensus-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MCP Census API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: mcpcensus-com-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 45.2
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcpcensus-com/mcpcensus-com-2026-12-08T230433.png
security:
- kind: authentication
  name: MCP Census Authentication
  slug: mcpcensus-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MCP Census Domain Security
  slug: mcpcensus-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MCP Census Vulnerability Disclosure
  slug: mcpcensus-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: mcpcensus-com-evaluate-preflight
  slug: mcpcensus-com-evaluate-preflight
  url: https://artifacts.apis.io/mcpcensus-com/skills/mcpcensus-com-evaluate-preflight.md
slug: mcpcensus-com
tags:
- MCP
- Census
- Verification
- Public Evidence
website: https://mcpcensus.com/
---
