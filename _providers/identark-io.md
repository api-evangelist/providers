---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 4
  name: IdentArk Agentic Access
  operation_count: 120
  slug: identark-io-agentic-access
  summary_line: 120 operations · 64 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP endpoint published in the official MCP registry as io.identark/gateway: a zero-secret MCP gateway that proxies registered tool servers with risk-scored, audited tool calls a'
  name: IdentArk MCP Gateway
  slug: identark-mcp-gateway
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The acs API from IdentArk, for acs.
  name: IdentArk Acs API
  slug: identark-io-acs-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The admin API from IdentArk, for admin.
  name: IdentArk Admin API
  slug: identark-io-admin-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The agbom API from IdentArk, for agbom.
  name: IdentArk Agbom API
  slug: identark-io-agbom-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The agents API from IdentArk, for agents.
  name: IdentArk Agents API
  slug: identark-io-agents-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The audit API from IdentArk, for audit.
  name: IdentArk Audit API
  slug: identark-io-audit-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The auth API from IdentArk, for auth.
  name: IdentArk Auth API
  slug: identark-io-auth-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The billing API from IdentArk, for billing.
  name: IdentArk Billing API
  slug: identark-io-billing-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The config API from IdentArk, for config.
  name: IdentArk Config API
  slug: identark-io-config-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The credentials API from IdentArk, for credentials.
  name: IdentArk Credentials API
  slug: identark-io-credentials-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The files API from IdentArk, for files.
  name: IdentArk Files API
  slug: identark-io-files-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The Health API from IdentArk, for health.
  name: IdentArk Health API
  slug: identark-io-health-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The key-rotation API from IdentArk, for key-rotation.
  name: IdentArk Key Rotation API
  slug: identark-io-key-rotation-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The llm API from IdentArk, for llm.
  name: IdentArk Llm API
  slug: identark-io-llm-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The mcp API from IdentArk, for mcp.
  name: IdentArk MCP API
  slug: identark-io-mcp-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The messages API from IdentArk, for messages.
  name: IdentArk Messages API
  slug: identark-io-messages-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The newsletter API from IdentArk, for newsletter.
  name: IdentArk Newsletter API
  slug: identark-io-newsletter-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The notifications API from IdentArk, for notifications.
  name: IdentArk Notifications API
  slug: identark-io-notifications-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The org API from IdentArk, for org.
  name: IdentArk Org API
  slug: identark-io-org-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The orgs API from IdentArk, for orgs.
  name: IdentArk Orgs API
  slug: identark-io-orgs-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The regions API from IdentArk, for regions.
  name: IdentArk Regions API
  slug: identark-io-regions-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The roles API from IdentArk, for roles.
  name: IdentArk Roles API
  slug: identark-io-roles-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The sessions API from IdentArk, for sessions.
  name: IdentArk Sessions API
  slug: identark-io-sessions-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The settings API from IdentArk, for settings.
  name: IdentArk Settings API
  slug: identark-io-settings-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The stats API from IdentArk, for stats.
  name: IdentArk Stats API
  slug: identark-io-stats-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The team API from IdentArk, for team.
  name: IdentArk Team API
  slug: identark-io-team-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The webhook-endpoints API from IdentArk, for webhook-endpoints.
  name: IdentArk Webhook Endpoints API
  slug: identark-io-webhook-endpoints-api
- baseURL: https://api.identark.io
  baseurl_source: declared
  description: The webhooks API from IdentArk, for webhooks.
  name: IdentArk Webhooks API
  slug: identark-io-webhooks-api
artifact_total: 49
common:
- group: agent
  href: https://artifacts.apis.io/identark-io/mcp/identark-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/identark-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/identark-io/agentic-access/identark-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/identark-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/identark-io/rate-limits/identark-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/identark-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/identark-io/rules/identark-io-rules.yml
  title: ''
  type: Spectral
  url: rules/identark-io-rules.yml
- group: design
  href: https://artifacts.apis.io/identark-io/json-ld/identark-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/identark-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/identark-io/vocabulary/identark-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/identark-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/identark-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/identark-io/data-model/identark-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/identark-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/identark-io/cli/identark-io-cli.yml
  title: ''
  type: CLI
  url: cli/identark-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/identark-io/changelog/identark-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/identark-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/identark-io/conventions/identark-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/identark-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/identark-io/lifecycle/identark-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/identark-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/identark-io/errors/identark-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/identark-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/identark-io/conformance/identark-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/identark-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/identark-io/overlays/identark-io-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/identark-io-control-plane-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/identark-io/llms/identark-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/identark-io-llms.txt
- group: other
  href: https://artifacts.apis.io/identark-io/hosts/identark-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/identark-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/identark-io/integrations/identark-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/identark-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/identark-io/vendors/identark-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/identark-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/identark-io/packages/identark-io-packages.yml
  title: ''
  type: SDKs
  url: packages/identark-io-packages.yml
- group: build
  href: https://artifacts.apis.io/identark-io/packages/identark-io-packages.yml
  title: ''
  type: Packages
  url: packages/identark-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://identark.io/security
- group: auth
  href: https://artifacts.apis.io/identark-io/authentication/identark-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/identark-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/identark-io/security/identark-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/identark-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/identark-io/security/identark-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/identark-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/identark-io/security/identark-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/identark-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://identark.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.identark.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.identark.io/api-reference/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.identark.io/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://identark.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/identArk
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/identArk/identark/releases
- group: start
  title: ''
  type: Login
  url: https://identark.io/login
- group: start
  title: ''
  type: SignUp
  url: https://identark.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://identark.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://identark.io/terms
- group: company
  title: ''
  type: Partners
  url: https://identark.io/partners
- group: other
  title: ''
  type: Subprocessors
  url: https://identark.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://docs.identark.io/guides/security/
- group: other
  title: ''
  type: ExitAssistance
  url: https://docs.identark.io/guides/security/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/identArk/identark
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/identArk/identark-js
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/identArk/identark-cli
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://identark.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://identark.io/dpa
created: '2026-12-25'
description: 'IdentArk is a control plane for AI agents: agents receive a scoped, expiring session or csk_ key instead of provider API keys, risky MCP tool calls are risk-scored and paused for human approval, and every credential access, model call and decision is written to a tamper-evident audit trail. Its Control Plane REST API covers credentials vaulting, agent registration, sessions with cost caps, governed LLM invocation, an MCP gateway with HITL approvals and policies, the ACS Guardian decision endpoint, audit and webhooks, alongside open-source Python and TypeScript SDKs and a CLI. The MCP registry lists it as IdentArk Gateway.'
image: https://identark.io/apple-touch-icon.png?v=20261009
json_schemas:
- name: HITLPolicyCreate
  property_count: 14
  slug: identark-io-hitlpolicy-create
- name: HITLPolicyResponse
  property_count: 11
  slug: identark-io-hitlpolicy-response
- name: MCPServerResponse
  property_count: 10
  slug: identark-io-mcpserver-response
- name: OrgInfoResponse
  property_count: 10
  slug: identark-io-org-info-response
- name: StatsResponse
  property_count: 11
  slug: identark-io-stats-response
- name: TokenVelocityResponse
  property_count: 12
  slug: identark-io-token-velocity-response
jsonld:
- class_count: 119
  name: Identark Io Context
  property_count: 246
  slug: identark-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.identark.io over streamable HTTP requiring an API key.
  name: IdentArk Gateway MCP server
  slug: identark-gateway
modified: '2026-12-25'
name: IdentArk
nav: Providers
network: true
overview: 'IdentArk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Acs API, Admin API, Agbom API, and 25 more. Tagged areas include Company, AI Agents, Agent Governance, MCP, and Secrets Management.


  The IdentArk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IdentArk''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 39 more developer resources.'
plans:
- name: IdentArk Plans Pricing
  plan_count: 0
  slug: identark-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: IdentArk Rate Limits
  slug: identark-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: IdentArk API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 10
  slug: identark-io-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.85
      facet: regulatory
      mean: 15.1
      score: 54.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.23
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: IdentArk Authentication
  slug: identark-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: IdentArk Domain Security
  slug: identark-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IdentArk Vulnerability Disclosure
  slug: identark-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: IdentArk Trust Center
  slug: identark-io-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: identark-io-acs-guardian-check
  slug: identark-io-acs-guardian-check
  url: https://artifacts.apis.io/identark-io/skills/identark-io-acs-guardian-check.md
- name: identark-io-audit-verify
  slug: identark-io-audit-verify
  url: https://artifacts.apis.io/identark-io/skills/identark-io-audit-verify.md
- name: identark-io-governed-llm-call
  slug: identark-io-governed-llm-call
  url: https://artifacts.apis.io/identark-io/skills/identark-io-governed-llm-call.md
- name: identark-io-key-rotation
  slug: identark-io-key-rotation
  url: https://artifacts.apis.io/identark-io/skills/identark-io-key-rotation.md
- name: identark-io-mcp-hitl-approval
  slug: identark-io-mcp-hitl-approval
  url: https://artifacts.apis.io/identark-io/skills/identark-io-mcp-hitl-approval.md
slug: identark-io
tags:
- Company
- AI Agents
- Agent Governance
- MCP
- Secrets Management
- Human-in-the-loop
- Audit
- LLM Gateway
website: https://identark.io/
---
