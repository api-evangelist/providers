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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Railway Agentic Access
  operation_count: 1
  slug: railway-app-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: GraphQL operations for managing services and their per-environment service instances. Queries include service and serviceInstance; mutations include serviceCreate, serviceUpdate, serviceInstanceUpdate
  name: Railway Services API
  slug: railway-app-services-api
- description: GraphQL operations for triggering and managing deployments. Queries include deployment and deployments; mutations include serviceInstanceDeployV2, serviceInstanceRedeploy, deploymentRedeploy, deployme
  name: Railway Deployments API
  slug: railway-app-deployments-api
- description: GraphQL operations for isolated project environments (for example production and staging). Queries include environment and environments; mutations include environmentCreate, environmentDelete, and env
  name: Railway Environments API
  slug: railway-app-environments-api
- description: GraphQL operations for service and environment configuration variables. Queries include variables; mutations include variableUpsert, variableDelete, and variableCollectionUpsert for bulk updates.
  name: Railway Variables API
  slug: railway-app-variables-api
- description: GraphQL operations for persistent volumes attached to services. Queries include volume; mutations include volumeCreate, volumeUpdate, volumeDelete, and volumeInstanceUpdate for per-environment mounts.
  name: Railway Volumes API
  slug: railway-app-volumes-api
- description: GraphQL operations for legacy plugins (managed database add-ons such as Postgres, MySQL, Redis, and MongoDB). Queries include plugin; mutations include pluginCreate, pluginUpdate, pluginRestart, and p
  name: Railway Plugins API
  slug: railway-app-plugins-api
- description: GraphQL operations for attaching custom and Railway-provided domains to a service. Queries include customDomain and domains; mutations include customDomainCreate, customDomainDelete, and serviceDomain
  name: Railway Custom Domains API
  slug: railway-app-custom-domains-api
- description: GraphQL operations for exposing a service over raw TCP. Queries include tcpProxies; mutations include tcpProxyCreate and tcpProxyDelete.
  name: Railway TCP Proxies API
  slug: railway-app-tcp-proxies-api
- description: GraphQL operations for reading resource consumption and cost. Queries include usage, estimatedUsage, and metrics for per-service vCPU, memory, network egress, and disk utilization.
  name: Railway Usage and Metrics API
  slug: railway-app-usage-metrics-api
- description: GraphQL operations for the authenticated account, its workspaces, teams, and members. Queries include me, workspace, and workspaces; mutations include workspaceUpdate and teamMemberInvite.
  name: Railway Teams and Workspaces API
  slug: railway-app-teams-api
- description: GraphQL operations for project webhooks that notify external URLs of deployment status changes. Queries include projectWebhooks; mutations include webhookCreate, webhookUpdate, and webhookDelete.
  name: Railway Webhooks API
  slug: railway-app-webhooks-api
- baseURL: https://backboard.railway.com/graphql/v2
  baseurl_source: declared
  description: GraphQL log surface for builds, deployments, environments, and HTTP traffic. Available both as point-in-time queries (buildLogs, deploymentLogs, environmentLogs, httpLogs) and as real-time GraphQL sub
  name: Railway Logs API
  slug: railway-app-logs-api
- baseURL: https://backboard.railway.com
  baseurl_source: declared
  description: The Oauth API from Railway, for oauth.
  name: Railway OAuth API
  slug: railway-app-oauth-api
- baseURL: https://backboard.railway.com
  baseurl_source: declared
  description: The Graph QL API from Railway, for graph ql.
  name: Railway Graph QL API
  slug: railway-app-graph-ql-api
artifact_total: 36
asyncapis:
- description: AsyncAPI 2.6 description of Railway's **real-time log streaming** surface. Unlike many providers in this catalog, Railway **does** publish a documented public WebSocket transport. Railway's GraphQL Pu
  name: Railway GraphQL Subscriptions (WebSocket)
  slug: railway-app-asyncapi
- description: ''
  name: Railway App Webhooks
  slug: railway-app-webhooks
collections:
- collection_type: open
  name: Railway GraphQL Public API
  slug: open-railway-app
common:
- group: design
  href: https://artifacts.apis.io/railway-app/json-ld/railway-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/railway-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/railway-app/vocabulary/railway-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/railway-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/railway-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/railway-app/data-model/railway-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/railway-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/railway-app/scopes/railway-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/railway-app-scopes.yml
- group: agent
  href: https://artifacts.apis.io/railway-app/agentic-access/railway-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/railway-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/railway-app/rules/railway-app-rules.yml
  title: ''
  type: Spectral
  url: rules/railway-app-rules.yml
- group: design
  href: https://artifacts.apis.io/railway-app/rules/railway-app-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/railway-app-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/railway-app/asyncapi/railway-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/railway-app-webhooks.yml
- group: build
  href: https://artifacts.apis.io/railway-app/cli/railway-app-cli.yml
  title: ''
  type: CLI
  url: cli/railway-app-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.railway.com/
- group: auth
  href: https://artifacts.apis.io/railway-app/authentication/railway-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/railway-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/railway-app/errors/railway-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/railway-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/railway-app/conformance/railway-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/railway-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/railway-app/llms/railway-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/railway-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/railway-app/well-known/railway-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/railway-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/railway-app/hosts/railway-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/railway-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/railway-app/integrations/railway-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/railway-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/railway-app/vendors/railway-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/railway-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/railway-app/packages/railway-app-packages.yml
  title: ''
  type: SDKs
  url: packages/railway-app-packages.yml
- group: build
  href: https://artifacts.apis.io/railway-app/packages/railway-app-packages.yml
  title: ''
  type: Packages
  url: packages/railway-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://railway.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://blog.railway.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.railway.com
- group: operate
  title: ''
  type: Roadmap
  url: https://station.railway.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://railway.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://railway.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://railway.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.railway.com/reference/accounts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.railway.com/quick-start
- group: auth
  href: https://artifacts.apis.io/railway-app/security/railway-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/railway-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/railway-app/security/railway-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/railway-app-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/railwayapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/railwayapp
- group: company
  title: ''
  type: Website
  url: https://railway.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.railway.com
- group: commercial
  href: https://artifacts.apis.io/railway-app/plans/railway-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/railway-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/railway-app/rate-limits/railway-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/railway-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/railway-app/finops/railway-app-finops.yml
  title: ''
  type: FinOps
  url: finops/railway-app-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.railway.com/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/railwayapp/railway-skills
created: '2026-07-02'
description: Railway is a cloud application deployment platform (PaaS) that builds, deploys, and scales services, databases, and cron jobs from a Git repository or Docker image. Its programmatic surface is a GraphQL-first Public API served at https://backboard.railway.com/graphql/v2 - the same API that powers the Railway dashboard. There is no REST API; all queries and mutations are issued as GraphQL POST requests, and real-time build, deployment, and environment log streams are delivered as GraphQL subscriptions over a WebSocket endpoint at wss://backboard.railway.com/graphql/v2.
finops:
- has_sources: true
  method: generated
  name: Railway Finops
  primary_unit: ''
  service_category: Compute
  slug: railway-app-finops
  template: false
graphqls:
- description: Railway is a cloud application deployment platform (PaaS). Its entire programmatic surface is a **GraphQL API** - there is no REST API. The Public API is the same API that powers the Railway dashboard
  name: Railway GraphQL Public API
  slug: railway-app-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/railway-app.png
json_schemas:
- name: ClientRegistrationRequest
  property_count: 4
  slug: railway-app-client-registration-request
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: railway-app-device-authorization-response
- name: GraphQLRequest
  property_count: 3
  slug: railway-app-graph-qlrequest
- name: GraphQLResponse
  property_count: 2
  slug: railway-app-graph-qlresponse
- name: TokenRequest
  property_count: 6
  slug: railway-app-token-request
- name: TokenResponse
  property_count: 6
  slug: railway-app-token-response
jsonld:
- class_count: 9
  name: Railway App Context
  property_count: 31
  slug: railway-app-context
layout: provider
modified: '2026-07-02'
name: Railway
nav: Providers
network: true
overview: 'Railway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Logs API, OAuth API, Graph QL API, and 11 more. Tagged areas include Deployment, Platform-as-a-Service, Cloud, Infrastructure, and GraphQL.


  The Railway catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Railway''s developer surface includes CLI, authentication, support, pricing, changelog, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Railway Plans Pricing
  plan_count: 5
  slug: railway-app-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: Railway Rate Limits
  slug: railway-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Railway — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: railway-app-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Railway API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: railway-app-rules
scopes:
- name: Railway Scopes
  scope_count: 12
  slug: railway-app-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.77
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 52.4
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/railway-app/railway-app-2026-08-17T081443.png
security:
- kind: authentication
  name: Railway Authentication
  slug: railway-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Railway Domain Security
  slug: railway-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Railway Trust Center
  slug: railway-app-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: railway-app-agent
  slug: railway-app-agent
  url: https://artifacts.apis.io/railway-app/skills/railway-app-agent.md
slug: railway-app
tags:
- Deployment
- Platform-as-a-Service
- Cloud
- Infrastructure
- GraphQL
- DevOps
- Real-Time
website: https://railway.com/
---
