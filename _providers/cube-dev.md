---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 9
apis:
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Audit Logs API from Cube Dev — 1 operation(s) for audit logs.
  name: Cube Dev Audit Logs API
  phrasing_intents:
  - id: get_api_v1_audit_logs_export
    intent: Export audit log entries
    question: Can I export audit log entries for a time range?
  phrasing_ops: 1
  slug: cube-dev-audit-logs-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Build API from Cube Dev — 1 operation(s) for build.
  name: Cube Dev Build API
  phrasing_intents:
  - id: put_build_api_v1_deployments_deploymentid_branches_staging_environment
    intent: Enable staging on a deployment
    question: How do I turn on staging for a deployment?
  phrasing_ops: 1
  slug: cube-dev-build-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Cube Dev API API from Cube Dev — 1 operation(s) for cube dev api.
  name: Cube Dev Cube Dev API
  phrasing_intents:
  - id: get_v1_v1id
    intent: Load data via the REST API
    question: How do I fetch a dataset by its v1 ID over the REST API?
  phrasing_ops: 1
  slug: cube-dev-cube-dev-api-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Cube Js API from Cube Dev — 1 operation(s) for cube js.
  name: Cube Dev Cube Js API
  phrasing_intents:
  - id: get_cube_js_cube_master_install_cli_sh
    intent: Download the Cube CLI install script
    question: Where do I get the install script for the Cube CLI?
  phrasing_ops: 1
  slug: cube-dev-cube-js-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Cubejs Api API from Cube Dev — 2 operation(s) for cubejs api.
  name: Cube Dev Cubejs API
  phrasing_intents:
  - id: post_cubejs_api_v1_cubesql
    intent: Run a raw SQL query against Cube
    question: How do I run a SQL query against my Cube data model?
  - id: get_cubejs_api_v1_v1id
    intent: Load a saved Cube API v1 query
    question: How do I load a saved v1 query by its id?
  phrasing_ops: 2
  slug: cube-dev-cubejs-api-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Dashboard API from Cube Dev — 4 operation(s) for dashboard.
  name: Cube Dev Dashboard API
  phrasing_intents:
  - id: get_dashboard_publicid_comments
    intent: List comments on a public dashboard
    question: What comments have been left on a public dashboard?
  - id: post_dashboard_publicid_comments
    intent: Comment on a public dashboard
    question: How do I leave a comment on a public dashboard?
  - id: get_dashboard_publicid_comments_mentionable_users
    intent: List users who can be mentioned in a public dashboard
    question: Who can I mention in a comment on a public dashboard?
  - id: delete_dashboard_publicid_comments_commentid
    intent: Delete a comment on a public dashboard
    question: How do I delete a comment from a public dashboard?
  - id: patch_dashboard_publicid_comments_commentid
    intent: Edit a comment on a public dashboard
    question: How do I edit a comment on a public dashboard?
  - id: post_dashboard_publicid_comments_commentid_resolve
    intent: Resolve a comment thread on a public dashboard
    question: How do I mark a comment thread as resolved on a public dashboard?
  phrasing_ops: 6
  slug: cube-dev-dashboard-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Deployments API from Cube Dev — 6 operation(s) for deployments.
  name: Cube Dev Deployments API
  phrasing_intents:
  - id: get_api_v1_deployments
    intent: List deployments
    question: Which deployments exist in my account?
  - id: post_api_v1_deployments_deploymentid_dashboard_exports
    intent: Export a dashboard to a file
    question: How do I export a dashboard from a deployment to a CSV or Excel file?
  - id: get_api_v1_deployments_deploymentid_dashboard_exports_jobid
    intent: Check a dashboard export job
    question: Has my dashboard export finished?
  - id: get_api_v1_deployments_deploymentid_dashboard_exports_jobid_download
    intent: Download a dashboard export file
    question: How do I download the file from a finished dashboard export?
  - id: post_api_v1_deployments_deploymentid_environments_environmentid_tokens_for_meta_
    intent: Get a token for meta sync
    question: Can I get a short-lived token to sync metadata into a deployment?
  - id: get_api_v1_deployments_deploymentid_id
    intent: Get a deployment environment
    question: What are the details of one environment in my deployment?
  phrasing_ops: 6
  slug: cube-dev-deployments-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Embed API from Cube Dev — 3 operation(s) for embed.
  name: Cube Dev Embed API
  phrasing_intents:
  - id: get_api_v1_embed_dashboard_publicid_comments
    intent: List comments on an embedded dashboard
    question: Can I read the comments left on an embedded dashboard?
  - id: post_api_v1_embed_generate_session
    intent: Generate an embed session for a user
    question: How do I create an embed session so a user can view an embedded dashboard?
  - id: post_api_v1_embed_session_sessionid
    intent: Revoke an embed session
    question: How do I revoke an embedded session?
  phrasing_ops: 3
  slug: cube-dev-embed-api
- baseURL: https://YOUR_CUBE_CLOUD_HOST
  baseurl_source: declared
  description: The Embed Tenants API from Cube Dev — 2 operation(s) for embed tenants.
  name: Cube Dev Embed Tenants API
  phrasing_intents:
  - id: get_api_v1_embed_tenants_embedtenantname_id
    intent: List groups in an embed tenant
    question: Which groups belong to an embed tenant?
  - id: delete_api_v1_embed_tenants_embedtenantname_id_id
    intent: Delete a group from an embed tenant
    question: How do I delete a group from an embed tenant?
  phrasing_ops: 2
  slug: cube-dev-embed-tenants-api
artifact_total: 32
common:
- group: operate
  href: https://artifacts.apis.io/cube-dev/rate-limits/cube-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cube-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cube-dev/plans/cube-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cube-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cube-dev/rules/cube-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/cube-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/cube-dev/json-ld/cube-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cube-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/cube-dev/vocabulary/cube-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cube-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cube-dev/data-model/cube-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cube-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/cube-dev/cli/cube-dev-cli.yml
  title: ''
  type: CLI
  url: cli/cube-dev-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cube.dev/security
- group: design
  href: https://artifacts.apis.io/cube-dev/conformance/cube-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cube-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cube-dev/llms/cube-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cube-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/cube-dev/a2a/cube-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cube-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cube-dev/mcp/cube-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cube-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/cube-dev/hosts/cube-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cube-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/cube-dev/vendors/cube-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cube-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cube.dev/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://cube.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cube.dev/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://cube.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://cube.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://cube.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cube.dev/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cube.dev/docs/getting-started/connect-your-data
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cube.dev/
- group: auth
  href: https://artifacts.apis.io/cube-dev/security/cube-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cube-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cube-dev/security/cube-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cube-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cube-dev/security/cube-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cube-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cube.dev/
- group: commercial
  href: https://artifacts.apis.io/cube-dev/terms/cube-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cube-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cube-dev/privacy/cube-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cube-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cube-dev/compliance/cube-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cube-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/cube-dev/eligibility/cube-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cube-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cube-dev/ai-preferences/cube-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cube-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cube-dev/data-license/cube-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cube-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cube.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cube.dev/.well-known/skills/index.json
coverage:
  checked: '2026-10-11'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.cube.dev/reference/cli
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Cube Dev provides an agentic analytics platform built on a semantic layer, delivering AI‑native business intelligence and embedded analytics. It offers a governed data model for both human users and AI agents, enabling natural‑language queries, workbooks, dashboards, and API access for developers to embed analytics into their applications.
finops:
- has_sources: true
  method: derived
  name: Cube Dev Finops
  primary_unit: subscription
  service_category: ''
  slug: cube-dev-finops
  template: false
image: https://static.cube.dev/website-v2/og/og-cube-default.png
json_schemas:
- name: GetApiV1DeploymentsDeploymentidIdResponse
  property_count: 4
  slug: cube-dev-get-api-v1-deployments-deploymentid-id-response
- name: GetApiV1EmbedTenantsEmbedtenantnameIdResponse
  property_count: 1
  slug: cube-dev-get-api-v1-embed-tenants-embedtenantname-id-response
- name: GetDashboardPublicidCommentsMentionableUsersResponse
  property_count: 2
  slug: cube-dev-get-dashboard-publicid-comments-mentionable-users-response
- name: GetDashboardPublicidCommentsResponse
  property_count: 2
  slug: cube-dev-get-dashboard-publicid-comments-response
- name: PatchDashboardPublicidCommentsCommentidResponse
  property_count: 8
  slug: cube-dev-patch-dashboard-publicid-comments-commentid-response
- name: PostApiV1DeploymentsDeploymentidDashboardExportsRequest
  property_count: 2
  slug: cube-dev-post-api-v1-deployments-deploymentid-dashboard-exports-request
- name: PostApiV1DeploymentsDeploymentidEnvironmentsEnvironmentidTok
  property_count: 2
  slug: cube-dev-post-api-v1-deployments-deploymentid-environments-environmentid-tok
- name: PostApiV1DeploymentsDeploymentidEnvironmentsEnvironmentidTok2
  property_count: 1
  slug: cube-dev-post-api-v1-deployments-deploymentid-environments-environmentid-tok2
- name: PostApiV1EmbedGenerateSessionRequest
  property_count: 4
  slug: cube-dev-post-api-v1-embed-generate-session-request
- name: PostCubejsApiV1CubesqlRequest
  property_count: 1
  slug: cube-dev-post-cubejs-api-v1-cubesql-request
- name: PostDashboardPublicidCommentsCommentidResolveResponse
  property_count: 4
  slug: cube-dev-post-dashboard-publicid-comments-commentid-resolve-response
- name: PostDashboardPublicidCommentsResponse
  property_count: 8
  slug: cube-dev-post-dashboard-publicid-comments-response
- name: PutBuildApiV1DeploymentsDeploymentidBranchesStagingEnvironme
  property_count: 2
  slug: cube-dev-put-build-api-v1-deployments-deploymentid-branches-staging-environme
- name: PutBuildApiV1DeploymentsDeploymentidBranchesStagingEnvironme2
  property_count: 1
  slug: cube-dev-put-build-api-v1-deployments-deploymentid-branches-staging-environme2
jsonld:
- class_count: 18
  name: Cube Dev Context
  property_count: 32
  slug: cube-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cube.dev.
  name: Cube Dev MCP Server
  slug: cube-dev-mcp-yml
modified: '2026-10-11'
name: Cube Dev
nav: Providers
network: true
overview: 'Cube Dev is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Audit Logs API, Build API, Cube Dev API, and 6 more. Tagged areas include Company, Analytics, Artificial Intelligence, Business Intelligence, and Platform.


  The Cube Dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cube Dev''s developer surface includes CLI, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 28 more developer resources.'
plans:
- name: Cube Dev Plans Pricing
  plan_count: 3
  slug: cube-dev-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Cube Dev Rate Limits
  slug: cube-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Cube Dev API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: cube-dev-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.89
  coverage:
    artifact_dirs: 34
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 45.8
    discoverability: 80.0
    operational_transparency: 42.9
  previous_composite: 51.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cube-dev/cube-dev-2026-11-03T125732.png
security:
- kind: domain-security
  name: Cube Dev Domain Security
  slug: cube-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cube Dev Vulnerability Disclosure
  slug: cube-dev-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cube Dev Trust Center
  slug: cube-dev-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: cube-dev
tags:
- Company
- Analytics
- Artificial Intelligence
- Business Intelligence
- Platform
website: https://cube.dev/
---
