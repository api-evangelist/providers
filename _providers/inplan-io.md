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
  - sandbox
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: InPlan Agentic Access
  operation_count: 15
  slug: inplan-io-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server over Streamable HTTP that lets AI agents check provider-plan network listings, find plans that list a provider, look up providers and plans, search a plan's listed
  name: InPlan MCP Server
  slug: inplan-mcp-server
- baseURL: https://api.inplan.io
  baseurl_source: declared
  description: The in-network answer for (provider, plan) pairs.
  name: InPlan Check API
  slug: inplan-io-check-api
- baseURL: https://api.inplan.io
  baseurl_source: declared
  description: What the data covers, with freshness.
  name: InPlan Coverage API
  slug: inplan-io-coverage-api
- baseURL: https://api.inplan.io
  baseurl_source: declared
  description: Plan details, benefits, drug lists and the providers a plan lists.
  name: InPlan Plans API
  slug: inplan-io-plans-api
- baseURL: https://api.inplan.io
  baseurl_source: declared
  description: Provider identity, the plans that list a provider, employer networks, Medicaid plans, practice locations and organization tax IDs.
  name: InPlan Providers API
  slug: inplan-io-providers-api
- baseURL: https://api.inplan.io
  baseurl_source: declared
  description: Health and data freshness (public).
  name: InPlan Status API
  slug: inplan-io-status-api
artifact_total: 24
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.inplan.io</span
- group: agent
  href: https://artifacts.apis.io/inplan-io/agentic-access/inplan-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inplan-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/inplan-io/rate-limits/inplan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inplan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inplan-io/plans/inplan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inplan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/rules/inplan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/inplan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/json-ld/inplan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inplan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/inplan-io/vocabulary/inplan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inplan-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inplan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/data-model/inplan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inplan-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/inplan-io/changelog/inplan-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inplan-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/conventions/inplan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inplan-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/inplan-io/sandbox/inplan-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/inplan-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/lifecycle/inplan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inplan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/errors/inplan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inplan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inplan-io/conformance/inplan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inplan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inplan-io/llms/inplan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inplan-io-llms.txt
- group: build
  href: https://artifacts.apis.io/inplan-io/mcp/inplan-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/inplan-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inplan-io/mcp/inplan-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inplan-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/inplan-io/hosts/inplan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inplan-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inplan-io/vendors/inplan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inplan-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://inplan.io/status
- group: auth
  title: ''
  type: Security
  url: https://inplan.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://inplan.io/playground
- group: auth
  href: https://artifacts.apis.io/inplan-io/authentication/inplan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inplan-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://inplan.io/
- group: auth
  href: https://artifacts.apis.io/inplan-io/security/inplan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inplan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inplan-io/security/inplan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inplan-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://inplan.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://inplan.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://inplan.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://inplan.io/docs/support
- group: commercial
  title: ''
  type: Pricing
  url: https://inplan.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://inplan.io/signup
- group: start
  title: ''
  type: Login
  url: https://inplan.io/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://inplan.io/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inplan.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inplan.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://inplan.io/docs/inplan.postman_collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://inplan.io/privacy
created: '2026-12-25'
description: 'InPlan is a US health plan and provider network data API. Given a provider NPI and a plan ID it answers whether a Marketplace (ACA) or Medicare Advantage plan''s directory lists the provider, which plans list a provider, and returns plan details, plan benefits, drug-list coverage, Medicaid plans, Cigna employer networks, practice locations and billing tax IDs. Every answer carries its evidence: source type, network tier, plan year and the date of the data. It is offered as a REST API with an OpenAPI 3.1 contract, a remote MCP server for AI agents, a Postman collection, and state data files.'
image: https://inplan.io/og/a11-og-default.png
json_schemas:
- name: BatchRequest
  property_count: 2
  slug: inplan-io-batch-request
- name: BatchResponse
  property_count: 5
  slug: inplan-io-batch-response
- name: CheckResponse
  property_count: 5
  slug: inplan-io-check-response
- name: CoverageResponse
  property_count: 5
  slug: inplan-io-coverage-response
- name: EmployerNetworksResponse
  property_count: 5
  slug: inplan-io-employer-networks-response
- name: PlanResponse
  property_count: 5
  slug: inplan-io-plan-response
jsonld:
- class_count: 8
  name: Inplan Io Context
  property_count: 45
  slug: inplan-io-context
layout: provider
mcp_servers:
- description: Remote, stateless MCP server over Streamable HTTP exposing seven read-only tools that mirror InPlan REST endpoints.
  name: InPlan MCP Server
  slug: inplan-mcp-server
modified: '2026-12-25'
name: InPlan
nav: Providers
network: true
overview: 'InPlan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Check API, Coverage API, Plans API, and 3 more. Tagged areas include Company, Healthcare, Health Insurance, Provider Networks, and Health Plans.


  The InPlan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InPlan''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: InPlan Plans Pricing
  plan_count: 5
  slug: inplan-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 10
  name: InPlan Rate Limits
  slug: inplan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: InPlan API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 4
  slug: inplan-io-rules
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.13
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 81.2
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: InPlan Authentication
  slug: inplan-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: InPlan Domain Security
  slug: inplan-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InPlan Vulnerability Disclosure
  slug: inplan-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: inplan-io-check-provider-network
  slug: inplan-io-check-provider-network
  url: https://artifacts.apis.io/inplan-io/skills/inplan-io-check-provider-network.md
- name: inplan-io-plan-coverage-details
  slug: inplan-io-plan-coverage-details
  url: https://artifacts.apis.io/inplan-io/skills/inplan-io-plan-coverage-details.md
- name: inplan-io-plans-for-provider
  slug: inplan-io-plans-for-provider
  url: https://artifacts.apis.io/inplan-io/skills/inplan-io-plans-for-provider.md
slug: inplan-io
tags:
- Company
- Healthcare
- Health Insurance
- Provider Networks
- Health Plans
- Medicare Advantage
- NPI
- MCP
website: https://inplan.io/
---
