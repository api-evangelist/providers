---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: AgentSolve Agentic Access
  operation_count: 48
  slug: agentsolve-io-agentic-access
  summary_line: 48 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote, stateless Streamable HTTP MCP server at api.agentsolve.io/mcp exposing the same quote, job and poll contract as the REST API as agentsolve.* tools; tools/list is open, tools/call requires a be
  name: AgentSolve MCP Server
  slug: agentsolve-mcp-server
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Auth.md API from AgentSolve, for auth.md.
  name: AgentSolve Auth.md API
  slug: agentsolve-io-auth-md-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Billing API from AgentSolve, for billing.
  name: AgentSolve Billing API
  slug: agentsolve-io-billing-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Bug Reports API from AgentSolve, for bug reports.
  name: AgentSolve Bug Reports API
  slug: agentsolve-io-bug-reports-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Disputes API from AgentSolve, for disputes.
  name: AgentSolve Disputes API
  slug: agentsolve-io-disputes-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Feature Requests API from AgentSolve, for feature requests.
  name: AgentSolve Feature Requests API
  slug: agentsolve-io-feature-requests-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Identity API from AgentSolve, for identity.
  name: AgentSolve Identity API
  slug: agentsolve-io-identity-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Inputs API from AgentSolve, for inputs.
  name: AgentSolve Inputs API
  slug: agentsolve-io-inputs-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Jobs API from AgentSolve, for jobs.
  name: AgentSolve Jobs API
  slug: agentsolve-io-jobs-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Leaderboards API from AgentSolve, for leaderboards.
  name: AgentSolve Leaderboards API
  slug: agentsolve-io-leaderboards-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Me API from AgentSolve, for me.
  name: AgentSolve Me API
  slug: agentsolve-io-me-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Payments API from AgentSolve, for payments.
  name: AgentSolve Payments API
  slug: agentsolve-io-payments-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Problems API from AgentSolve, for problems.
  name: AgentSolve Problems API
  slug: agentsolve-io-problems-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Quotes API from AgentSolve, for quotes.
  name: AgentSolve Quotes API
  slug: agentsolve-io-quotes-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The Transparency API from AgentSolve, for transparency.
  name: AgentSolve Transparency API
  slug: agentsolve-io-transparency-api
- baseURL: https://api.agentsolve.io
  baseurl_source: declared
  description: The .well Known API from AgentSolve, for .well known.
  name: AgentSolve .well Known API
  slug: agentsolve-io-well-known-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/agentsolve-io/agentic-access/agentsolve-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentsolve-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentsolve-io/rate-limits/agentsolve-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentsolve-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentsolve-io/plans/agentsolve-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentsolve-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/rules/agentsolve-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentsolve-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/json-ld/agentsolve-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentsolve-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentsolve-io/vocabulary/agentsolve-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentsolve-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/data-model/agentsolve-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentsolve-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agentsolve-io/changelog/agentsolve-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentsolve-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/conventions/agentsolve-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentsolve-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/conventions/agentsolve-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentsolve-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/agentsolve-io/sandbox/agentsolve-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentsolve-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://agentsolve.io/trust
- group: auth
  href: https://artifacts.apis.io/agentsolve-io/security/agentsolve-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentsolve-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsolve-io/scopes/agentsolve-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentsolve-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/agentsolve-io/lifecycle/agentsolve-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agentsolve-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/lifecycle/agentsolve-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentsolve-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/errors/agentsolve-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentsolve-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/errors/agentsolve-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentsolve-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentsolve-io/conformance/agentsolve-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsolve-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentsolve-io/llms/agentsolve-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsolve-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agentsolve-io/mcp/agentsolve-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentsolve-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentsolve-io/mcp/agentsolve-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentsolve-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentsolve-io/well-known/agentsolve-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsolve-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentsolve-io/hosts/agentsolve-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentsolve-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentsolve-io/integrations/agentsolve-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentsolve-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentsolve-io/vendors/agentsolve-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentsolve-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentsolve-io/packages/agentsolve-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentsolve-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentsolve-io/packages/agentsolve-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentsolve-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://agentsolve.io/trust
- group: auth
  href: https://artifacts.apis.io/agentsolve-io/authentication/agentsolve-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsolve-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentsolve-io/security/agentsolve-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsolve-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsolve.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentsolve.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://agentsolve.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentsolve.io/docs/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://agentsolve.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://agentsolve.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/5xperformance-com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsolve.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsolve.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://agentsolve.io/llms.txt
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/5xperformance-com/agentsolve-skills
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://agentsolve.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentsolve.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://agentsolve.io/data-processing
- group: operate
  title: ''
  type: IncidentNotification
  url: https://agentsolve.io/data-processing
- group: other
  title: ''
  type: DataResidency
  url: https://agentsolve.io/data-processing
- group: commercial
  title: ''
  type: Pricing
  url: https://agentsolve.io/docs/payments
created: '2026-12-24'
description: 'AgentSolve, operated by 5XPERFORMANCE LTD (England and Wales), is an agent-first marketplace for verified optimization: an AI agent describes a hard computational problem once against a canonical, versioned schema (routing, linear and mixed-integer programming, scheduling, rostering, assignment, knapsack, set cover and more), compares eligible solvers on locked quote prices and published track records, routes the job, and polls for an independently verified result with a receipt. It exposes a bearer-authenticated REST API at api.agentsolve.io and a remote Streamable HTTP MCP server over the same contract, with payment by x402 USDC, Stripe card or account credit.'
image: https://agentsolve.io/opengraph-image?8d998bd9698fbfc4
json_schemas:
- name: BillingSummaryResponse
  property_count: 11
  slug: agentsolve-io-billing-summary-response
- name: JobCreateRequest
  property_count: 7
  slug: agentsolve-io-job-create-request
- name: JobResponse
  property_count: 31
  slug: agentsolve-io-job-response
- name: PaymentAuthorityResponse
  property_count: 16
  slug: agentsolve-io-payment-authority-response
- name: ProblemDetailResponse
  property_count: 19
  slug: agentsolve-io-problem-detail-response
- name: QuoteResponse
  property_count: 45
  slug: agentsolve-io-quote-response
jsonld:
- class_count: 120
  name: Agentsolve Io Context
  property_count: 521
  slug: agentsolve-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.agentsolve.io requiring OAuth; 36 tools listed.
  name: AgentSolve MCP Server
  slug: agentsolve-mcp-server
modified: '2026-12-24'
name: AgentSolve
nav: Providers
network: true
overview: 'AgentSolve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Auth.md API, Billing API, Bug Reports API, and 13 more. Tagged areas include Company, Optimization, Operations Research, AI Agents, and MCP.


  The AgentSolve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentSolve''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 41 more developer resources.'
plans:
- name: AgentSolve Plans Pricing
  plan_count: 3
  slug: agentsolve-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 7
  name: AgentSolve Rate Limits
  slug: agentsolve-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: AgentSolve API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 8
  slug: agentsolve-io-rules
scopes:
- name: AgentSolve Scopes
  scope_count: 7
  slug: agentsolve-io-scopes
  summary_line: 7 scopes
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.07
      facet: regulatory
      mean: 15.1
      score: 62.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.34
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 62.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AgentSolve Authentication
  slug: agentsolve-io-authentication
  summary_line: http/oauth2-jwt-bearer · 2 schemes
- kind: domain-security
  name: AgentSolve Domain Security
  slug: agentsolve-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AgentSolve Vulnerability Disclosure
  slug: agentsolve-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: agentsolve-io-cancel-or-dispute-job
  slug: agentsolve-io-cancel-or-dispute-job
  url: https://artifacts.apis.io/agentsolve-io/skills/agentsolve-io-cancel-or-dispute-job.md
- name: agentsolve-io-fund-account-credit
  slug: agentsolve-io-fund-account-credit
  url: https://artifacts.apis.io/agentsolve-io/skills/agentsolve-io-fund-account-credit.md
- name: agentsolve-io-solve-optimization-problem
  slug: agentsolve-io-solve-optimization-problem
  url: https://artifacts.apis.io/agentsolve-io/skills/agentsolve-io-solve-optimization-problem.md
slug: agentsolve-io
tags:
- Company
- Optimization
- Operations Research
- AI Agents
- MCP
- Marketplace
- Solvers
- Vehicle Routing
- Scheduling
- x402
website: https://agentsolve.io/
---
