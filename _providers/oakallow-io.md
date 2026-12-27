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
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: oakallow Agentic Access
  operation_count: 102
  slug: oakallow-io-agentic-access
  summary_line: 102 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Rolled-up execution and approval metrics for the dashboard.
  name: oakallow Activity API
  slug: oakallow-io-activity-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Human-in-the-loop workflow. An agent requests approval, a human decides, and the state machine transitions through pending → approved / denied / expired / cancelled.
  name: oakallow Approvals API
  slug: oakallow-io-approvals-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: 'Read-only access to your own billing records: balances, the full transaction history, monthly statements and daily usage. Requires a billing key (`oak_bill_...`) that a team owner creates on the Billi'
  name: oakallow Billing API
  slug: oakallow-io-billing-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Write and query the immutable execution audit log. Every billable operation (permission checks, approvals) automatically logs a row; callers can also log tool invocations directly.
  name: oakallow Executions API
  slug: oakallow-io-executions-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Health check, OAuth Protected Resource Metadata, and internal service-to-service endpoints. Hidden from the default Scalar view.
  name: oakallow Internal API
  slug: oakallow-io-internal-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: 'Call oakallow with no API key. A team owner or admin adds a **trusted workload** on the API Access page (Trusted Workloads tab): the software it trusts, the org it works in, and standard or management'
  name: oakallow Keyless API
  slug: oakallow-io-keyless-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: The verb vocabulary used in permission rules — `read`, `write`, `send`, and so on. Method names are developer-defined and reused across rules.
  name: oakallow Methods API
  slug: oakallow-io-methods-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: For an MCP server you write. Before each governed tool call it asks oakallow (`/v1/oakguard/authorize`), runs only what was cleared, and reports the outcome (`/v1/oakguard/complete`). An approval is b
  name: oakallow Oak Guard API
  slug: oakallow-io-oakguard-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: CRUD the top-level customer organizations that tools, tenants, resources, and permission rules are scoped to. Also exposes the per-org approval-webhook configuration.
  name: oakallow Organizations API
  slug: oakallow-io-organizations-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: 'For verified partners, as a trusted workload on an authority: software that proves who it is with its platform''s identity (GitHub Actions, Kubernetes, Google Cloud, Azure, Vercel) or a key pair, and e'
  name: oakallow Partners API
  slug: oakallow-io-partners-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: The 12-level rule table that the `/v1/permissions/check` resolver walks. Rules combine optional tenant, resource, tool, method, and tag filters with a permission verdict.
  name: oakallow Permission Rules API
  slug: oakallow-io-permissionrules-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Resolve whether an AI agent's proposed tool call is allowed, requires human approval, or is disabled. This is the hot path — each call is billed at $0.00025 and logged to the execution audit trail.
  name: oakallow Permissions API
  slug: oakallow-io-permissions-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Developer-defined targets (files, databases, channels, rows in a CRM, etc.) that permission rules can attach to. Resources can be org-scoped or tenant-scoped.
  name: oakallow Resources API
  slug: oakallow-io-resources-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: 'Whether oakallow is working right now: the API, the MCP server, the dashboard and the docs MCP. No key, free, and callable from any website, so you can show it in your own dashboard. It is served from'
  name: oakallow Status API
  slug: oakallow-io-status-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Sub-org customer segmentation. Tenants scope permission rules and resources under an organization, letting a single developer account serve multiple end-customer workspaces.
  name: oakallow Tenants API
  slug: oakallow-io-tenants-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: Mint short-lived HMAC-signed run tokens that bind a tool, a keyed parameters fingerprint, and an expiry. Pass the token id when you log the execution so the audit row records which token the run used.
  name: oakallow Tokens API
  slug: oakallow-io-tokens-api
- baseURL: https://api.oakallow.io
  baseurl_source: declared
  description: CRUD the tool catalog for an organization. Each tool carries its risk level, parameter schema, default permission, and status (draft → testing → approved → disabled).
  name: oakallow Tools API
  slug: oakallow-io-tools-api
artifact_total: 36
asyncapis:
- description: ''
  name: Oakallow Io Webhooks
  slug: oakallow-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/oakallow-io/agentic-access/oakallow-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oakallow-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oakallow-io/rate-limits/oakallow-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oakallow-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oakallow-io/plans/oakallow-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oakallow-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/rules/oakallow-io-rules.yml
  title: ''
  type: Spectral
  url: rules/oakallow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/json-ld/oakallow-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oakallow-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/oakallow-io/vocabulary/oakallow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oakallow-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oakallow-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/asyncapi/oakallow-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oakallow-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/data-model/oakallow-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oakallow-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/conventions/oakallow-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oakallow-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/conventions/oakallow-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oakallow-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/oakallow-io/sandbox/oakallow-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oakallow-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/oakallow-io/authentication/oakallow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oakallow-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/lifecycle/oakallow-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oakallow-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/errors/oakallow-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/oakallow-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/errors/oakallow-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oakallow-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oakallow-io/conformance/oakallow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oakallow-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/oakallow-io/overlays/oakallow-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oakallow-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/oakallow-io/llms/oakallow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oakallow-io-llms.txt
- group: build
  href: https://artifacts.apis.io/oakallow-io/mcp/oakallow-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/oakallow-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oakallow-io/mcp/oakallow-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oakallow-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oakallow-io/well-known/oakallow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oakallow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oakallow-io/hosts/oakallow-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oakallow-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/oakallow-io/integrations/oakallow-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oakallow-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oakallow-io/vendors/oakallow-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oakallow-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/oakallow-io/packages/oakallow-io-packages.yml
  title: ''
  type: SDKs
  url: packages/oakallow-io-packages.yml
- group: build
  href: https://artifacts.apis.io/oakallow-io/packages/oakallow-io-packages.yml
  title: ''
  type: Packages
  url: packages/oakallow-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oakallow.com/faq/how-quickly-can-i-get-started
- group: auth
  href: https://artifacts.apis.io/oakallow-io/scopes/oakallow-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oakallow-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/oakallow-io/security/oakallow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oakallow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oakallow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.oakallow.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.oakallow.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oakallow.com/faq/for/developers
- group: company
  title: ''
  type: Blog
  url: https://www.oakallow.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oakallow.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://oakallow.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oakallow.com/
- group: auth
  title: ''
  type: Security
  url: https://www.oakallow.com/info/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oakallow
- group: start
  title: ''
  type: SignUp
  url: https://www.oakallow.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oakallow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oakallow.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.oakallow.com/about
created: '2026-12-24'
description: 'oakallow, built by Islemonics Studios LLC, is security infrastructure for AI agents: it checks every tool call an agent makes before it runs (allowed, needs approval or blocked), routes risky calls to a person for approval in the oakallow mobile app, Slack, Discord or chat, and signs and records every decision as a verifiable receipt. Developers integrate through a REST API or an MCP connector, and a read-only docs MCP server exposes the API documentation to agents.'
image: https://www.oakallow.com/oakallow-shield-icon-512.png
json_schemas:
- name: ApprovalRequest
  property_count: 18
  slug: oakallow-io-approval-request
- name: ExecutionLog
  property_count: 15
  slug: oakallow-io-execution-log
- name: PermissionDecision
  property_count: 13
  slug: oakallow-io-permission-decision
- name: RunToken
  property_count: 6
  slug: oakallow-io-run-token
- name: ServiceIncident
  property_count: 10
  slug: oakallow-io-service-incident
- name: Tool
  property_count: 22
  slug: oakallow-io-tool
jsonld:
- class_count: 30
  name: Oakallow Io Context
  property_count: 143
  slug: oakallow-io-context
layout: provider
mcp_servers:
- description: 'The oakallow MCP connector is the governance server agents call at run time. It checks each tool call against the org''s permission rules (allowed, requires approval, blocked), routes risky calls to a '
  name: oakallow MCP connector
  slug: oakallow-mcp-connector
modified: '2026-12-24'
name: oakallow
nav: Providers
network: true
overview: 'oakallow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Activity API, Approvals API, Billing API, and 14 more. Tagged areas include Company, AI Agents, Agent Security, MCP, and Approvals.


  The oakallow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  oakallow''s developer surface includes sandbox, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: oakallow Plans Pricing
  plan_count: 8
  slug: oakallow-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: oakallow Rate Limits
  slug: oakallow-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: oakallow API Rules
  rule_count: 73
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 11
  slug: oakallow-io-rules
scopes:
- name: oakallow Scopes
  scope_count: 3
  slug: oakallow-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 77.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 65.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 80.0
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: oakallow Authentication
  slug: oakallow-io-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: oakallow Domain Security
  slug: oakallow-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: gate-tool-call
  slug: oakallow-io-gate-tool-call
  url: https://artifacts.apis.io/oakallow-io/skills/oakallow-io-gate-tool-call.md
- name: oakguard-governed-call
  slug: oakallow-io-oakguard-governed-call
  url: https://artifacts.apis.io/oakallow-io/skills/oakallow-io-oakguard-governed-call.md
- name: set-up-org-rules
  slug: oakallow-io-set-up-org-rules
  url: https://artifacts.apis.io/oakallow-io/skills/oakallow-io-set-up-org-rules.md
slug: oakallow-io
tags:
- Company
- AI Agents
- Agent Security
- MCP
- Approvals
- Human-in-the-loop
- Authorization
- Audit
website: https://www.oakallow.com/
---
