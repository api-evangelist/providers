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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 5
  name: hoop.dev Agentic Access
  operation_count: 263
  slug: hoopdev-agentic-access
  summary_line: 263 operations · 143 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: gRPC Transport service (PreConnect, bidirectional streaming Connect, HealthCheck) spoken between hoop agents and the hoop gateway, published as common/proto/transport.proto in the open-source hoophq/h
  name: Hoop Agent Transport gRPC
  slug: hoop-agent-transport-grpc
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Access Request Rules API from hoop.dev, for access request rules.
  name: hoop.dev Access Request Rules API
  slug: hoopdev-access-request-rules-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Agents API from hoop.dev, for agents.
  name: hoop.dev Agents API
  slug: hoopdev-agents-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The AI Agents API from hoop.dev, for ai agents.
  name: hoop.dev AI Agents API
  slug: hoopdev-ai-agents-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The AI API from hoop.dev, for ai.
  name: hoop.dev AI API
  slug: hoopdev-ai-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The API Keys API from hoop.dev, for api keys.
  name: hoop.dev API Keys API
  slug: hoopdev-api-keys-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Approvals API from hoop.dev, for approvals.
  name: hoop.dev Approvals API
  slug: hoopdev-approvals-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Attributes API from hoop.dev, for attributes.
  name: hoop.dev Attributes API
  slug: hoopdev-attributes-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: Security audit log API. Only users in the **admin** group can access these endpoints. Audit log entries record security-relevant events (who performed an action, when, on which resource, and whether i
  name: hoop.dev Audit Logs API
  slug: hoopdev-audit-logs-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: Hoop implements Oauth2 and OIDC protocol to authenticate users in the system. To obtain a valid access token users need to authenticate in their own identity provider which is generated as a JSON resp
  name: hoop.dev Authentication API
  slug: hoopdev-authentication-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The AWS API from hoop.dev, for aws.
  name: hoop.dev AWS API
  slug: hoopdev-aws-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Connections API from hoop.dev, for connections.
  name: hoop.dev Connections API
  slug: hoopdev-connections-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Data Masking Rules API from hoop.dev, for data masking rules.
  name: hoop.dev Data Masking Rules API
  slug: hoopdev-data-masking-rules-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Feature Flags API from hoop.dev, for feature flags.
  name: hoop.dev Feature Flags API
  slug: hoopdev-feature-flags-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: Features available in the gateway. See also **Plugin** resources.
  name: hoop.dev Features API
  slug: hoopdev-features-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Federation API from hoop.dev, for federation.
  name: hoop.dev Federation API
  slug: hoopdev-federation-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Guard Rails API from hoop.dev, for guard rails.
  name: hoop.dev Guard Rails API
  slug: hoopdev-guard-rails-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Jira API from hoop.dev, for jira.
  name: hoop.dev Jira API
  slug: hoopdev-jira-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Live Events API from hoop.dev, for live events.
  name: hoop.dev Live Events API
  slug: hoopdev-live-events-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Machine Identities API from hoop.dev, for machine identities.
  name: hoop.dev Machine Identities API
  slug: hoopdev-machine-identities-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Organization Management API from hoop.dev, for organization management.
  name: hoop.dev Organization Management API
  slug: hoopdev-organization-management-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Plugins API from hoop.dev, for plugins.
  name: hoop.dev Plugins API
  slug: hoopdev-plugins-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: Proxy manager endpoints controls how clients connect via gRPC in the gateway. These endpoints are meant to be used when a client is initialized via `hoop proxy-manager`.
  name: hoop.dev Proxy Manager API
  slug: hoopdev-proxy-manager-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Reports API from hoop.dev, for reports.
  name: hoop.dev Reports API
  slug: hoopdev-reports-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Resources API from hoop.dev, for resources.
  name: hoop.dev Resources API
  slug: hoopdev-resources-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Rulepacks API from hoop.dev, for rulepacks.
  name: hoop.dev Rulepacks API
  slug: hoopdev-rulepacks-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Runbooks API from hoop.dev, for runbooks.
  name: hoop.dev Runbooks API
  slug: hoopdev-runbooks-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Search API from hoop.dev, for search.
  name: hoop.dev Search API
  slug: hoopdev-search-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Server Logs API from hoop.dev, for server logs.
  name: hoop.dev Server Logs API
  slug: hoopdev-server-logs-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: Routes used to manage and obtain information about the runtime server.
  name: hoop.dev Server Management API
  slug: hoopdev-server-management-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Session Metrics API from hoop.dev, for session metrics.
  name: hoop.dev Session Metrics API
  slug: hoopdev-session-metrics-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Sessions API from hoop.dev, for sessions.
  name: hoop.dev Sessions API
  slug: hoopdev-sessions-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The Sidecars API from hoop.dev, for sidecars.
  name: hoop.dev Sidecars API
  slug: hoopdev-sidecars-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: The SPIFFE API from hoop.dev, for spiffe.
  name: hoop.dev SPIFFE API
  slug: hoopdev-spiffe-api
- baseURL: https://use.hoop.dev/api
  baseurl_source: declared
  description: Users are active and assigned to the default organization when they signup. A user could be set to an inactive state preventing it from accessing the platform, however it’s recommended to manage the s
  name: hoop.dev User Management API
  slug: hoopdev-user-management-api
artifact_total: 53
common:
- group: agent
  href: https://artifacts.apis.io/hoopdev/agentic-access/hoopdev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hoopdev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hoopdev/plans/hoopdev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hoopdev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/rules/hoopdev-rules.yml
  title: ''
  type: Spectral
  url: rules/hoopdev-rules.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/json-ld/hoopdev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hoopdev-context.jsonld
- group: design
  href: https://artifacts.apis.io/hoopdev/vocabulary/hoopdev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hoopdev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hoopdev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/data-model/hoopdev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hoopdev-data-model.yml
- group: build
  href: https://artifacts.apis.io/hoopdev/cli/hoopdev-cli.yml
  title: ''
  type: CLI
  url: cli/hoopdev-cli.yml
- group: operate
  href: https://artifacts.apis.io/hoopdev/changelog/hoopdev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hoopdev-changelog.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/conventions/hoopdev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hoopdev-conventions.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/lifecycle/hoopdev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hoopdev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/errors/hoopdev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hoopdev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hoopdev/conformance/hoopdev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hoopdev-conformance.yml
- group: other
  href: https://artifacts.apis.io/hoopdev/overlays/hoopdev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hoopdev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hoopdev/llms/hoopdev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoopdev-llms.txt
- group: build
  href: https://artifacts.apis.io/hoopdev/mcp/hoopdev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hoopdev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hoopdev/mcp/hoopdev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hoopdev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hoopdev/well-known/hoopdev-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hoopdev-help-security.txt
- group: agent
  href: https://artifacts.apis.io/hoopdev/well-known/hoopdev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoopdev-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoopdev/hosts/hoopdev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoopdev-hosts.yml
- group: build
  href: https://artifacts.apis.io/hoopdev/integrations/hoopdev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hoopdev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hoopdev/vendors/hoopdev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoopdev-vendors.yml
- group: build
  href: https://artifacts.apis.io/hoopdev/packages/hoopdev-packages.yml
  title: ''
  type: SDKs
  url: packages/hoopdev-packages.yml
- group: build
  href: https://artifacts.apis.io/hoopdev/packages/hoopdev-packages.yml
  title: ''
  type: Packages
  url: packages/hoopdev-packages.yml
- group: auth
  href: https://artifacts.apis.io/hoopdev/scopes/hoopdev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hoopdev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hoopdev/authentication/hoopdev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hoopdev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hoop.dev
- group: docs
  title: ''
  type: Documentation
  url: https://hoop.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hoop.dev/docs/api-reference/server-management/get-mcp-oauth-authorization-server-metadata
- group: start
  title: ''
  type: GettingStarted
  url: https://hoop.dev/docs/introduction/quickstart
- group: operate
  title: ''
  type: Support
  url: https://hoop.dev/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hoop.dev/en/
- group: company
  title: ''
  type: Blog
  url: https://hoop.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hoop.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hoop.dev/start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hoophq
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hoop.dev
- group: agent
  title: ''
  type: LLMsTxt
  url: https://hoop.dev/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hoopdev
- group: other
  title: ''
  type: X
  url: https://x.com/hoopdotdev
- group: auth
  href: https://artifacts.apis.io/hoopdev/security/hoopdev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoopdev-domain-security.yml
created: '2026-12-16'
description: 'hoop.dev builds runtime controls for AI agents and engineers: an open-source access gateway and sidecar proxy that sits between coding assistants, agents, and people and the production databases, Kubernetes clusters, servers, and APIs they touch. It masks sensitive data from models on live traffic, applies guardrails and risk scoring to each query or command, routes risky actions to human-in-the-loop approvals, and records sessions for audit, without code changes or new credentials. Backed by Y Combinator; its trust center reports SOC 2 Type 2 compliance.'
image: https://hoop.dev/opengraph-image-12o0cb.jpg
json_schemas:
- name: openapi.ConnectionPatch
  property_count: 18
  slug: hoopdev-openapi-connection-patch
- name: openapi.Connection
  property_count: 34
  slug: hoopdev-openapi-connection
- name: openapi.Review
  property_count: 22
  slug: hoopdev-openapi-review
- name: openapi.Session
  property_count: 32
  slug: hoopdev-openapi-session
- name: openapi.SidecarCreateResponse
  property_count: 23
  slug: hoopdev-openapi-sidecar-create-response
- name: openapi.SidecarResponse
  property_count: 22
  slug: hoopdev-openapi-sidecar-response
jsonld:
- class_count: 120
  name: Hoopdev Context
  property_count: 282
  slug: hoopdev-context
layout: provider
mcp_servers:
- description: Hoop's gateway (Control Plane) ships a built-in Model Context Protocol server that exposes the gateway as ~50 tools an AI agent can call, at https://<your-gateway>/api/mcp over streamable HTTP. Authen
  name: hoop.dev MCP server
  slug: hoop-dev-mcp-server
modified: '2026-12-16'
name: hoop.dev
nav: Providers
network: true
overview: 'hoop.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Access Request Rules API, Agents API, AI Agents API, and 32 more. Tagged areas include Company, AI Agents, Access Gateway, Data Masking, and Guardrails.


  The hoop.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  hoop.dev''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: hoop.dev Plans Pricing
  plan_count: 2
  slug: hoopdev-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: hoop.dev Rate Limits
  slug: hoopdev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: hoop.dev API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 11
  slug: hoopdev-rules
scopes:
- name: hoop.dev Scopes
  scope_count: 3
  slug: hoopdev-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.25
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.4
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 87.8
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: hoop.dev Authentication
  slug: hoopdev-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: hoop.dev Domain Security
  slug: hoopdev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: audit-sessions
  slug: hoopdev-audit-sessions
  url: https://artifacts.apis.io/hoopdev/skills/hoopdev-audit-sessions.md
- name: review-approval-request
  slug: hoopdev-review-approval-request
  url: https://artifacts.apis.io/hoopdev/skills/hoopdev-review-approval-request.md
- name: run-governed-query
  slug: hoopdev-run-governed-query
  url: https://artifacts.apis.io/hoopdev/skills/hoopdev-run-governed-query.md
slug: hoopdev
tags:
- Company
- AI Agents
- Access Gateway
- Data Masking
- Guardrails
- Database Access
- Security
- Open Source
- Proxy
website: https://hoop.dev
---
