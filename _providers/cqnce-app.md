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
  - security
  - sandbox
  trial: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 3
  name: cQnce Agentic Access
  operation_count: 106
  slug: cqnce-app-agentic-access
  summary_line: 106 operations · 69 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Agent management by tenant admins (requires tenant JWT)
  name: cQnce Agents – Admin API
  slug: cqnce-app-agents-admin-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Agent self-service routes (requires agent JWT)
  name: cQnce Agents – Self API
  slug: cqnce-app-agents-self-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Alarm / notification configuration (requires tenant JWT)
  name: cQnce Alarms API
  slug: cqnce-app-alarms-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Agent OTP-based registration and login
  name: cQnce Auth – Agent API
  slug: cqnce-app-auth-agent-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Tenant / admin registration and login
  name: cQnce Auth – Tenant API
  slug: cqnce-app-auth-tenant-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Webhook callback management for a project (requires tenant JWT)
  name: cQnce Callbacks API
  slug: cqnce-app-callbacks-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  conformant_ops: 1
  description: Server health check
  name: cQnce Health API
  slug: cqnce-app-health-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Request audit logs (requires tenant JWT)
  name: cQnce Logs API
  slug: cqnce-app-logs-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Project management (requires tenant JWT)
  name: cQnce Projects API
  slug: cqnce-app-projects-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Public endpoints (no authentication required)
  name: cQnce Public API
  slug: cqnce-app-public-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Authorization request submission and management
  name: cQnce Requests API
  slug: cqnce-app-requests-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Routing rule management for a project (requires tenant JWT)
  name: cQnce Routing Rules API
  slug: cqnce-app-routing-rules-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Subscription plan and billing management (requires tenant JWT)
  name: cQnce Subscriptions API
  slug: cqnce-app-subscriptions-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Agent team management (requires tenant JWT)
  name: cQnce Teams API
  slug: cqnce-app-teams-api
- baseURL: https://api.cqnce.app
  baseurl_source: declared
  description: Tenant user profile and settings (requires tenant JWT)
  name: cQnce Users API
  slug: cqnce-app-users-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/cqnce-app/capabilities/cqnce-app-capability-edges.yml
  title: cQnce Business Capability Map
  type: CapabilityMap
  url: capabilities/cqnce-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/cqnce-app/changelog/cqnce-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cqnce-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/cqnce-app/agentic-access/cqnce-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cqnce-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cqnce-app/rate-limits/cqnce-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cqnce-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cqnce-app/plans/cqnce-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cqnce-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cqnce-app/rules/cqnce-app-rules.yml
  title: ''
  type: Spectral
  url: rules/cqnce-app-rules.yml
- group: design
  href: https://artifacts.apis.io/cqnce-app/json-ld/cqnce-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cqnce-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/cqnce-app/vocabulary/cqnce-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cqnce-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cqnce-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cqnce-app/data-model/cqnce-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cqnce-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/cqnce-app/conventions/cqnce-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cqnce-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/cqnce-app/sandbox/cqnce-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cqnce-app-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cqnce.app/en/security
- group: design
  href: https://artifacts.apis.io/cqnce-app/lifecycle/cqnce-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cqnce-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cqnce-app/errors/cqnce-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cqnce-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cqnce-app/conformance/cqnce-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cqnce-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/cqnce-app/overlays/cqnce-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cqnce-app-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cqnce-app/mcp/cqnce-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cqnce-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cqnce-app/mcp/cqnce-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cqnce-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cqnce-app/well-known/cqnce-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cqnce-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cqnce-app/hosts/cqnce-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cqnce-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/cqnce-app/integrations/cqnce-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cqnce-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cqnce-app/vendors/cqnce-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cqnce-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/cqnce-app/packages/cqnce-app-packages.yml
  title: ''
  type: SDKs
  url: packages/cqnce-app-packages.yml
- group: build
  href: https://artifacts.apis.io/cqnce-app/packages/cqnce-app-packages.yml
  title: ''
  type: Packages
  url: packages/cqnce-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/cqnce-app/authentication/cqnce-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cqnce-app-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cqnce.app/
- group: auth
  href: https://artifacts.apis.io/cqnce-app/security/cqnce-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cqnce-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cqnce-app/security/cqnce-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cqnce-app-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cqnce.app/en/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://cqnce.app/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://cqnce.app/en/api-docs
- group: company
  title: ''
  type: Blog
  url: https://cqnce.app/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cqnce.app/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cqnce.app/en/privacy
- group: auth
  title: ''
  type: Security
  url: https://cqnce.app/en/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cqnce.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cqnce-app
- group: operate
  title: ''
  type: Support
  url: https://cqnce.app/en/contact
- group: operate
  title: ''
  type: FAQ
  url: https://cqnce.app/en/faq
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.cqnce.app/register
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/134414016
- group: other
  title: ''
  type: X
  url: https://x.com/_cQnce
- group: other
  href: https://artifacts.apis.io/cqnce-app/privacy/cqnce-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cqnce-app-privacy-policy.yml
created: '2026-11-04'
description: cQnce (pronounced /ˈsiːkwəns/) is human authorization infrastructure for high-risk automated actions. Applications, automations and AI agents call its API (e.g. POST /v1/requests) to pause a sensitive operation such as a payment, refund or production-access change, route a pre-action approval request to verified human approvers on mobile using parallel, serial, majority or chain routing rules, and resume securely through ECDSA P-256 signed decisions and HMAC-SHA256 signed webhooks. It offers six SDKs plus an MCP server for AI-agent tool approval and a free developer plan. cQnce is operated by TECH S.r.l. (VAT IT03532980103), Genova, Italy.
image: https://cqnce.app/screenshots/mobile-dashboard.png
json_schemas:
- name: AgentInvite
  property_count: 9
  slug: cqnce-app-agent-invite
- name: AgentResponse
  property_count: 10
  slug: cqnce-app-agent-response
- name: Agent
  property_count: 8
  slug: cqnce-app-agent
- name: AgentTeamMember
  property_count: 4
  slug: cqnce-app-agent-team-member
- name: AgentTeam
  property_count: 5
  slug: cqnce-app-agent-team
- name: ApiLog
  property_count: 14
  slug: cqnce-app-api-log
- name: AuthRequest
  property_count: 14
  slug: cqnce-app-auth-request
- name: ProjectCallback
  property_count: 7
  slug: cqnce-app-project-callback
- name: Project
  property_count: 13
  slug: cqnce-app-project
- name: RoutingRule
  property_count: 18
  slug: cqnce-app-routing-rule
- name: SubscriptionPlan
  property_count: 16
  slug: cqnce-app-subscription-plan
- name: User
  property_count: 6
  slug: cqnce-app-user
jsonld:
- class_count: 20
  name: Cqnce App Context
  property_count: 101
  slug: cqnce-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cqnce.app requiring OAuth; 27 tools listed.
  name: cQnce MCP
  slug: cqnce-mcp
modified: '2026-11-04'
name: cQnce
nav: Providers
network: true
overview: 'cQnce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents – Admin API, Agents – Self API, Alarms API, and 12 more. Tagged areas include Company, Human-in-the-loop, Approvals, Authorization, and AI Agents.


  The cQnce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cQnce''s developer surface includes changelog, sandbox, authentication, getting-started guide, API reference, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: cQnce Plans Pricing
  plan_count: 3
  slug: cqnce-app-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: cQnce Rate Limits
  slug: cqnce-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: cQnce API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 6
  slug: cqnce-app-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.31
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 71.5
    discoverability: 68.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: cQnce Authentication
  slug: cqnce-app-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: cQnce Domain Security
  slug: cqnce-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: cQnce Trust Center
  slug: cqnce-app-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: configure-approval-routing
  slug: cqnce-app-configure-approval-routing
  url: https://artifacts.apis.io/cqnce-app/skills/cqnce-app-configure-approval-routing.md
- name: configure-decision-webhook
  slug: cqnce-app-configure-decision-webhook
  url: https://artifacts.apis.io/cqnce-app/skills/cqnce-app-configure-decision-webhook.md
- name: request-human-approval
  slug: cqnce-app-request-human-approval
  url: https://artifacts.apis.io/cqnce-app/skills/cqnce-app-request-human-approval.md
slug: cqnce-app
tags:
- Company
- Human-in-the-loop
- Approvals
- Authorization
- AI Agents
- MCP
- Webhook
- Workflows
- Audit
website: https://cqnce.app/
---
