---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 4
  name: Timescale Agentic Access
  operation_count: 83
  slug: timescale-agentic-access
  summary_line: 83 operations · 53 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: A publicly reachable, anonymous Model Context Protocol server (server name pg-aiguide) serving hybrid semantic + BM25 search over Tiger Cloud, TimescaleDB, PostgreSQL and PostGIS documentation, plus a
  name: Tiger Docs MCP Server
  slug: tiger-docs-mcp-server
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Analytics API from Timescale — 2 operation(s) for analytics.
  name: Timescale Analytics API
  phrasing_intents:
  - id: analyticsIdentify
    intent: Identify a user for analytics
    question: How do I identify a user so analytics can track them?
  - id: analyticsTrack
    intent: Track an analytics event
    question: How do I record an event for analytics?
  phrasing_ops: 2
  slug: timescale-analytics-api
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Auth API from Timescale — 2 operation(s) for auth.
  name: Timescale Auth API
  phrasing_intents:
  - id: authInfo
    intent: Get info about my API key
    question: What permissions does my current API key have?
  - id: logout
    intent: Revoke a refresh token
    question: How do I log out a user by revoking their refresh token?
  phrasing_ops: 2
  slug: timescale-auth-api
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Feedback API from Timescale — 1 operation(s) for feedback.
  name: Timescale Feedback API
  phrasing_intents:
  - id: submitFeedback
    intent: Submit feedback or a bug report
    question: How do I report a bug from the command-line client?
  phrasing_ops: 1
  slug: timescale-feedback-api
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Health API from Timescale — 1 operation(s) for health.
  name: Timescale Health API
  phrasing_intents:
  - id: health
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: timescale-health-api
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Invites API from Timescale — 3 operation(s) for invites.
  name: Timescale Invites API
  phrasing_intents:
  - id: listReceivedInvites
    intent: List pending invites I've received
    question: Which spaces have invited me to join?
  - id: acceptInvite
    intent: Join a space by accepting an invite
    question: How do I accept an invite to join a space?
  - id: declineInvite
    intent: Decline an invite to a space
    question: Can I turn down an invitation to a space?
  phrasing_ops: 3
  slug: timescale-invites-api
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Pricing API from Timescale — 1 operation(s) for pricing.
  name: Timescale Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Get current pricing
    question: What does the current pricing for Ghost database services cost?
  phrasing_ops: 1
  slug: timescale-pricing-api
- baseURL: https://console.cloud.tigerdata.com/public/api/v1
  baseurl_source: declared
  description: The Projects API from Timescale — 1 operation(s) for projects.
  name: Timescale Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects I can access
    question: Which projects can I see?
  phrasing_ops: 1
  slug: timescale-projects-api
- baseURL: https://console.cloud.tigerdata.com/public/api/v1
  baseurl_source: declared
  description: The Read Replica Sets API from Timescale — 6 operation(s) for read replica sets.
  name: Timescale Read Replica Sets API
  phrasing_intents:
  - id: getReplicaSets
    intent: List read replica sets for a service
    question: Which read replica sets exist for my primary service?
  - id: createReplicaSet
    intent: Create a read replica set
    question: How do I add a read replica set to a service?
  - id: deleteReplicaSet
    intent: Delete a read replica set
    question: How do I remove a read replica set I no longer need?
  - id: resizeReplicaSet
    intent: Resize a read replica set
    question: Can I scale up the CPU and memory of an existing read replica set?
  - id: enableReplicaPooler
    intent: Enable the connection pooler on a read replica set
    question: How do I turn on connection pooling for a read replica set?
  - id: disableReplicaPooler
    intent: Disable the connection pooler on a replica set
    question: How do I turn off the connection pooler for a read replica set?
  - id: setReplicaEnvironment
    intent: Set the environment of a read replica set
    question: How do I mark a read replica set as production or staging?
  phrasing_ops: 7
  slug: timescale-read-replica-sets-api
- baseURL: https://console.cloud.tigerdata.com/public/api/v1
  baseurl_source: declared
  description: Manage services, read replicas, and their associated actions.
  name: Timescale Services API
  phrasing_intents:
  - id: getServices
    intent: List services in a project
    question: Which database services exist in my project?
  - id: createService
    intent: Create a database service in a project
    question: How do I spin up a new TimescaleDB service in a project?
  - id: getService
    intent: Get a service's details
    question: What are the current settings of one service in my project?
  - id: deleteService
    intent: Delete a service
    question: How do I delete a service I no longer need?
  - id: startService
    intent: Start a stopped service
    question: How do I start a service that is currently stopped?
  - id: stopService
    intent: Stop a running service
    question: How do I stop a service that is still running?
  - id: attachServiceToVPC
    intent: Attach a service to a VPC
    question: How do I put a service into a private VPC?
  - id: detachServiceFromVPC
    intent: Detach a service from its VPC
    question: How do I remove a service from its VPC?
  phrasing_ops: 18
  slug: timescale-services-api
- baseURL: https://api.ghost.build/v0
  baseurl_source: contract
  description: The Spaces API from Timescale — 31 operation(s) for spaces.
  name: Timescale Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List Ghost spaces
    question: Which Ghost spaces can I access?
  - id: createSpace
    intent: Create a Ghost space
    question: How do I create a new Ghost space?
  - id: getSpace
    intent: Get a Ghost space
    question: Who owns a given Ghost space and what role do I have?
  - id: renameSpace
    intent: Rename a Ghost space
    question: Can I rename an existing Ghost space?
  - id: spaceUsage
    intent: Get a space's usage and cost
    question: How much compute and storage is my space using?
  - id: spaceStatus
    intent: Get a space's usage (deprecated)
    question: Is the old space status endpoint still available?
  - id: listMembers
    intent: List members of a space
    question: Who are the members of a Ghost space?
  - id: removeMember
    intent: Remove a member from a space
    question: Can I kick someone out of a Ghost space?
  phrasing_ops: 38
  slug: timescale-spaces-api
- baseURL: https://mcp.tigerdata.com/docs
  baseurl_source: declared
  description: Manage VPCs and their peering connections.
  name: Timescale VP Cs API
  phrasing_intents:
  - id: getVPCs
    intent: List VPCs in a project
    question: Which Virtual Private Clouds exist in my project?
  - id: createVPC
    intent: Create a VPC
    question: How do I create a new VPC in a project?
  - id: getVPC
    intent: Get a VPC's details
    question: What are the details of one VPC in my project?
  - id: deleteVPC
    intent: Delete a VPC
    question: How do I delete a VPC I no longer need?
  - id: renameVPC
    intent: Rename a VPC
    question: How do I rename an existing VPC?
  - id: getVPCPeerings
    intent: List VPC peering connections
    question: Which VPC peering connections exist for a VPC?
  - id: createVPCPeering
    intent: Create a VPC peering connection
    question: How do I peer my VPC with another account's VPC?
  - id: getVPCPeering
    intent: Get a VPC peering connection
    question: What are the details of one VPC peering?
  phrasing_ops: 9
  slug: timescale-vpcs-api
- description: The database itself is accessed via the PostgreSQL wire protocol (port 5432), with TimescaleDB SQL functions for hypertable management, compression, continuous aggregates and hyperfunctions. Not a RES
  name: Timescale PostgreSQL Wire Interface
  slug: timescale-postgres-wire
artifact_total: 71
collections:
- collection_type: open
  name: Timescale Analytics API
  slug: open-timescale-analytics-api
- collection_type: open
  name: Timescale Auth API
  slug: open-timescale-auth-api
- collection_type: open
  name: Ghost Feedback API
  slug: open-timescale-feedback-api
- collection_type: open
  name: Ghost Health API
  slug: open-timescale-health-api
- collection_type: open
  name: Ghost Invites API
  slug: open-timescale-invites-api
- collection_type: open
  name: Ghost Pricing API
  slug: open-timescale-pricing-api
- collection_type: open
  name: Tiger Cloud Projects API
  slug: open-timescale-projects-api
- collection_type: open
  name: Tiger Cloud Read Replica Sets API
  slug: open-timescale-read-replica-sets-api
- collection_type: open
  name: Tiger Cloud Services API
  slug: open-timescale-services-api
- collection_type: open
  name: Ghost Spaces API
  slug: open-timescale-spaces-api
- collection_type: open
  name: Tiger Cloud VP Cs API
  slug: open-timescale-vpcs-api
common:
- group: design
  href: https://artifacts.apis.io/timescale/rules/timescale-rules.yml
  title: ''
  type: Spectral
  url: rules/timescale-rules.yml
- group: design
  href: https://artifacts.apis.io/timescale/json-ld/timescale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timescale-context.jsonld
- group: design
  href: https://artifacts.apis.io/timescale/vocabulary/timescale-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timescale-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/timescale/lifecycle/timescale-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/timescale-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/timescale/llms/timescale-ghost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timescale-ghost-llms.txt
- group: build
  href: https://artifacts.apis.io/timescale/integrations/timescale-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/timescale-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tigerdata.com/blog/rss
- group: other
  href: https://artifacts.apis.io/timescale/capabilities/timescale-capability-edges.yml
  title: Timescale Business Capability Map
  type: CapabilityMap
  url: capabilities/timescale-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/timescale/agentic-access/timescale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timescale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/timescale/security/timescale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/timescale-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/timescale/security/timescale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/timescale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/timescale/security/timescale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timescale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/timescale/authentication/timescale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timescale-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tigerdata.com/security/vulnerability-disclosure
- group: auth
  title: ''
  type: Compliance
  url: https://www.tigerdata.com/security
- group: design
  href: https://artifacts.apis.io/timescale/conformance/timescale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timescale-conformance.yml
- group: build
  href: https://artifacts.apis.io/timescale/packages/timescale-packages.yml
  title: ''
  type: Packages
  url: packages/timescale-packages.yml
- group: build
  href: https://artifacts.apis.io/timescale/packages/timescale-packages.yml
  title: ''
  type: SDKs
  url: packages/timescale-packages.yml
- group: build
  title: ''
  type: Python SDK
  url: https://pypi.org/project/timescale-vector/
- group: build
  title: ''
  type: JavaScript SDK
  url: https://www.npmjs.com/package/@timescaledb/typeorm
- group: build
  title: ''
  type: Ruby SDK
  url: https://rubygems.org/gems/timescaledb
- group: build
  href: https://artifacts.apis.io/timescale/cli/timescale-cli.yml
  title: ''
  type: CLI
  url: cli/timescale-cli.yml
- group: agent
  href: https://artifacts.apis.io/timescale/mcp/timescale-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/timescale-mcp.yml
- group: build
  href: https://artifacts.apis.io/timescale/mcp/timescale-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/timescale-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/timescale/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/timescale/well-known/timescale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timescale-well-known.yml
- group: auth
  href: https://artifacts.apis.io/timescale/well-known/timescale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/timescale-security.txt
- group: agent
  href: https://artifacts.apis.io/timescale/llms/timescale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timescale-llms.txt
- group: design
  href: https://artifacts.apis.io/timescale/conventions/timescale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/timescale-conventions.yml
- group: design
  href: https://artifacts.apis.io/timescale/errors/timescale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/timescale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/timescale/data-model/timescale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timescale-data-model.yml
- group: design
  href: https://artifacts.apis.io/timescale/lifecycle/timescale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/timescale-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tigerdata.com/
- group: operate
  href: https://artifacts.apis.io/timescale/changelog/timescale-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/timescale-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.tigerdata.com/docs/get-started/news/new
- group: start
  href: https://artifacts.apis.io/timescale/sandbox/timescale-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/timescale-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://console.cloud.tigerdata.com/
- group: other
  href: https://artifacts.apis.io/timescale/overlays/timescale-tiger-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/timescale-tiger-cloud-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.tigerdata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tigerdata.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.tigerdata.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tigerdata.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tigerdata.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.tigerdata.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.tigerdata.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/timescale
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tigerdata.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.cloud.timescale.com/signup
- group: start
  title: ''
  type: Login
  url: https://console.cloud.timescale.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tigerdata.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tigerdata.com/legal/privacy
- group: operate
  title: ''
  type: SLA
  url: https://www.tigerdata.com/legal/service-level-agreement
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/timescale_stock/
- group: commercial
  href: https://artifacts.apis.io/timescale/plans/timescale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timescale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/timescale/rate-limits/timescale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/timescale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/timescale/finops/timescale-finops.yml
  title: ''
  type: FinOps
  url: finops/timescale-finops.yml
- group: commercial
  href: https://artifacts.apis.io/timescale/terms/timescale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/timescale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/timescale/privacy/timescale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/timescale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/timescale/compliance/timescale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/timescale-compliance.yml
- group: other
  href: https://artifacts.apis.io/timescale/eligibility/timescale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/timescale-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/timescale/ai-preferences/timescale-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/timescale-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/timescale/data-license/timescale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/timescale-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/pg-aiguide
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/sigma-rules
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/searchgres-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/uns_adapters_claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/rsigma
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/mcp-boilerplate-node
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/timescale/timecalc-mcp
created: '2026-08-05'
description: Timescale — rebranded as Tiger Data in 2025 — is the PostgreSQL data platform company behind TimescaleDB, the open-source PostgreSQL extension for time-series and real-time analytics, and Tiger Cloud, a fully managed PostgreSQL cloud service on AWS and Azure. The platform adds hypertables (automatic time-based partitioning), Hypercore hybrid row-columnar storage, native columnar compression, continuous aggregates, tiered storage to S3, database forks, read replica sets and connection pooling on top of standard PostgreSQL. The company also ships pg_textsearch (BM25 full-text search in Postgres), pgvectorscale and pgai for vector and AI workloads, the Tiger Cloud REST API for programmatic service management, the Tiger CLI with a built-in MCP server, and Ghost, an agent-oriented Postgres provisioning service at ghost.build.
finops:
- has_sources: true
  method: derived
  name: Timescale Finops
  primary_unit: compute
  service_category: ''
  slug: timescale-finops
  template: false
image: https://www.tigerdata.com/favicon.ico
json_schemas:
- name: AuthInfo
  property_count: 3
  slug: timescale-auth-info
- name: Database
  property_count: 9
  slug: timescale-database
- name: DatabaseShare
  property_count: 6
  slug: timescale-database-share
- name: FeedbackRequest
  property_count: 4
  slug: timescale-feedback-request
- name: ForkServiceCreate
  property_count: 6
  slug: timescale-fork-service-create
- name: IdentifyRequest
  property_count: 1
  slug: timescale-identify-request
- name: InviteActionResult
  property_count: 2
  slug: timescale-invite-action-result
- name: LogoutRequest
  property_count: 1
  slug: timescale-logout-request
- name: MetricSeries
  property_count: 2
  slug: timescale-metric-series
- name: MetricsSeriesRequest
  property_count: 6
  slug: timescale-metrics-series-request
- name: PaymentMethod
  property_count: 7
  slug: timescale-payment-method
- name: PeeringCreate
  property_count: 3
  slug: timescale-peering-create
- name: Peering
  property_count: 7
  slug: timescale-peering
- name: Pricing
  property_count: 2
  slug: timescale-pricing
- name: Project
  property_count: 2
  slug: timescale-project
- name: ReadReplicaSetCreate
  property_count: 4
  slug: timescale-read-replica-set-create
- name: ReadReplicaSet
  property_count: 9
  slug: timescale-read-replica-set
- name: ReceivedInvite
  property_count: 6
  slug: timescale-received-invite
- name: ResizeInput
  property_count: 2
  slug: timescale-resize-input
- name: ServiceCreate
  property_count: 7
  slug: timescale-service-create
- name: ServiceLogs
  property_count: 3
  slug: timescale-service-logs
- name: Service
  property_count: 16
  slug: timescale-service
- name: SetEnvironmentInput
  property_count: 1
  slug: timescale-set-environment-input
- name: SpaceDetail
  property_count: 4
  slug: timescale-space-detail
- name: SpaceUsage
  property_count: 10
  slug: timescale-space-usage
- name: StatusResponse
  property_count: 1
  slug: timescale-status-response
- name: TrackRequest
  property_count: 2
  slug: timescale-track-request
- name: UpdateOverageSettingsRequest
  property_count: 2
  slug: timescale-update-overage-settings-request
- name: VPC
  property_count: 4
  slug: timescale-vpc
- name: VPCCreate
  property_count: 3
  slug: timescale-vpccreate
- name: VPCRename
  property_count: 1
  slug: timescale-vpcrename
jsonld:
- class_count: 87
  name: Timescale Context
  property_count: 132
  slug: timescale-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tigerdata.com.
  name: Timescale MCP Server
  slug: timescale-mcp-yml
modified: '2026-10-06'
name: Timescale
nav: Providers
network: true
overview: 'Timescale publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Analytics API, Auth API, Feedback API, and 10 more. Tagged areas include Company, Database, PostgreSQL, Time Series, and Analytics.


  The Timescale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Timescale''s developer surface includes authentication, CLI, changelog, release notes, sandbox, developer console, documentation, and 62 more developer resources.'
plans:
- name: Timescale Plans Pricing
  plan_count: 3
  slug: timescale-plans-pricing
- name: Timescale Price Estimates
  plan_count: 0
  slug: timescale-price-estimates
random_paper: 31
rate_limits:
- limit_count: 4
  name: Timescale Rate Limits
  slug: timescale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Timescale API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: timescale-rules
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.56
  coverage:
    artifact_dirs: 46
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 19.7
    contract_quality: 65.8
    developer_ergonomics: 83.1
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/timescale/timescale-2026-08-17T082356.png
security:
- kind: authentication
  name: Timescale Authentication
  slug: timescale-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Timescale Domain Security
  slug: timescale-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Timescale Vulnerability Disclosure
  slug: timescale-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Timescale Trust Center
  slug: timescale-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: Fork a Tiger Cloud service to get a disposable copy of production data
  slug: timescale-fork-a-service-for-testing
  url: https://artifacts.apis.io/timescale/skills/timescale-fork-a-service-for-testing.md
- name: Give an agent its own Ghost Postgres database
  slug: timescale-ghost-database-for-an-agent
  url: https://artifacts.apis.io/timescale/skills/timescale-ghost-database-for-an-agent.md
- name: Read Tiger Cloud service logs and metrics
  slug: timescale-observe-a-service
  url: https://artifacts.apis.io/timescale/skills/timescale-observe-a-service.md
- name: Provision a Tiger Cloud PostgreSQL service
  slug: timescale-provision-tiger-cloud-service
  url: https://artifacts.apis.io/timescale/skills/timescale-provision-tiger-cloud-service.md
slug: timescale
tags:
- Company
- Database
- PostgreSQL
- Time Series
- Analytics
- Cloud Infrastructure
- Data Platform
- Vector Search
- Developer Tools
- Open Source
website: https://www.tigerdata.com/
---
