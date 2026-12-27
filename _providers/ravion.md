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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 223
  human_in_the_loop: 10
  name: Ravion Agentic Access
  operation_count: 508
  slug: ravion-agentic-access
  summary_line: 508 operations · 223 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server that exposes the Ravion API as tools (one ravion_<operation> tool per API operation plus helper tools) so AI agents can read projects, apply project config,
  name: Ravion MCP Server
  slug: ravion-mcp
- description: Public, read-only MCP server that lets AI tools search and read the Ravion documentation in context without an API key.
  name: Ravion Docs MCP Server
  slug: ravion-docs-mcp
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The AcmCertificates API from Ravion, for acmcertificates.
  name: Ravion Acm Certificates API
  slug: ravion-acmcertificates-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Activity API from Ravion, for activity.
  name: Ravion Activity API
  slug: ravion-activity-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Alerts API from Ravion, for alerts.
  name: Ravion Alerts API
  slug: ravion-alerts-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Apps API from Ravion, for apps.
  name: Ravion Apps API
  slug: ravion-apps-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Auth API from Ravion, for auth.
  name: Ravion Auth API
  slug: ravion-auth-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Authorization API from Ravion, for authorization.
  name: Ravion Authorization API
  slug: ravion-authorization-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The AwsAccounts API from Ravion, for awsaccounts.
  name: Ravion Aws Accounts API
  slug: ravion-awsaccounts-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The AwsAmp API from Ravion, for awsamp.
  name: Ravion Aws Amp API
  slug: ravion-awsamp-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The AwsCloudWatch API from Ravion, for awscloudwatch.
  name: Ravion Aws Cloud Watch API
  slug: ravion-awscloudwatch-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The AwsDefaultNetworks API from Ravion, for awsdefaultnetworks.
  name: Ravion Aws Default Networks API
  slug: ravion-awsdefaultnetworks-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The AwsRegionActivations API from Ravion, for awsregionactivations.
  name: Ravion Aws Region Activations API
  slug: ravion-awsregionactivations-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The BillingAccounts API from Ravion, for billingaccounts.
  name: Ravion Billing Accounts API
  slug: ravion-billingaccounts-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The BillingAddOns API from Ravion, for billingaddons.
  name: Ravion Billing Add Ons API
  slug: ravion-billingaddons-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The BillingCycles API from Ravion, for billingcycles.
  name: Ravion Billing Cycles API
  slug: ravion-billingcycles-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The BillingInvoices API from Ravion, for billinginvoices.
  name: Ravion Billing Invoices API
  slug: ravion-billinginvoices-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The BillingUsageSummaries API from Ravion, for billingusagesummaries.
  name: Ravion Billing Usage Summaries API
  slug: ravion-billingusagesummaries-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The CI Analytics API from Ravion, for ci analytics.
  name: Ravion CI Analytics API
  slug: ravion-ci-analytics-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The CodeReview API from Ravion, for codereview.
  name: Ravion Code Review API
  slug: ravion-codereview-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The CodeSources API from Ravion, for codesources.
  name: Ravion Code Sources API
  slug: ravion-codesources-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The DefaultValueDefinitions API from Ravion, for defaultvaluedefinitions.
  name: Ravion Default Value Definitions API
  slug: ravion-defaultvaluedefinitions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The DefaultValues API from Ravion, for defaultvalues.
  name: Ravion Default Values API
  slug: ravion-defaultvalues-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The DeploymentResources API from Ravion, for deploymentresources.
  name: Ravion Deployment Resources API
  slug: ravion-deploymentresources-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Deployments API from Ravion, for deployments.
  name: Ravion Deployments API
  slug: ravion-deployments-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Describe API from Ravion, for describe.
  name: Ravion Describe API
  slug: ravion-describe-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Domains API from Ravion, for domains.
  name: Ravion Domains API
  slug: ravion-domains-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The EksLoki API from Ravion, for eksloki.
  name: Ravion Eks Loki API
  slug: ravion-eksloki-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The EksPrometheus API from Ravion, for eksprometheus.
  name: Ravion Eks Prometheus API
  slug: ravion-eksprometheus-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Environments API from Ravion, for environments.
  name: Ravion Environments API
  slug: ravion-environments-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ExecutionEnvironments API from Ravion, for executionenvironments.
  name: Ravion Execution Environments API
  slug: ravion-executionenvironments-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The GcpAccounts API from Ravion, for gcpaccounts.
  name: Ravion Gcp Accounts API
  slug: ravion-gcpaccounts-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Git API from Ravion, for git.
  name: Ravion Git API
  slug: ravion-git-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The GitHub Actions API from Ravion, for github actions.
  name: Ravion GitHub Actions API
  slug: ravion-github-actions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Github API from Ravion, for github.
  name: Ravion GitHub API
  slug: ravion-github-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Gitlab API from Ravion, for gitlab.
  name: Ravion GitLab API
  slug: ravion-gitlab-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The GitlabCiConfig API from Ravion, for gitlabciconfig.
  name: Ravion Gitlab Ci Config API
  slug: ravion-gitlabciconfig-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The GitlabCiJobs API from Ravion, for gitlabcijobs.
  name: Ravion Gitlab Ci Jobs API
  slug: ravion-gitlabcijobs-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The GitlabRunners API from Ravion, for gitlabrunners.
  name: Ravion Gitlab Runners API
  slug: ravion-gitlabrunners-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The GitlabServers API from Ravion, for gitlabservers.
  name: Ravion Gitlab Servers API
  slug: ravion-gitlabservers-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Health API from Ravion, for health.
  name: Ravion Health API
  slug: ravion-health-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The InfrastructureEvents API from Ravion, for infrastructureevents.
  name: Ravion Infrastructure Events API
  slug: ravion-infrastructureevents-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Integrations API from Ravion, for integrations.
  name: Ravion Integrations API
  slug: ravion-integrations-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The McpConnections API from Ravion, for mcpconnections.
  name: Ravion MCP Connections API
  slug: ravion-mcpconnections-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Memberships API from Ravion, for memberships.
  name: Ravion Memberships API
  slug: ravion-memberships-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The MergeQueues API from Ravion, for mergequeues.
  name: Ravion Merge Queues API
  slug: ravion-mergequeues-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Metrics API from Ravion, for metrics.
  name: Ravion Metrics API
  slug: ravion-metrics-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleCategories API from Ravion, for modulecategories.
  name: Ravion Module Categories API
  slug: ravion-modulecategories-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleDefinitions API from Ravion, for moduledefinitions.
  name: Ravion Module Definitions API
  slug: ravion-moduledefinitions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleDeploymentPauses API from Ravion, for moduledeploymentpauses.
  name: Ravion Module Deployment Pauses API
  slug: ravion-moduledeploymentpauses-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleInstances API from Ravion, for moduleinstances.
  name: Ravion Module Instances API
  slug: ravion-moduleinstances-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleJobRuns API from Ravion, for modulejobruns.
  name: Ravion Module Job Runs API
  slug: ravion-modulejobruns-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleJobs API from Ravion, for modulejobs.
  name: Ravion Module Jobs API
  slug: ravion-modulejobs-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The ModuleVersions API from Ravion, for moduleversions.
  name: Ravion Module Versions API
  slug: ravion-moduleversions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The NotificationDestinations API from Ravion, for notificationdestinations.
  name: Ravion Notification Destinations API
  slug: ravion-notificationdestinations-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The NotificationDispatches API from Ravion, for notificationdispatches.
  name: Ravion Notification Dispatches API
  slug: ravion-notificationdispatches-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The NotificationEvents API from Ravion, for notificationevents.
  name: Ravion Notification Events API
  slug: ravion-notificationevents-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The OAuth API from Ravion, for oauth.
  name: Ravion OAuth API
  slug: ravion-oauth-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Organizations API from Ravion, for organizations.
  name: Ravion Organizations API
  slug: ravion-organizations-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The PipelineRuns API from Ravion, for pipelineruns.
  name: Ravion Pipeline Runs API
  slug: ravion-pipelineruns-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Pipelines API from Ravion, for pipelines.
  name: Ravion Pipelines API
  slug: ravion-pipelines-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The PipelineStepExecutions API from Ravion, for pipelinestepexecutions.
  name: Ravion Pipeline Step Executions API
  slug: ravion-pipelinestepexecutions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Projects API from Ravion, for projects.
  name: Ravion Projects API
  slug: ravion-projects-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Reports API from Ravion, for reports.
  name: Ravion Reports API
  slug: ravion-reports-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The SandboxAccess API from Ravion, for sandboxaccess.
  name: Ravion Sandbox Access API
  slug: ravion-sandboxaccess-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The SandboxCommands API from Ravion, for sandboxcommands.
  name: Ravion Sandbox Commands API
  slug: ravion-sandboxcommands-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Sandboxes API from Ravion, for sandboxes.
  name: Ravion Sandboxes API
  slug: ravion-sandboxes-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The SandboxPorts API from Ravion, for sandboxports.
  name: Ravion Sandbox Ports API
  slug: ravion-sandboxports-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Sessions API from Ravion, for sessions.
  name: Ravion Sessions API
  slug: ravion-sessions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Slack API from Ravion, for slack.
  name: Ravion Slack API
  slug: ravion-slack-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Stacks API from Ravion, for stacks.
  name: Ravion Stacks API
  slug: ravion-stacks-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The StackWorkspaces API from Ravion, for stackworkspaces.
  name: Ravion Stack Workspaces API
  slug: ravion-stackworkspaces-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Support API from Ravion, for support.
  name: Ravion Support API
  slug: ravion-support-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The TerraformExecutionSummaries API from Ravion, for terraformexecutionsummaries.
  name: Ravion Terraform Execution Summaries API
  slug: ravion-terraformexecutionsummaries-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The TerraformResources API from Ravion, for terraformresources.
  name: Ravion Terraform Resources API
  slug: ravion-terraformresources-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The User API from Ravion, for user.
  name: Ravion User API
  slug: ravion-user-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Values API from Ravion, for values.
  name: Ravion Values API
  slug: ravion-values-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The WebSocket API from Ravion, for websocket.
  name: Ravion WebSocket API
  slug: ravion-websocket-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The API Keys API from Ravion, for api keys.
  name: Ravion API Keys API
  slug: ravion-api-keys-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Billing Plans API from Ravion, for billing plans.
  name: Ravion Billing Plans API
  slug: ravion-billing-plans-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Feature Flags API from Ravion, for feature flags.
  name: Ravion Feature Flags API
  slug: ravion-feature-flags-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Notification Rules API from Ravion, for notification rules.
  name: Ravion Notification Rules API
  slug: ravion-notification-rules-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Pipeline Versions API from Ravion, for pipeline versions.
  name: Ravion Pipeline Versions API
  slug: ravion-pipeline-versions-api
- baseURL: https://api.ravion.com
  baseurl_source: declared
  description: The Service Accounts API from Ravion, for service accounts.
  name: Ravion Service Accounts API
  slug: ravion-service-accounts-api
artifact_total: 104
asyncapis:
- description: ''
  name: Ravion Webhooks
  slug: ravion-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ravion/capabilities/ravion-capability-edges.yml
  title: Ravion Business Capability Map
  type: CapabilityMap
  url: capabilities/ravion-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/ravion/integrations/ravion-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ravion-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ravion/agentic-access/ravion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ravion-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ravion/rate-limits/ravion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ravion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ravion/plans/ravion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ravion-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ravion/rules/ravion-rules.yml
  title: ''
  type: Spectral
  url: rules/ravion-rules.yml
- group: design
  href: https://artifacts.apis.io/ravion/json-ld/ravion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ravion-context.jsonld
- group: design
  href: https://artifacts.apis.io/ravion/vocabulary/ravion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ravion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ravion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ravion/asyncapi/ravion-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ravion-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ravion/data-model/ravion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ravion-data-model.yml
- group: build
  href: https://artifacts.apis.io/ravion/cli/ravion-cli.yml
  title: ''
  type: CLI
  url: cli/ravion-cli.yml
- group: operate
  href: https://artifacts.apis.io/ravion/changelog/ravion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ravion-changelog.yml
- group: design
  href: https://artifacts.apis.io/ravion/conventions/ravion-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ravion-conventions.yml
- group: design
  href: https://artifacts.apis.io/ravion/conventions/ravion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ravion-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ravion.com/security
- group: design
  href: https://artifacts.apis.io/ravion/lifecycle/ravion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ravion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ravion/errors/ravion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ravion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ravion/conformance/ravion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ravion-conformance.yml
- group: other
  href: https://artifacts.apis.io/ravion/overlays/ravion-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ravion-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ravion/llms/ravion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ravion-llms.txt
- group: other
  href: https://artifacts.apis.io/ravion/a2a/ravion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ravion-a2a.yml
- group: build
  href: https://artifacts.apis.io/ravion/mcp/ravion-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ravion-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ravion/mcp/ravion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ravion-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ravion/well-known/ravion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ravion-security.txt
- group: agent
  href: https://artifacts.apis.io/ravion/well-known/ravion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ravion-well-known.yml
- group: other
  href: https://artifacts.apis.io/ravion/hosts/ravion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ravion-hosts.yml
- group: other
  href: https://artifacts.apis.io/ravion/vendors/ravion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ravion-vendors.yml
- group: build
  href: https://artifacts.apis.io/ravion/packages/ravion-packages.yml
  title: ''
  type: SDKs
  url: packages/ravion-packages.yml
- group: build
  href: https://artifacts.apis.io/ravion/packages/ravion-packages.yml
  title: ''
  type: Packages
  url: packages/ravion-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ravion.com
- group: auth
  title: ''
  type: Security
  url: https://www.ravion.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ravion.com/docs/cli/reference/setup
- group: auth
  href: https://artifacts.apis.io/ravion/authentication/ravion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ravion-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ravion/security/ravion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ravion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ravion/security/ravion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ravion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ravion/security/ravion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ravion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ravion.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ravion.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.ravion.com/docs/api-reference/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ravion.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.ravion.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ravion.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ravion.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ravion.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ravionhq
- group: company
  title: ''
  type: About
  url: https://www.ravion.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ravion.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trustcenter.flightcontrol.dev/
created: '2026-12-23'
description: 'Ravion (Blitz Revolution Inc., the successor to Flightcontrol) gives teams and their agents building blocks for CI/CD pipelines, deploys and Terraform automation that run in the customer''s own AWS account: an open module library, preview environments, GitHub Actions runners, sandboxes, logs and metrics from CloudWatch, and a public REST API, CLI and hosted MCP server for automating projects, environments, pipelines and deployments.'
image: https://www.ravion.com/og/home.png?v=fb14ca6e
json_schemas:
- name: Deployment.Model
  property_count: 25
  slug: ravion-deployment-model
- name: ExecutionEnvironment.SandboxPoolConfig
  property_count: 9
  slug: ravion-execution-environment-sandbox-pool-config
- name: GcpAccountBootstrap
  property_count: 19
  slug: ravion-gcp-account-bootstrap
- name: ModuleJobRun.Model
  property_count: 32
  slug: ravion-module-job-run-model
- name: SandboxCreateRequest
  property_count: 16
  slug: ravion-sandbox-create-request
- name: Sandbox
  property_count: 29
  slug: ravion-sandbox
jsonld:
- class_count: 120
  name: Ravion Context
  property_count: 239
  slug: ravion-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ravion.com requiring OAuth.
  name: Ravion MCP servers
  slug: ravion-mcp-servers
modified: '2026-12-23'
name: Ravion
nav: Providers
network: true
overview: 'Ravion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including Acm Certificates API, Activity API, Alerts API, and 81 more. Tagged areas include Company, CI/CD, DevOps, Infrastructure as Code, and Terraform.


  The Ravion catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ravion''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, API reference, engineering blog, and 42 more developer resources.'
plans:
- name: Ravion Plans Pricing
  plan_count: 3
  slug: ravion-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Ravion Rate Limits
  slug: ravion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Ravion API Rules
  rule_count: 52
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 18
  slug: ravion-rules
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.35
      facet: regulatory
      mean: 15.1
      score: 44.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 68.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.6
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 85.3
    developer_ergonomics: 65.1
    discoverability: 85.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 82
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Ravion Authentication
  slug: ravion-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Ravion Domain Security
  slug: ravion-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ravion Vulnerability Disclosure
  slug: ravion-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ravion Trust Center
  slug: ravion-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: ravion-apply-project-config
  slug: ravion-apply-project-config
  url: https://artifacts.apis.io/ravion/skills/ravion-apply-project-config.md
- name: ravion-deploy-and-rollback
  slug: ravion-deploy-and-rollback
  url: https://artifacts.apis.io/ravion/skills/ravion-deploy-and-rollback.md
- name: ravion-trigger-pipeline-run
  slug: ravion-trigger-pipeline-run
  url: https://artifacts.apis.io/ravion/skills/ravion-trigger-pipeline-run.md
slug: ravion
tags:
- Company
- CI/CD
- DevOps
- Infrastructure as Code
- Terraform
- Amazon Web Services
- Platform Engineering
- Deployment
- MCP
website: https://www.ravion.com
---
