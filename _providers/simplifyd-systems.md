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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: derived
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
    pagination_ratio: na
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
  score: 50.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.cloud.simplifyd.com
  baseurl_source: declared
  description: Reads the screen of a Simplifyd Cloud desktop virtual machine and drives it, with screenshot, display, click, drag, mouse-move, type, key, scroll, wait, exec and bash calls under the machine service p
  name: Simplifyd Cloud Computer Control API
  slug: ai-api
- baseURL: https://api.cloud.simplifyd.com
  baseurl_source: declared
  description: The Simplifyd Cloud HTTP API manages workspaces, projects, environments, services, deployments, domains, DNS, HTTP gateways, project and workspace tokens, templates, virtual machines, videos and the w
  name: Simplifyd Cloud HTTP API
  slug: api-api
- baseURL: https://api.cloud.simplifyd.com
  baseurl_source: declared
  description: Publishes, promotes, rolls back and deletes static site releases on Simplifyd Cloud and updates the performance settings of S3-compatible buckets, as documented in the static sites and buckets guides.
  name: Simplifyd Cloud Static Sites and Buckets API
  slug: ui-api
- description: A hosted remote Model Context Protocol server that lets AI agents such as Claude, ChatGPT, Codex, Cursor and GitHub Copilot work with Simplifyd Cloud workspaces, services, deployments, domains and DNS
  name: Simplifyd Cloud MCP Server
  slug: simplifyd-cloud-mcp
artifact_total: 44
asyncapis:
- description: ''
  name: Simplifyd Systems Webhooks
  slug: simplifyd-systems-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/simplifyd-systems/rate-limits/simplifyd-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplifyd-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplifyd-systems/plans/simplifyd-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplifyd-systems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/rules/simplifyd-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/simplifyd-systems-rules.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/json-ld/simplifyd-systems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplifyd-systems-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/vocabulary/simplifyd-systems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplifyd-systems-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/simplifyd-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/asyncapi/simplifyd-systems-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simplifyd-systems-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/data-model/simplifyd-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplifyd-systems-data-model.yml
- group: build
  href: https://artifacts.apis.io/simplifyd-systems/cli/simplifyd-systems-cli.yml
  title: ''
  type: CLI
  url: cli/simplifyd-systems-cli.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/conventions/simplifyd-systems-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/simplifyd-systems-conventions.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/conventions/simplifyd-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplifyd-systems-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simplifyd-systems/authentication/simplifyd-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplifyd-systems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplifyd-systems/scopes/simplifyd-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simplifyd-systems-scopes.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/lifecycle/simplifyd-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplifyd-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/errors/simplifyd-systems-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplifyd-systems-error-codes.yml
- group: design
  href: https://artifacts.apis.io/simplifyd-systems/conformance/simplifyd-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplifyd-systems-conformance.yml
- group: build
  href: https://artifacts.apis.io/simplifyd-systems/mcp/simplifyd-systems-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/simplifyd-systems-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simplifyd-systems/mcp/simplifyd-systems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplifyd-systems-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simplifyd-systems/well-known/simplifyd-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplifyd-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplifyd-systems/hosts/simplifyd-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplifyd-systems-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplifyd-systems/integrations/simplifyd-systems-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simplifyd-systems-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/simplifyd-systems/packages/simplifyd-systems-packages.yml
  title: ''
  type: SDKs
  url: packages/simplifyd-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/simplifyd-systems/packages/simplifyd-systems-packages.yml
  title: ''
  type: Packages
  url: packages/simplifyd-systems-packages.yml
- group: auth
  href: https://artifacts.apis.io/simplifyd-systems/security/simplifyd-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplifyd-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplifyd.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.simplifyd.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.simplifyd.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.cloud.simplifyd.com
- group: company
  title: ''
  type: Blog
  url: https://blog.simplifyd.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplifyd-systems
- group: commercial
  title: ''
  type: Pricing
  url: https://simplifyd.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://simplifyd.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplifyd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplifyd.com/privacy
- group: build
  title: ''
  type: SDK
  url: https://github.com/simplifyd-systems/cloud-go-sdk
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/simplifyd-systems/cloud-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://simplifyd.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://simplifyd.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://simplifyd.com/privacy
created: '2026-12-23'
description: Simplifyd Systems Inc. builds Simplifyd Cloud, a cloud platform hosted in the ng-west-1 region in Nigeria for running containers, managed Kubernetes, Linux virtual machines, static sites, managed Postgres, MySQL, Redis and Kafka, S3-compatible buckets, video hosting, HTTP and VPN gateways, plus Zerodata, which lets a developer pay one data fee so their app users on supported mobile networks (MTN, Airtel, Glo and T2 in Nigeria; Safaricom in Kenya) access it without spending their own data. The platform is driven from a web console, the edge CLI, a versioned HTTP API, a Go SDK, a Terraform provider, an open-source MCP server and published Agent Skills. Backed by Y Combinator.
image: https://simplifyd.com/assets/og.png
json_schemas:
- name: GetSiteReleasesResponse
  property_count: 1
  slug: simplifyd-systems-get-site-releases-response
- name: GetV1AuthScopeResponse
  property_count: 1
  slug: simplifyd-systems-get-v1-auth-scope-response
- name: GetV1WorkspacesWorkspaceBalanceResponse
  property_count: 5
  slug: simplifyd-systems-get-v1-workspaces-workspace-balance-response
- name: GetV1WorkspacesWorkspaceDnsNetworksResponse
  property_count: 5
  slug: simplifyd-systems-get-v1-workspaces-workspace-dns-networks-response
- name: PostBashResponse
  property_count: 4
  slug: simplifyd-systems-post-bash-response
- name: PostClickRequest
  property_count: 4
  slug: simplifyd-systems-post-click-request
- name: PostDragRequest
  property_count: 4
  slug: simplifyd-systems-post-drag-request
- name: PostExecResponse
  property_count: 4
  slug: simplifyd-systems-post-exec-response
- name: PostScrollRequest
  property_count: 4
  slug: simplifyd-systems-post-scroll-request
- name: PostSiteReleasesArchiveRequest
  property_count: 8
  slug: simplifyd-systems-post-site-releases-archive-request
- name: PostSiteReleasesArchiveResponse
  property_count: 1
  slug: simplifyd-systems-post-site-releases-archive-response
- name: PostSiteReleasesReleasePromoteResponse
  property_count: 1
  slug: simplifyd-systems-post-site-releases-release-promote-response
- name: PostSiteReleasesRequest
  property_count: 8
  slug: simplifyd-systems-post-site-releases-request
- name: PostV1AuthAccountsLoginMfaRequest
  property_count: 2
  slug: simplifyd-systems-post-v1-auth-accounts-login-mfa-request
- name: PostV1AuthAccountsLoginResponse
  property_count: 2
  slug: simplifyd-systems-post-v1-auth-accounts-login-response
- name: PostV1WorkspacesWorkspaceProjectsProjectEnvsEnvSvcsServiceDe2
  property_count: 4
  slug: simplifyd-systems-post-v1-workspaces-workspace-projects-project-envs-env-svcs-service-de2
- name: PostWorkspacesWorkspaceTemplatesRequest
  property_count: 3
  slug: simplifyd-systems-post-workspaces-workspace-templates-request
- name: PutV1WorkspacesWorkspaceProjectsProjectEnvsEnvSvcsSlugS3Perf
  property_count: 2
  slug: simplifyd-systems-put-v1-workspaces-workspace-projects-project-envs-env-svcs-slug-s3-perf
jsonld:
- class_count: 66
  name: Simplifyd Systems Context
  property_count: 103
  slug: simplifyd-systems-context
layout: provider
mcp_servers:
- description: Simplifyd runs a hosted remote MCP server at https://mcp.simplifyd.com/mcp (OAuth sign-in, the user chooses which workspaces to share) and also ships the open-source cloud-mcp binary, a local stdio se
  name: Simplifyd Cloud MCP Server
  slug: simplifyd-cloud-mcp-server
modified: '2026-12-23'
name: Simplifyd Systems
nav: Providers
network: true
overview: 'Simplifyd Systems is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Simplifyd Cloud Computer Control API, Simplifyd Cloud HTTP API, Simplifyd Cloud Static Sites and Buckets API, and 1 more. Tagged areas include Company, Cloud Hosting, Containers, Database, and Object Storage.


  The Simplifyd Systems catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Simplifyd Systems'' developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 32 more developer resources.'
plans:
- name: Simplifyd Systems Plans Pricing
  plan_count: 1
  slug: simplifyd-systems-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Simplifyd Systems Rate Limits
  slug: simplifyd-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Simplifyd Systems API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: simplifyd-systems-rules
scopes:
- name: Simplifyd Systems Scopes
  scope_count: 5
  slug: simplifyd-systems-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 46.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 79.1
    discoverability: 73.3
    operational_transparency: 31.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Simplifyd Systems Authentication
  slug: simplifyd-systems-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Simplifyd Systems Domain Security
  slug: simplifyd-systems-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 13
skills:
- name: simplifyd-systems-agents
  slug: simplifyd-systems-AGENTS
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-AGENTS.md
- name: auth
  slug: simplifyd-systems-auth
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-auth.md
- name: deploy
  slug: simplifyd-systems-deploy
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-deploy.md
- name: environment
  slug: simplifyd-systems-environment
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-environment.md
- name: logs
  slug: simplifyd-systems-logs
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-logs.md
- name: project
  slug: simplifyd-systems-project
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-project.md
- name: registry
  slug: simplifyd-systems-registry
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-registry.md
- name: service
  slug: simplifyd-systems-service
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-service.md
- name: simplifyd-docs
  slug: simplifyd-systems-simplifyd-docs
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-simplifyd-docs.md
- name: status
  slug: simplifyd-systems-status
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-status.md
- name: token
  slug: simplifyd-systems-token
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-token.md
- name: variables
  slug: simplifyd-systems-variables
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-variables.md
- name: workspace
  slug: simplifyd-systems-workspace
  url: https://artifacts.apis.io/simplifyd-systems/skills/simplifyd-systems-workspace.md
slug: simplifyd-systems
tags:
- Company
- Cloud Hosting
- Containers
- Database
- Object Storage
- Zero Rating
- Nigeria
- Africa
- Developer Platform
- MCP
website: https://simplifyd.com
---
