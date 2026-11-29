---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 106
  human_in_the_loop: 6
  name: Azure Container Apps Agentic Access
  operation_count: 236
  slug: azure-container-apps-agentic-access
  summary_line: 236 operations · 106 acting · 6 human-in-the-loop
api_count: 3
apis:
- baseURL: https://management.azure.com
  baseurl_source: spec
  description: Manage container app jobs
  name: Azure Container Apps Jobs API
  slug: azure-container-apps-jobs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Agents API from Azure Container Apps — 5 operation(s) for agents.
  name: Azure Container Apps Agents API
  slug: azure-container-apps-agents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AgentsConnectors API from Azure Container Apps — 4 operation(s) for agentsconnectors.
  name: Azure Container Apps Agents Connectors API
  slug: azure-container-apps-agentsconnectors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailableEnvironmentModes API from Azure Container Apps — 1 operation(s) for availableenvironmentmodes.
  name: Azure Container Apps Available Environment Modes API
  slug: azure-container-apps-availableenvironmentmodes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailableWorkloadProfiles API from Azure Container Apps — 1 operation(s) for availableworkloadprofiles.
  name: Azure Container Apps Available Workload Profiles API
  slug: azure-container-apps-availableworkloadprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureFunctionsOnContainerApps API from Azure Container Apps — 4 operation(s) for azurefunctionsoncontainerapps.
  name: Azure Container Apps Azure Functions On Container Apps API
  slug: azure-container-apps-azurefunctionsoncontainerapps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BillingMeters API from Azure Container Apps — 1 operation(s) for billingmeters.
  name: Azure Container Apps Billing Meters API
  slug: azure-container-apps-billingmeters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Certificates API from Azure Container Apps — 4 operation(s) for certificates.
  name: Azure Container Apps Certificates API
  slug: azure-container-apps-certificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectedEnvironments API from Azure Container Apps — 6 operation(s) for connectedenvironments.
  name: Azure Container Apps Connected Environments API
  slug: azure-container-apps-connectedenvironments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectedEnvironmentsStorages API from Azure Container Apps — 2 operation(s) for connectedenvironmentsstorages.
  name: Azure Container Apps Connected Environments Storages API
  slug: azure-container-apps-connectedenvironmentsstorages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsAuthConfigs API from Azure Container Apps — 2 operation(s) for containerappsauthconfigs.
  name: Azure Container Apps Container Apps Auth Configs API
  slug: azure-container-apps-containerappsauthconfigs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsLabelHistory API from Azure Container Apps — 2 operation(s) for containerappslabelhistory.
  name: Azure Container Apps Container Apps Label History API
  slug: azure-container-apps-containerappslabelhistory-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsRevisionReplicas API from Azure Container Apps — 2 operation(s) for containerappsrevisionreplicas.
  name: Azure Container Apps Container Apps Revision Replicas API
  slug: azure-container-apps-containerappsrevisionreplicas-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsRevisions API from Azure Container Apps — 5 operation(s) for containerappsrevisions.
  name: Azure Container Apps Container Apps Revisions API
  slug: azure-container-apps-containerappsrevisions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsSessionPools API from Azure Container Apps — 3 operation(s) for containerappssessionpools.
  name: Azure Container Apps Container Apps Session Pools API
  slug: azure-container-apps-containerappssessionpools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerAppsSourceControls API from Azure Container Apps — 2 operation(s) for containerappssourcecontrols.
  name: Azure Container Apps Container Apps Source Controls API
  slug: azure-container-apps-containerappssourcecontrols-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DaprComponentResiliencyPolicies API from Azure Container Apps — 2 operation(s) for daprcomponentresiliencypolicies.
  name: Azure Container Apps Dapr Component Resiliency Policies API
  slug: azure-container-apps-daprcomponentresiliencypolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DaprComponents API from Azure Container Apps — 6 operation(s) for daprcomponents.
  name: Azure Container Apps Dapr Components API
  slug: azure-container-apps-daprcomponents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Diagnostics API from Azure Container Apps — 11 operation(s) for diagnostics.
  name: Azure Container Apps Diagnostics API
  slug: azure-container-apps-diagnostics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DotNetComponents API from Azure Container Apps — 2 operation(s) for dotnetcomponents.
  name: Azure Container Apps Dot Net Components API
  slug: azure-container-apps-dotnetcomponents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FunctionsExtension API from Azure Container Apps — 1 operation(s) for functionsextension.
  name: Azure Container Apps Functions Extension API
  slug: azure-container-apps-functionsextension-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HttpRouteConfig API from Azure Container Apps — 2 operation(s) for httprouteconfig.
  name: Azure Container Apps HTTP Route Config API
  slug: azure-container-apps-httprouteconfig-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JavaComponents API from Azure Container Apps — 2 operation(s) for javacomponents.
  name: Azure Container Apps Java Components API
  slug: azure-container-apps-javacomponents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LogicApps API from Azure Container Apps — 4 operation(s) for logicapps.
  name: Azure Container Apps Logic Apps API
  slug: azure-container-apps-logicapps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MaintenanceConfigurations API from Azure Container Apps — 2 operation(s) for maintenanceconfigurations.
  name: Azure Container Apps Maintenance Configurations API
  slug: azure-container-apps-maintenanceconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedCertificates API from Azure Container Apps — 2 operation(s) for managedcertificates.
  name: Azure Container Apps Managed Certificates API
  slug: azure-container-apps-managedcertificates-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedEnvironments API from Azure Container Apps — 18 operation(s) for managedenvironments.
  name: Azure Container Apps Managed Environments API
  slug: azure-container-apps-managedenvironments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ManagedEnvironmentsStorages API from Azure Container Apps — 2 operation(s) for managedenvironmentsstorages.
  name: Azure Container Apps Managed Environments Storages API
  slug: azure-container-apps-managedenvironmentsstorages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Container Apps — 4 operation(s) for privatelinkresources.
  name: Azure Container Apps Private Link Resources API
  slug: azure-container-apps-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SandboxGroups API from Azure Container Apps — 3 operation(s) for sandboxgroups.
  name: Azure Container Apps Sandbox Groups API
  slug: azure-container-apps-sandboxgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Container Apps — 1 operation(s) for subscriptions.
  name: Azure Container Apps Subscriptions API
  slug: azure-container-apps-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SupportedAgentModels API from Azure Container Apps — 1 operation(s) for supportedagentmodels.
  name: Azure Container Apps Supported Agent Models API
  slug: azure-container-apps-supportedagentmodels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure Container Apps — 2 operation(s) for usages.
  name: Azure Container Apps Usages API
  slug: azure-container-apps-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VnetConnections API from Azure Container Apps — 2 operation(s) for vnetconnections.
  name: Azure Container Apps Vnet Connections API
  slug: azure-container-apps-vnetconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Container Apps API from Azure Container Apps — 17 operation(s) for container apps.
  name: Azure Container Apps Container Apps API
  slug: azure-container-apps-container-apps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Container Apps — 1 operation(s) for operations.
  name: Azure Container Apps Operations API
  slug: azure-container-apps-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Container Apps — 4 operation(s) for private endpoint connections.
  name: Azure Container Apps Private Endpoint Connections API
  slug: azure-container-apps-private-endpoint-connections-api
arazzos:
- description: Find the most recent revision of an app, inspect it, and activate it if it is inactive.
  name: Azure Container Apps Activate Latest Revision
  slug: azure-container-apps-activate-latest-revision-workflow
- description: Read an app, then enumerate its secrets and authentication configurations for a security review.
  name: Azure Container Apps Audit App Security
  slug: azure-container-apps-audit-app-security-workflow
- description: Delete a container app and confirm it no longer appears in the resource group listing.
  name: Azure Container Apps Decommission App
  slug: azure-container-apps-decommission-app-workflow
- description: Create a managed environment, wait for it, then create a container app inside it and wait for that too.
  name: Azure Container Apps Deploy App Into New Environment
  slug: azure-container-apps-deploy-app-into-new-environment-workflow
- description: Enable the Dapr sidecar on a container app, wait for the new revision to provision, then list revisions.
  name: Azure Container Apps Enable Dapr Sidecar
  slug: azure-container-apps-enable-dapr-sidecar-workflow
- description: Create a manually triggered job, wait until it is provisioned, then start an execution.
  name: Azure Container Apps Provision and Run Job
  slug: azure-container-apps-provision-and-run-job-workflow
- description: Verify the target environment is ready, create a container app, and poll until it is provisioned.
  name: Azure Container Apps Provision Container App
  slug: azure-container-apps-provision-container-app-workflow
- description: Create a managed environment and poll its provisioning state until it reaches Succeeded.
  name: Azure Container Apps Provision Managed Environment
  slug: azure-container-apps-provision-managed-environment-workflow
- description: Restart the active revision of an app and poll its revision replicas until it is running again.
  name: Azure Container Apps Restart Active Revision
  slug: azure-container-apps-restart-active-revision-workflow
- description: Write a new secret value to an app, wait for provisioning, then list secrets to confirm it is present.
  name: Azure Container Apps Rotate and Verify Secrets
  slug: azure-container-apps-rotate-and-verify-secrets-workflow
- description: Confirm a job is provisioned and manually triggerable, then start an execution.
  name: Azure Container Apps Run Existing Job
  slug: azure-container-apps-run-existing-job-workflow
- description: List an app's revisions, shift ingress traffic to a chosen revision, then wait for the change to apply.
  name: Azure Container Apps Shift Revision Traffic
  slug: azure-container-apps-shift-revision-traffic-workflow
- description: Roll out a new image to a container app, wait for provisioning, then list the resulting revisions.
  name: Azure Container Apps Update App and List Revisions
  slug: azure-container-apps-update-app-and-list-revisions-workflow
artifact_total: 135
collections:
- collection_type: postman
  name: Azure Container Apps Authentication API
  slug: postman-azure-container-apps-authentication-api
- collection_type: postman
  name: Azure Authentication Container Apps API
  slug: postman-azure-container-apps-container-apps-api
- collection_type: postman
  name: Azure Container Apps Authentication Jobs API
  slug: postman-azure-container-apps-jobs-api
- collection_type: postman
  name: Azure Container Apps Authentication Managed Environments API
  slug: postman-azure-container-apps-managed-environments-api
- collection_type: postman
  name: Azure Container Apps Authentication Revisions API
  slug: postman-azure-container-apps-revisions-api
- collection_type: open
  name: Azure Container Apps Authentication API
  slug: open-azure-container-apps-authentication-api
- collection_type: open
  name: Azure Authentication Container Apps API
  slug: open-azure-container-apps-container-apps-api
- collection_type: open
  name: Azure Container Apps Authentication Jobs API
  slug: open-azure-container-apps-jobs-api
- collection_type: open
  name: Azure Container Apps Authentication Managed Environments API
  slug: open-azure-container-apps-managed-environments-api
- collection_type: open
  name: Azure Container Apps Authentication Revisions API
  slug: open-azure-container-apps-revisions-api
- collection_type: open
  name: Azure Container Apps API
  slug: open-azure-container-apps
common:
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/container-apps
- group: design
  href: https://artifacts.apis.io/azure-container-apps/rules/azure-container-apps-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-apps-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/rules/azure-container-apps-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-apps-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/rules/azure-container-apps-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-apps-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/json-ld/azure-container-apps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-container-apps-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-container-apps/vocabulary/azure-container-apps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-container-apps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-apps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/data-model/azure-container-apps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-container-apps-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-container-apps/cli/azure-container-apps-cli.yml
  title: ''
  type: CLI
  url: cli/azure-container-apps-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/conventions/azure-container-apps-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/azure-container-apps-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/conventions/azure-container-apps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-container-apps-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servicetrust.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/security/azure-container-apps-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azure-container-apps-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/security/azure-container-apps-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-container-apps-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/lifecycle/azure-container-apps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-container-apps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/errors/azure-container-apps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-container-apps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/conformance/azure-container-apps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-container-apps-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-apps/mcp/azure-container-apps-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azure-container-apps-mcp.yml
- group: other
  href: https://artifacts.apis.io/azure-container-apps/hosts/azure-container-apps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-container-apps-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-container-apps/vendors/azure-container-apps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-container-apps-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-container-apps/packages/azure-container-apps-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-container-apps-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-container-apps/packages/azure-container-apps-packages.yml
  title: ''
  type: Packages
  url: packages/azure-container-apps-packages.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-apps/plans/azure-container-apps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-container-apps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/azure-container-apps/rate-limits/azure-container-apps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-container-apps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-apps/finops/azure-container-apps-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-container-apps-finops.yml
- group: other
  href: https://artifacts.apis.io/azure-container-apps/capabilities/azure-container-apps-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-container-apps-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/microsoft/azure-container-apps/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/microsoft/azure-container-apps/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/microsoft/azure-container-apps/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/microsoft/azure-container-apps/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/microsoft/azure-container-apps/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-container-apps/overview
- group: agent
  href: https://artifacts.apis.io/azure-container-apps/agentic-access/azure-container-apps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-container-apps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/security/azure-container-apps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-container-apps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/authentication/azure-container-apps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-container-apps-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-apps/scopes/azure-container-apps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-container-apps-scopes.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-activate-latest-revision-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-activate-latest-revision-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-audit-app-security-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-audit-app-security-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-decommission-app-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-decommission-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-deploy-app-into-new-environment-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-deploy-app-into-new-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-enable-dapr-sidecar-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-enable-dapr-sidecar-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-provision-and-run-job-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-provision-and-run-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-provision-container-app-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-provision-container-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-provision-managed-environment-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-provision-managed-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-restart-active-revision-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-restart-active-revision-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-rotate-and-verify-secrets-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-rotate-and-verify-secrets-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-run-existing-job-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-run-existing-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-shift-revision-traffic-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-shift-revision-traffic-workflow.yml
- group: design
  href: https://artifacts.apis.io/azure-container-apps/arazzo/azure-container-apps-update-app-and-list-revisions-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/azure-container-apps-update-app-and-list-revisions-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/container-apps/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/container-apps/get-started
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/microsoft/azure-container-apps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/container-apps/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: FAQ
  url: https://learn.microsoft.com/en-us/azure/container-apps/faq
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/azure-container-apps/refs/heads/main/rules/azure-container-apps-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/azure-container-apps/refs/heads/main/vocabulary/azure-container-apps-vocabulary.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/azure-container-apps/refs/heads/main/json-ld/azure-container-apps-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: other
  href: https://artifacts.apis.io/azure-container-apps/compliance/azure-container-apps-compliance.yml
  title: ''
  type: Attestations
  url: compliance/azure-container-apps-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-apps/data-license/azure-container-apps-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-container-apps-data-license.yml
created: '2026-03-26'
description: Azure Container Apps is a serverless container service for running microservices and containerized applications with built-in autoscaling, traffic splitting, and Dapr integration. It enables developers to deploy containers without managing complex infrastructure while supporting event-driven architectures and microservices patterns.
examples:
- key_count: 4
  name: Azure Container Apps Auth Config Example
  slug: azure-container-apps-auth-config-example
- key_count: 6
  name: Azure Container Apps Configuration Example
  slug: azure-container-apps-configuration-example
- key_count: 7
  name: Azure Container Apps Container App Example
  slug: azure-container-apps-container-app-example
- key_count: 2
  name: Azure Container Apps Container App Secret Example
  slug: azure-container-apps-container-app-secret-example
- key_count: 8
  name: Azure Container Apps Container Example
  slug: azure-container-apps-container-example
- key_count: 6
  name: Azure Container Apps Job Example
  slug: azure-container-apps-job-example
- key_count: 4
  name: Azure Container Apps Job Execution Example
  slug: azure-container-apps-job-execution-example
- key_count: 2
  name: Azure Container Apps Job Execution Template Example
  slug: azure-container-apps-job-execution-template-example
- key_count: 6
  name: Azure Container Apps Managed Environment Example
  slug: azure-container-apps-managed-environment-example
- key_count: 4
  name: Azure Container Apps Revision Example
  slug: azure-container-apps-revision-example
- key_count: 4
  name: Azure Container Apps Secret Example
  slug: azure-container-apps-secret-example
- key_count: 7
  name: Azure Container Apps Template Example
  slug: azure-container-apps-template-example
features:
- description: Run containers without managing servers or Kubernetes cluster infrastructure.
  name: Serverless Containers
- description: Automatically scale based on HTTP traffic, event messages, or custom KEDA scalers.
  name: Built-in Autoscaling
- description: Gradually shift traffic between container revisions for canary deployments and A/B testing.
  name: Traffic Splitting
- description: Built-in support for the Dapr distributed application runtime for service discovery and state management.
  name: Dapr Integration
- description: Shared networking and logging infrastructure for groups of container apps.
  name: Managed Environments
- description: Secure, ephemeral code-interpreter and custom container sessions with data-plane REST APIs.
  name: Dynamic Sessions
- description: Schedule and run containerized batch jobs on demand or on a schedule.
  name: Jobs Support
- description: Deploy AI/ML workloads on GPU-enabled container instances.
  name: GPU Support
finops:
- has_sources: true
  method: derived
  name: Azure Container Apps Finops
  primary_unit: ''
  service_category: ''
  slug: azure-container-apps-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-container-apps.png
integrations:
- description: Share underlying Kubernetes infrastructure while abstracting cluster management complexity.
  name: Azure Kubernetes Service
- description: Pull container images directly from private ACR registries with managed identity.
  name: Azure Container Registry
- description: Trigger container app scaling based on Service Bus queue depth.
  name: Azure Service Bus
- description: Process streaming data from Event Hubs with auto-scaling.
  name: Azure Event Hubs
- description: Deploy container apps directly from GitHub Actions CI/CD workflows.
  name: GitHub Actions
- description: Built-in Dapr runtime support for distributed systems patterns.
  name: Dapr
- description: Native integration with Azure Monitor and Log Analytics for observability.
  name: Azure Monitor
json_schemas:
- name: AuthConfig
  property_count: 4
  slug: azure-container-apps-auth-config
- name: Configuration
  property_count: 6
  slug: azure-container-apps-configuration
- name: ContainerApp
  property_count: 7
  slug: azure-container-apps-container-app
- name: ContainerAppSecret
  property_count: 2
  slug: azure-container-apps-container-app-secret
- name: Container
  property_count: 8
  slug: azure-container-apps-container
- name: JobExecution
  property_count: 4
  slug: azure-container-apps-job-execution
- name: JobExecutionTemplate
  property_count: 2
  slug: azure-container-apps-job-execution-template
- name: Job
  property_count: 6
  slug: azure-container-apps-job
- name: ManagedEnvironment
  property_count: 6
  slug: azure-container-apps-managed-environment
- name: Revision
  property_count: 4
  slug: azure-container-apps-revision
- name: Secret
  property_count: 4
  slug: azure-container-apps-secret
- name: Template
  property_count: 7
  slug: azure-container-apps-template
json_structures:
- name: Azure Container Apps Auth Config Structure
  property_count: 4
  slug: azure-container-apps-auth-config-structure
- name: Azure Container Apps Configuration Structure
  property_count: 6
  slug: azure-container-apps-configuration-structure
- name: Azure Container Apps Container App Secret Structure
  property_count: 2
  slug: azure-container-apps-container-app-secret-structure
- name: Azure Container Apps Container App Structure
  property_count: 7
  slug: azure-container-apps-container-app-structure
- name: Azure Container Apps Container Structure
  property_count: 8
  slug: azure-container-apps-container-structure
- name: Azure Container Apps Job Execution Structure
  property_count: 4
  slug: azure-container-apps-job-execution-structure
- name: Azure Container Apps Job Execution Template Structure
  property_count: 2
  slug: azure-container-apps-job-execution-template-structure
- name: Azure Container Apps Job Structure
  property_count: 6
  slug: azure-container-apps-job-structure
- name: Azure Container Apps Managed Environment Structure
  property_count: 6
  slug: azure-container-apps-managed-environment-structure
- name: Azure Container Apps Revision Structure
  property_count: 4
  slug: azure-container-apps-revision-structure
- name: Azure Container Apps Secret Structure
  property_count: 4
  slug: azure-container-apps-secret-structure
- name: Azure Container Apps Template Structure
  property_count: 7
  slug: azure-container-apps-template-structure
jsonld:
- class_count: 13
  name: Azure Container Apps Context
  property_count: 28
  slug: azure-container-apps-context
layout: provider
mcp_servers:
- description: Microsoft ships the Azure MCP Server (@azure/mcp), a local stdio server whose README lists an "Azure Container Apps - Container hosting" area with prompts such as "List the container apps in my subscr
  name: Azure Container Apps MCP
  slug: azure-container-apps-mcp
modified: '2026-05-19'
name: Azure Container Apps
nav: Providers
network: true
overview: 'Azure Container Apps publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Jobs API, Agents API, Agents Connectors API, and 34 more. Tagged areas include Microsoft Azure, Containers, Dapr, Kubernetes, and Microservices.


  The Azure Container Apps catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Azure Container Apps'' developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, pricing, signup flow, and 60 more developer resources.'
plans:
- name: Azure Container Apps Plans Pricing
  plan_count: 0
  slug: azure-container-apps-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 6
  name: Azure Container Apps Rate Limits
  slug: azure-container-apps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Container Apps — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-container-apps-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Azure Container Apps API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 14
  slug: azure-container-apps-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Azure Container Apps API Rules
  rule_count: 23
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 13
  slug: azure-container-apps-spectral-rules
scopes:
- name: Azure Container Apps Scopes
  scope_count: 1
  slug: azure-container-apps-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: base
      contribution: 1.3
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.3
  coverage:
    artifact_dirs: 42
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 66.4
    developer_ergonomics: 72.0
    discoverability: 68.3
    operational_transparency: 71.4
  open_source:
    applies: true
    score: 75.0
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 80
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/azure-container-apps/azure-container-apps-2026-06-20T172841.png
security:
- kind: authentication
  name: Azure Container Apps Authentication
  slug: azure-container-apps-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Container Apps Domain Security
  slug: azure-container-apps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Container Apps Vulnerability Disclosure
  slug: azure-container-apps-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Azure Container Apps Trust Center
  slug: azure-container-apps-trust-center
  summary_line: SOC 1, SOC 2, ISO 27001, FedRAMP, HIPAA
skill_count: 3
skills:
- name: azure-container-apps-deploy-container-app
  slug: azure-container-apps-deploy-container-app
- name: azure-container-apps-manage-revisions
  slug: azure-container-apps-manage-revisions
- name: azure-container-apps-run-job
  slug: azure-container-apps-run-job
slug: azure-container-apps
tags:
- Microsoft Azure
- Containers
- Dapr
- Kubernetes
- Microservices
- Serverless
use_cases:
- description: Deploy and scale individual microservices independently with built-in service discovery.
  name: Microservices Architecture
- description: Host REST APIs with automatic HTTPS, custom domains, and traffic management.
  name: API Backend Deployment
- description: Process messages from Service Bus, Event Hubs, and storage queues with KEDA-based scaling.
  name: Event-Driven Processing
- description: Run AI inference workloads on GPU-enabled container instances with dynamic sessions.
  name: AI and ML Workloads
- description: Run scheduled and on-demand batch jobs without maintaining dedicated infrastructure.
  name: Background Jobs
- description: Build microservices with Dapr for pub/sub messaging, service invocation, and state management.
  name: Dapr Microservices
website: https://azure.microsoft.com/en-us/products/container-apps
---
