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
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 753
  human_in_the_loop: 29
  name: Spectro Cloud Agentic Access
  operation_count: 1341
  slug: spectro-cloud-agentic-access
  summary_line: 1341 operations · 753 acting · 29 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The activations API from Spectro Cloud — 1 operation(s) for activations.
  name: Spectro Cloud Activations API
  slug: spectro-cloud-activations-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The appProfiles API from Spectro Cloud — 11 operation(s) for appprofiles.
  name: Spectro Cloud App Profiles API
  slug: spectro-cloud-appprofiles-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The audits API from Spectro Cloud — 4 operation(s) for audits.
  name: Spectro Cloud Audits API
  slug: spectro-cloud-audits-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  conformant_ops: 4
  description: The auth API from Spectro Cloud — 17 operation(s) for auth.
  name: Spectro Cloud Auth API
  slug: spectro-cloud-auth-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The cloudconfigs API from Spectro Cloud — 87 operation(s) for cloudconfigs.
  name: Spectro Cloud Cloudconfigs API
  slug: spectro-cloud-cloudconfigs-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The clouds API from Spectro Cloud — 95 operation(s) for clouds.
  name: Spectro Cloud Clouds API
  slug: spectro-cloud-clouds-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The clusterprofiles API from Spectro Cloud — 26 operation(s) for clusterprofiles.
  name: Spectro Cloud Clusterprofiles API
  slug: spectro-cloud-clusterprofiles-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The clusterTemplates API from Spectro Cloud — 11 operation(s) for clustertemplates.
  name: Spectro Cloud Cluster Templates API
  slug: spectro-cloud-clustertemplates-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The dashboard API from Spectro Cloud — 61 operation(s) for dashboard.
  name: Spectro Cloud Dashboard API
  slug: spectro-cloud-dashboard-api
- baseURL: https://edge-host-ip:5080
  baseurl_source: contract
  description: The edge-mgmt API from Spectro Cloud — 64 operation(s) for edge-mgmt.
  name: Spectro Cloud Edge Mgmt API
  slug: spectro-cloud-edge-mgmt-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The edgehosts API from Spectro Cloud — 22 operation(s) for edgehosts.
  name: Spectro Cloud Edgehosts API
  slug: spectro-cloud-edgehosts-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The events API from Spectro Cloud — 3 operation(s) for events.
  name: Spectro Cloud Events API
  slug: spectro-cloud-events-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The features API from Spectro Cloud — 2 operation(s) for features.
  name: Spectro Cloud Features API
  slug: spectro-cloud-features-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The filters API from Spectro Cloud — 4 operation(s) for filters.
  name: Spectro Cloud Filters API
  slug: spectro-cloud-filters-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The grpc API from Spectro Cloud — 1 operation(s) for grpc.
  name: Spectro Cloud Grpc API
  slug: spectro-cloud-grpc-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The health API from Spectro Cloud — 2 operation(s) for health.
  name: Spectro Cloud Health API
  slug: spectro-cloud-health-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The installers API from Spectro Cloud — 1 operation(s) for installers.
  name: Spectro Cloud Installers API
  slug: spectro-cloud-installers-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The metrics API from Spectro Cloud — 2 operation(s) for metrics.
  name: Spectro Cloud Metrics API
  slug: spectro-cloud-metrics-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The notifications API from Spectro Cloud — 5 operation(s) for notifications.
  name: Spectro Cloud Notifications API
  slug: spectro-cloud-notifications-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The overlords API from Spectro Cloud — 29 operation(s) for overlords.
  name: Spectro Cloud Overlords API
  slug: spectro-cloud-overlords-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The packs API from Spectro Cloud — 6 operation(s) for packs.
  name: Spectro Cloud Packs API
  slug: spectro-cloud-packs-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The pcg API from Spectro Cloud — 4 operation(s) for pcg.
  name: Spectro Cloud Pcg API
  slug: spectro-cloud-pcg-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The permissions API from Spectro Cloud — 1 operation(s) for permissions.
  name: Spectro Cloud Permissions API
  slug: spectro-cloud-permissions-api
- baseURL: https://edge-host-ip:5080
  baseurl_source: contract
  description: The ping API from Spectro Cloud — 1 operation(s) for ping.
  name: Spectro Cloud Ping API
  slug: spectro-cloud-ping-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The plans API from Spectro Cloud — 9 operation(s) for plans.
  name: Spectro Cloud Plans API
  slug: spectro-cloud-plans-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The projects API from Spectro Cloud — 12 operation(s) for projects.
  name: Spectro Cloud Projects API
  slug: spectro-cloud-projects-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The registries API from Spectro Cloud — 28 operation(s) for registries.
  name: Spectro Cloud Registries API
  slug: spectro-cloud-registries-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The roles API from Spectro Cloud — 3 operation(s) for roles.
  name: Spectro Cloud Roles API
  slug: spectro-cloud-roles-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The services API from Spectro Cloud — 2 operation(s) for services.
  name: Spectro Cloud Services API
  slug: spectro-cloud-services-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The spcPolicies API from Spectro Cloud — 5 operation(s) for spcpolicies.
  name: Spectro Cloud Spc Policies API
  slug: spectro-cloud-spcpolicies-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The spectroclusters API from Spectro Cloud — 158 operation(s) for spectroclusters.
  name: Spectro Cloud Spectroclusters API
  slug: spectro-cloud-spectroclusters-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The system API from Spectro Cloud — 95 operation(s) for system.
  name: Spectro Cloud System API
  slug: spectro-cloud-system-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The teams API from Spectro Cloud — 7 operation(s) for teams.
  name: Spectro Cloud Teams API
  slug: spectro-cloud-teams-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The tenants API from Spectro Cloud — 51 operation(s) for tenants.
  name: Spectro Cloud Tenants API
  slug: spectro-cloud-tenants-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The tunnel API from Spectro Cloud — 1 operation(s) for tunnel.
  name: Spectro Cloud Tunnel API
  slug: spectro-cloud-tunnel-api
- baseURL: https://edge-host-ip:5080
  baseurl_source: contract
  description: The users API from Spectro Cloud — 44 operation(s) for users.
  name: Spectro Cloud Users API
  slug: spectro-cloud-users-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The workspaces API from Spectro Cloud — 14 operation(s) for workspaces.
  name: Spectro Cloud Workspaces API
  slug: spectro-cloud-workspaces-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The API Keys API from Spectro Cloud — 3 operation(s) for api keys.
  name: Spectro Cloud API Keys API
  slug: spectro-cloud-api-keys-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The App Deployments API from Spectro Cloud — 9 operation(s) for app deployments.
  name: Spectro Cloud App Deployments API
  slug: spectro-cloud-app-deployments-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The Cloud Accounts API from Spectro Cloud — 32 operation(s) for cloud accounts.
  name: Spectro Cloud Cloud Accounts API
  slug: spectro-cloud-cloud-accounts-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The cluster groups API from Spectro Cloud — 10 operation(s) for cluster groups.
  name: Spectro Cloud cluster groups API
  slug: spectro-cloud-cluster-groups-api
- baseURL: https://api.spectrocloud.com
  baseurl_source: declared
  description: The Data Sinks API from Spectro Cloud — 1 operation(s) for data sinks.
  name: Spectro Cloud Data Sinks API
  slug: spectro-cloud-data-sinks-api
artifact_total: 261
collections:
- collection_type: open
  name: Local Management APIs activations API
  slug: open-spectro-cloud-activations-api
- collection_type: open
  name: Local Management APIs activations apiKeys API
  slug: open-spectro-cloud-apikeys-api
- collection_type: open
  name: Local Management APIs activations appDeployments API
  slug: open-spectro-cloud-appdeployments-api
- collection_type: open
  name: Local Management APIs activations appProfiles API
  slug: open-spectro-cloud-appprofiles-api
- collection_type: open
  name: Local Management APIs activations audits API
  slug: open-spectro-cloud-audits-api
- collection_type: open
  name: Local Management APIs activations auth API
  slug: open-spectro-cloud-auth-api
- collection_type: open
  name: Local Management APIs activations cloudaccounts API
  slug: open-spectro-cloud-cloudaccounts-api
- collection_type: open
  name: Local Management APIs activations cloudconfigs API
  slug: open-spectro-cloud-cloudconfigs-api
- collection_type: open
  name: Local Management APIs activations clouds API
  slug: open-spectro-cloud-clouds-api
- collection_type: open
  name: Local Management APIs activations clustergroups API
  slug: open-spectro-cloud-clustergroups-api
- collection_type: open
  name: Local Management APIs activations clusterprofiles API
  slug: open-spectro-cloud-clusterprofiles-api
- collection_type: open
  name: Local Management APIs activations clusterTemplates API
  slug: open-spectro-cloud-clustertemplates-api
- collection_type: open
  name: Local Management APIs activations dashboard API
  slug: open-spectro-cloud-dashboard-api
- collection_type: open
  name: Local Management APIs activations datasinks API
  slug: open-spectro-cloud-datasinks-api
- collection_type: open
  name: Local Management APIs activations edge-mgmt API
  slug: open-spectro-cloud-edge-mgmt-api
- collection_type: open
  name: Local Management APIs activations edgehosts API
  slug: open-spectro-cloud-edgehosts-api
- collection_type: open
  name: Local Management APIs activations events API
  slug: open-spectro-cloud-events-api
- collection_type: open
  name: Local Management APIs activations features API
  slug: open-spectro-cloud-features-api
- collection_type: open
  name: Local Management APIs activations filters API
  slug: open-spectro-cloud-filters-api
- collection_type: open
  name: Local Management APIs activations grpc API
  slug: open-spectro-cloud-grpc-api
- collection_type: open
  name: Local Management APIs activations health API
  slug: open-spectro-cloud-health-api
- collection_type: open
  name: Local Management APIs activations installers API
  slug: open-spectro-cloud-installers-api
- collection_type: open
  name: Local Management APIs activations metrics API
  slug: open-spectro-cloud-metrics-api
- collection_type: open
  name: Local Management APIs activations notifications API
  slug: open-spectro-cloud-notifications-api
- collection_type: open
  name: Local Management APIs activations overlords API
  slug: open-spectro-cloud-overlords-api
- collection_type: open
  name: Local Management APIs activations packs API
  slug: open-spectro-cloud-packs-api
- collection_type: open
  name: Local Management APIs activations pcg API
  slug: open-spectro-cloud-pcg-api
- collection_type: open
  name: Local Management APIs activations permissions API
  slug: open-spectro-cloud-permissions-api
- collection_type: open
  name: Local Management APIs activations ping API
  slug: open-spectro-cloud-ping-api
- collection_type: open
  name: Local Management APIs activations plans API
  slug: open-spectro-cloud-plans-api
- collection_type: open
  name: Local Management APIs activations projects API
  slug: open-spectro-cloud-projects-api
- collection_type: open
  name: Local Management APIs activations registries API
  slug: open-spectro-cloud-registries-api
- collection_type: open
  name: Local Management APIs activations roles API
  slug: open-spectro-cloud-roles-api
- collection_type: open
  name: Local Management APIs activations services API
  slug: open-spectro-cloud-services-api
- collection_type: open
  name: Local Management APIs activations spcPolicies API
  slug: open-spectro-cloud-spcpolicies-api
- collection_type: open
  name: Local Management APIs activations spectroclusters API
  slug: open-spectro-cloud-spectroclusters-api
- collection_type: open
  name: Local Management APIs activations system API
  slug: open-spectro-cloud-system-api
- collection_type: open
  name: Local Management APIs activations teams API
  slug: open-spectro-cloud-teams-api
- collection_type: open
  name: Local Management APIs activations tenants API
  slug: open-spectro-cloud-tenants-api
- collection_type: open
  name: Local Management APIs activations tunnel API
  slug: open-spectro-cloud-tunnel-api
- collection_type: open
  name: Local Management APIs activations users API
  slug: open-spectro-cloud-users-api
- collection_type: open
  name: Local Management APIs activations workspaces API
  slug: open-spectro-cloud-workspaces-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spectrocloud.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/capabilities/spectro-cloud-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/spectro-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/agentic-access/spectro-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spectro-cloud-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://spectrocloud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spectrocloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spectrocloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spectrocloud.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spectrocloud.com/tutorials/getting-started
- group: operate
  title: ''
  type: Support
  url: https://spectrocloud.atlassian.net/servicedesk/customer/portal/6
- group: start
  title: ''
  type: Login
  url: https://console.spectrocloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spectrocloud.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spectrocloud.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.spectrocloud.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.spectrocloud.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spectrocloud
- group: auth
  href: https://artifacts.apis.io/spectro-cloud/authentication/spectro-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spectro-cloud-authentication.yml
- group: docs
  href: https://artifacts.apis.io/spectro-cloud/openapi/_original/spectro-cloud-palette-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/spectro-cloud-palette-openapi.json
- group: build
  href: https://artifacts.apis.io/spectro-cloud/packages/spectro-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/spectro-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/spectro-cloud/packages/spectro-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/spectro-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/spectro-cloud/cli/spectro-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/spectro-cloud-cli.yml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/mcp/spectro-cloud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spectro-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/llms/spectro-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spectro-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/overlays/spectro-cloud-palette-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spectro-cloud-palette-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spectro-cloud/well-known/spectro-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spectro-cloud-well-known.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/conformance/spectro-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spectro-cloud-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spectrocloud.com/security
- group: design
  href: https://artifacts.apis.io/spectro-cloud/errors/spectro-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spectro-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/lifecycle/spectro-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spectro-cloud-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.spectrocloud.com/release-notes/
- group: operate
  href: https://artifacts.apis.io/spectro-cloud/changelog/spectro-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spectro-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/conventions/spectro-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spectro-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/spectro-cloud/data-model/spectro-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spectro-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spectro-cloud/rate-limits/spectro-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spectro-cloud-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/spectro-cloud/security/spectro-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectro-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spectro-cloud/security/spectro-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spectro-cloud-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/spectro-cloud/terms/spectro-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spectro-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/privacy/spectro-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spectro-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/compliance/spectro-cloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spectro-cloud-compliance.yml
- group: other
  href: https://artifacts.apis.io/spectro-cloud/eligibility/spectro-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spectro-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spectro-cloud/ai-preferences/spectro-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spectro-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spectro-cloud/data-license/spectro-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spectro-cloud-data-license.yml
created: '2026-07-17'
description: Spectro Cloud provides Palette, an enterprise platform for managing the full lifecycle of Kubernetes clusters and cloud-native and AI infrastructure across data centers, public clouds, bare metal, and the edge. Palette uses declarative cluster profiles (packs, Helm charts, manifests) for repeatable deployments, unified VM, container, and AI-workload management, and granular governance across distributed and air-gapped environments. Palette VerteX adds FIPS 140 and FedRAMP posture for regulated and public-sector organizations. The Palette API is a large REST surface (1,200+ operations) covering clusters, cluster profiles, cloud accounts, projects, tenants, registries, and edge hosts, with Go/TypeScript SDKs, a Terraform provider, a Crossplane provider, and the Palette CLI for automation.
image: https://www.spectrocloud.com/favicon.ico
json_schemas:
- name: v1ActivationsSystemResponse
  property_count: 1
  slug: spectro-cloud-v1-activations-system-response
- name: v1ApiKeyActiveState
  property_count: 1
  slug: spectro-cloud-v1-api-key-active-state
- name: v1ApiKeyCreateResponse
  property_count: 2
  slug: spectro-cloud-v1-api-key-create-response
- name: v1ApiKeyEntity
  property_count: 2
  slug: spectro-cloud-v1-api-key-entity
- name: v1ApiKey
  property_count: 3
  slug: spectro-cloud-v1-api-key
- name: v1ApiKeyUpdate
  property_count: 2
  slug: spectro-cloud-v1-api-key-update
- name: v1ApiKeys
  property_count: 1
  slug: spectro-cloud-v1-api-keys
- name: v1AppDeploymentClusterGroupEntity
  property_count: 2
  slug: spectro-cloud-v1-app-deployment-cluster-group-entity
- name: v1AppDeploymentProfileVersions
  property_count: 3
  slug: spectro-cloud-v1-app-deployment-profile-versions
- name: v1AppDeployment
  property_count: 3
  slug: spectro-cloud-v1-app-deployment
- name: v1AppDeploymentVirtualClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-app-deployment-virtual-cluster-entity
- name: v1AppProfileCloneMetaInputEntity
  property_count: 3
  slug: spectro-cloud-v1-app-profile-clone-meta-input-entity
- name: v1AppProfileEntity
  property_count: 2
  slug: spectro-cloud-v1-app-profile-entity
- name: v1AppProfile
  property_count: 3
  slug: spectro-cloud-v1-app-profile
- name: v1AppTierEntity
  property_count: 10
  slug: spectro-cloud-v1-app-tier-entity
- name: v1AppTierUpdateEntity
  property_count: 7
  slug: spectro-cloud-v1-app-tier-update-entity
- name: v1AuditMsgUpdate
  property_count: 1
  slug: spectro-cloud-v1-audit-msg-update
- name: v1Audit
  property_count: 2
  slug: spectro-cloud-v1-audit
- name: v1AuditSysMsg
  property_count: 2
  slug: spectro-cloud-v1-audit-sys-msg
- name: v1Audits
  property_count: 2
  slug: spectro-cloud-v1-audits
- name: v1AuthLogin
  property_count: 3
  slug: spectro-cloud-v1-auth-login
- name: V1AwsAccountSts
  property_count: 3
  slug: spectro-cloud-v1-aws-account-sts
- name: v1AwsCloudAccount
  property_count: 9
  slug: spectro-cloud-v1-aws-cloud-account
- name: v1AwsCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-aws-cloud-config
- name: v1AwsS3BucketCredentials
  property_count: 4
  slug: spectro-cloud-v1-aws-s3-bucket-credentials
- name: v1AzureAccount
  property_count: 5
  slug: spectro-cloud-v1-azure-account
- name: v1AzureCloudAccount
  property_count: 7
  slug: spectro-cloud-v1-azure-cloud-account
- name: v1AzureCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-azure-cloud-config
- name: v1BasicOciRegistrySpec
  property_count: 9
  slug: spectro-cloud-v1-basic-oci-registry-spec
- name: v1Bond
  property_count: 16
  slug: spectro-cloud-v1-bond
- name: v1BridgeRequest
  property_count: 9
  slug: spectro-cloud-v1-bridge-request
- name: v1Bridge
  property_count: 11
  slug: spectro-cloud-v1-bridge
- name: v1Channel
  property_count: 8
  slug: spectro-cloud-v1-channel
- name: v1CloudStackAccount
  property_count: 5
  slug: spectro-cloud-v1-cloud-stack-account
- name: v1CloudStackCloudAccount
  property_count: 5
  slug: spectro-cloud-v1-cloud-stack-cloud-account
- name: v1CloudStackCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-cloud-stack-cloud-config
- name: v1ClusterGroupHostClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-group-host-cluster-entity
- name: v1ClusterGroup
  property_count: 3
  slug: spectro-cloud-v1-cluster-group
- name: v1ClusterGroupsDeveloperCreditUsage
  property_count: 2
  slug: spectro-cloud-v1-cluster-groups-developer-credit-usage
- name: v1ClusterPreference
  property_count: 4
  slug: spectro-cloud-v1-cluster-preference
- name: v1ClusterProfileCloneMetaInputEntity
  property_count: 3
  slug: spectro-cloud-v1-cluster-profile-clone-meta-input-entity
- name: v1ClusterProfileEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-entity
- name: v1ClusterProfileNotificationUpdateEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-notification-update-entity
- name: v1ClusterProfilePacksManifests
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-packs-manifests
- name: v1ClusterProfile
  property_count: 5
  slug: spectro-cloud-v1-cluster-profile
- name: v1ClusterProfileSummary
  property_count: 3
  slug: spectro-cloud-v1-cluster-profile-summary
- name: v1ClusterProfileUpdateEntity
  property_count: 2
  slug: spectro-cloud-v1-cluster-profile-update-entity
- name: v1ClusterRbac
  property_count: 3
  slug: spectro-cloud-v1-cluster-rbac
- name: v1ClusterReconcile
  property_count: 3
  slug: spectro-cloud-v1-cluster-reconcile
- name: v1ClusterTemplatePoliciesUpdateEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-policies-update-entity
- name: v1ClusterTemplateProfileVariablesResponse
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-profile-variables-response
- name: v1ClusterTemplateProfilesUpdateEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-profiles-update-entity
- name: v1ClusterTemplateProfilesVariablesBatchEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-profiles-variables-batch-entity
- name: v1ClusterTemplateVariablesUpdateEntity
  property_count: 1
  slug: spectro-cloud-v1-cluster-template-variables-update-entity
- name: v1CustomAccount
  property_count: 5
  slug: spectro-cloud-v1-custom-account
- name: v1.DataSinkCloudWatchConfig
  property_count: 2
  slug: spectro-cloud-v1-data-sink-cloud-watch-config
- name: v1EcrRegistrySpec
  property_count: 11
  slug: spectro-cloud-v1-ecr-registry-spec
- name: v1EdgeHostDevice
  property_count: 4
  slug: spectro-cloud-v1-edge-host-device
- name: v1EdgeHostDevices
  property_count: 2
  slug: spectro-cloud-v1-edge-host-devices
- name: v1EdgeHostHealth
  property_count: 3
  slug: spectro-cloud-v1-edge-host-health
- name: v1EdgeNativeMachinePoolConfig
  property_count: 16
  slug: spectro-cloud-v1-edge-native-machine-pool-config
- name: v1EdgeToken
  property_count: 3
  slug: spectro-cloud-v1-edge-token
- name: v1Event
  property_count: 7
  slug: spectro-cloud-v1-event
- name: v1FeatureUpdate
  property_count: 2
  slug: spectro-cloud-v1-feature-update
- name: v1Features
  property_count: 1
  slug: spectro-cloud-v1-features
- name: v1FiltersMetadata
  property_count: 1
  slug: spectro-cloud-v1-filters-metadata
- name: v1FiltersSummary
  property_count: 2
  slug: spectro-cloud-v1-filters-summary
- name: v1GcpAccountEntity
  property_count: 5
  slug: spectro-cloud-v1-gcp-account-entity
- name: v1GcpAccount
  property_count: 5
  slug: spectro-cloud-v1-gcp-account
- name: v1GrpcConfiguration
  property_count: 2
  slug: spectro-cloud-v1-grpc-configuration
- name: v1HealthPing
  property_count: 1
  slug: spectro-cloud-v1-health-ping
- name: v1HelmRegistrySpec
  property_count: 6
  slug: spectro-cloud-v1-helm-registry-spec
- name: v1IdentityProviders
  property_count: 0
  slug: spectro-cloud-v1-identity-providers
- name: v1LoginBannerSettings
  property_count: 3
  slug: spectro-cloud-v1-login-banner-settings
- name: v1LoginResponse
  property_count: 8
  slug: spectro-cloud-v1-login-response
- name: v1MaasCloudAccount
  property_count: 3
  slug: spectro-cloud-v1-maas-cloud-account
- name: v1MaasCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-maas-cloud-config
- name: v1ManifestRefUpdateEntity
  property_count: 3
  slug: spectro-cloud-v1-manifest-ref-update-entity
- name: v1MarketplaceRegisterEntity
  property_count: 6
  slug: spectro-cloud-v1-marketplace-register-entity
- name: v1MetricTimeSeriesList
  property_count: 1
  slug: spectro-cloud-v1-metric-time-series-list
- name: v1MetricTimeSeries
  property_count: 1
  slug: spectro-cloud-v1-metric-time-series
- name: v1MfaCredentialCreationRequest
  property_count: 8
  slug: spectro-cloud-v1-mfa-credential-creation-request
- name: v1NotificationEvent
  property_count: 5
  slug: spectro-cloud-v1-notification-event
- name: v1Notifications
  property_count: 2
  slug: spectro-cloud-v1-notifications
- name: v1ObjectMeta
  property_count: 7
  slug: spectro-cloud-v1-object-meta
- name: v1OciImageRegistry
  property_count: 8
  slug: spectro-cloud-v1-oci-image-registry
- name: v1Organizations
  property_count: 1
  slug: spectro-cloud-v1-organizations
- name: v1OverlordCloudStackCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-overlord-cloud-stack-cloud-config
- name: v1OverlordMaasCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-overlord-maas-cloud-config
- name: v1OverlordVsphereCloudConfig
  property_count: 4
  slug: spectro-cloud-v1-overlord-vsphere-cloud-config
- name: v1PackMetadataList
  property_count: 2
  slug: spectro-cloud-v1-pack-metadata-list
- name: v1PackReadme
  property_count: 1
  slug: spectro-cloud-v1-pack-readme
- name: v1PackRegistrySpec
  property_count: 6
  slug: spectro-cloud-v1-pack-registry-spec
- name: v1PackSummaries
  property_count: 2
  slug: spectro-cloud-v1-pack-summaries
- name: v1PackTagEntity
  property_count: 10
  slug: spectro-cloud-v1-pack-tag-entity
- name: v1PacksFilterSpec
  property_count: 2
  slug: spectro-cloud-v1-packs-filter-spec
- name: v1PairingCode
  property_count: 1
  slug: spectro-cloud-v1-pairing-code
- name: v1PasswordResetRequest
  property_count: 2
  slug: spectro-cloud-v1-password-reset-request
- name: v1PcgSelfHostedParams
  property_count: 2
  slug: spectro-cloud-v1-pcg-self-hosted-params
- name: v1PcgServiceKubectlCommands
  property_count: 2
  slug: spectro-cloud-v1-pcg-service-kubectl-commands
- name: v1Permissions
  property_count: 0
  slug: spectro-cloud-v1-permissions
- name: v1Ping
  property_count: 1
  slug: spectro-cloud-v1-ping
- name: v1PlanAddFreeCreditUpdate
  property_count: 1
  slug: spectro-cloud-v1-plan-add-free-credit-update
- name: v1PlanChangeUpdate
  property_count: 6
  slug: spectro-cloud-v1-plan-change-update
- name: v1PlanExpiry
  property_count: 1
  slug: spectro-cloud-v1-plan-expiry
- name: v1PlanLimitUpdate
  property_count: 1
  slug: spectro-cloud-v1-plan-limit-update
- name: v1Plan
  property_count: 3
  slug: spectro-cloud-v1-plan
- name: v1Plans
  property_count: 2
  slug: spectro-cloud-v1-plans
- name: v1ProjectActiveResources
  property_count: 3
  slug: spectro-cloud-v1-project-active-resources
- name: v1ProjectCleanup
  property_count: 2
  slug: spectro-cloud-v1-project-cleanup
- name: v1Project
  property_count: 3
  slug: spectro-cloud-v1-project
- name: v1Projects
  property_count: 2
  slug: spectro-cloud-v1-projects
- name: v1RateConfig
  property_count: 10
  slug: spectro-cloud-v1-rate-config
- name: v1RegistrySyncStatus
  property_count: 6
  slug: spectro-cloud-v1-registry-sync-status
- name: v1ResourceRolesUpdateEntity
  property_count: 3
  slug: spectro-cloud-v1-resource-roles-update-entity
- name: v1ResourcesConsumption
  property_count: 4
  slug: spectro-cloud-v1-resources-consumption
- name: v1RoleClone
  property_count: 1
  slug: spectro-cloud-v1-role-clone
- name: v1Role
  property_count: 3
  slug: spectro-cloud-v1-role
- name: v1Roles
  property_count: 2
  slug: spectro-cloud-v1-roles
- name: v1ServiceManifest
  property_count: 4
  slug: spectro-cloud-v1-service-manifest
- name: v1ServiceVersion
  property_count: 4
  slug: spectro-cloud-v1-service-version
- name: v1SpcPolicyEntity
  property_count: 2
  slug: spectro-cloud-v1-spc-policy-entity
- name: v1SpcPolicyTags
  property_count: 1
  slug: spectro-cloud-v1-spc-policy-tags
- name: v1SpectroAwsClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-aws-cluster-entity
- name: v1SpectroClusterProfilesResolvedValues
  property_count: 1
  slug: spectro-cloud-v1-spectro-cluster-profiles-resolved-values
- name: v1SpectroClusterProfiles
  property_count: 2
  slug: spectro-cloud-v1-spectro-cluster-profiles
- name: v1SpectroClusterUidSummary
  property_count: 3
  slug: spectro-cloud-v1-spectro-cluster-uid-summary
- name: v1SpectroCustomClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-custom-cluster-entity
- name: v1SpectroEksClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-eks-cluster-entity
- name: v1SpectroInstallerInputEntity
  property_count: 1
  slug: spectro-cloud-v1-spectro-installer-input-entity
- name: v1SpectroMaasClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-maas-cluster-entity
- name: v1SpectroTunnelConfig
  property_count: 2
  slug: spectro-cloud-v1-spectro-tunnel-config
- name: v1SpectroVsphereClusterEntity
  property_count: 2
  slug: spectro-cloud-v1-spectro-vsphere-cluster-entity
- name: v1SplunkSinkSpec
  property_count: 5
  slug: spectro-cloud-v1-splunk-sink-spec
- name: v1SsoLogins
  property_count: 0
  slug: spectro-cloud-v1-sso-logins
- name: v1SystemActivationResponse
  property_count: 3
  slug: spectro-cloud-v1-system-activation-response
- name: v1SystemOidcClientSpec
  property_count: 8
  slug: spectro-cloud-v1-system-oidc-client-spec
- name: v1SystemPasswordPolicySpec
  property_count: 13
  slug: spectro-cloud-v1-system-password-policy-spec
- name: v1SystemResourceLimits
  property_count: 1
  slug: spectro-cloud-v1-system-resource-limits
- name: v1TagFilter
  property_count: 2
  slug: spectro-cloud-v1-tag-filter
- name: v1TagFilterSummary
  property_count: 2
  slug: spectro-cloud-v1-tag-filter-summary
- name: v1Team
  property_count: 3
  slug: spectro-cloud-v1-team
- name: v1Teams
  property_count: 2
  slug: spectro-cloud-v1-teams
- name: v1TeamsSummaryList
  property_count: 1
  slug: spectro-cloud-v1-teams-summary-list
- name: v1TeamsSummary
  property_count: 2
  slug: spectro-cloud-v1-teams-summary
- name: v1TeamsSummarySpec
  property_count: 2
  slug: spectro-cloud-v1-teams-summary-spec
- name: v1TenantOidcClientSpec
  property_count: 13
  slug: spectro-cloud-v1-tenant-oidc-client-spec
- name: v1TenantSamlRequestSpec
  property_count: 8
  slug: spectro-cloud-v1-tenant-saml-request-spec
- name: v1TenantSamlSpec
  property_count: 15
  slug: spectro-cloud-v1-tenant-saml-spec
- name: v1TunnelConfiguration
  property_count: 2
  slug: spectro-cloud-v1-tunnel-configuration
- name: v1Uid
  property_count: 1
  slug: spectro-cloud-v1-uid
- name: v1UserKubectlSession
  property_count: 12
  slug: spectro-cloud-v1-user-kubectl-session
- name: v1UserSpec
  property_count: 3
  slug: spectro-cloud-v1-user-spec
- name: v1UserToken
  property_count: 2
  slug: spectro-cloud-v1-user-token
- name: v1UsersSummary
  property_count: 2
  slug: spectro-cloud-v1-users-summary
- name: v1VirtualCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-virtual-cloud-config
- name: v1VLAN
  property_count: 13
  slug: spectro-cloud-v1-vlan
- name: v1VLANRequest
  property_count: 9
  slug: spectro-cloud-v1-vlanrequest
- name: v1VsphereAccount
  property_count: 5
  slug: spectro-cloud-v1-vsphere-account
- name: v1VsphereCloudConfig
  property_count: 5
  slug: spectro-cloud-v1-vsphere-cloud-config
- name: v1WorkspaceBackupConfigEntity
  property_count: 3
  slug: spectro-cloud-v1-workspace-backup-config-entity
- name: v1WorkspaceClusterNamespacesEntity
  property_count: 3
  slug: spectro-cloud-v1-workspace-cluster-namespaces-entity
- name: v1WorkspaceClustersWorkloadDaemonSets
  property_count: 2
  slug: spectro-cloud-v1-workspace-clusters-workload-daemon-sets
- name: v1WorkspaceClustersWorkloadRoleBindings
  property_count: 2
  slug: spectro-cloud-v1-workspace-clusters-workload-role-bindings
- name: v1WorkspaceClustersWorkloadStatefulSets
  property_count: 2
  slug: spectro-cloud-v1-workspace-clusters-workload-stateful-sets
- name: v1WorkspaceResourceAllocationsEntity
  property_count: 3
  slug: spectro-cloud-v1-workspace-resource-allocations-entity
- name: v1WorkspaceRestoreConfigEntity
  property_count: 2
  slug: spectro-cloud-v1-workspace-restore-config-entity
jsonld:
- class_count: 120
  name: Spectro Cloud Context
  property_count: 140
  slug: spectro-cloud-context
layout: provider
modified: '2026-10-06'
name: Spectro Cloud
nav: Providers
network: true
overview: 'Spectro Cloud publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Activations API, App Profiles API, Audits API, and 39 more. Tagged areas include Company, Infrastructure, Kubernetes, Cloud-Native, and Cluster Management.


  The Spectro Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spectro Cloud''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 35 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 1
  name: Spectro Cloud Rate Limits
  slug: spectro-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Spectro Cloud API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 4
  slug: spectro-cloud-rules
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 58.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.83
  coverage:
    artifact_dirs: 42
    catalog_earned: 63.5
    catalog_earned_first_party: 8.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 73.2
    discoverability: 78.6
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 95.2
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 88.9
screenshot: https://apis.io/screenshots/spectro-cloud/spectro-cloud-2026-08-17T082021.png
security:
- kind: authentication
  name: Spectro Cloud Authentication
  slug: spectro-cloud-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Spectro Cloud Domain Security
  slug: spectro-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Spectro Cloud Trust Center
  slug: spectro-cloud-trust-center
  summary_line: FedRAMP
skill_count: 3
skills:
- name: authenticate-and-inspect-clusters
  slug: spectro-cloud-authenticate-and-inspect-clusters
- name: create-and-publish-cluster-profile
  slug: spectro-cloud-create-and-publish-cluster-profile
- name: manage-projects
  slug: spectro-cloud-manage-projects
slug: spectro-cloud
tags:
- Company
- Infrastructure
- Kubernetes
- Cloud-Native
- Cluster Management
- Edge Computing
- Multi-Cloud
- DevOps
- AI Infrastructure
website: https://spectrocloud.com/
---
