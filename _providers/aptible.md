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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: Aptible Agentic Access
  operation_count: 225
  slug: aptible-agentic-access
  summary_line: 225 operations · 77 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Aptible authentication and identity service at auth.aptible.com. A HAL+JSON API exposing organizations, sessions, tokens, OAuth clients, users, U2F trusted facets and SSH key pre-authorizations, p
  name: Aptible Auth API
  slug: auth
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Accounts API from Aptible — 4 operation(s) for accounts.
  name: Aptible Accounts API
  slug: aptible-accounts-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The actions API from Aptible — 2 operation(s) for actions.
  name: Aptible Actions API
  slug: aptible-actions-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Apps API from Aptible — 5 operation(s) for apps.
  name: Aptible Apps API
  slug: aptible-apps-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The assets API from Aptible — 2 operation(s) for assets.
  name: Aptible Assets API
  slug: aptible-assets-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The BackupRetentionPolicies API from Aptible — 2 operation(s) for backupretentionpolicies.
  name: Aptible Backup Retention Policies API
  slug: aptible-backupretentionpolicies-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Backups API from Aptible — 5 operation(s) for backups.
  name: Aptible Backups API
  slug: aptible-backups-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Certificates API from Aptible — 2 operation(s) for certificates.
  name: Aptible Certificates API
  slug: aptible-certificates-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Claims API from Aptible — 3 operation(s) for claims.
  name: Aptible Claims API
  slug: aptible-claims-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The CodeScanResults API from Aptible — 2 operation(s) for codescanresults.
  name: Aptible Code Scan Results API
  slug: aptible-codescanresults-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Configurations API from Aptible — 3 operation(s) for configurations.
  name: Aptible Configurations API
  slug: aptible-configurations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The connections API from Aptible — 2 operation(s) for connections.
  name: Aptible Connections API
  slug: aptible-connections-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Containers API from Aptible — 4 operation(s) for containers.
  name: Aptible Containers API
  slug: aptible-containers-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Databases API from Aptible — 5 operation(s) for databases.
  name: Aptible Databases API
  slug: aptible-databases-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Deployments API from Aptible — 3 operation(s) for deployments.
  name: Aptible Deployments API
  slug: aptible-deployments-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The DiskAttachments API from Aptible — 5 operation(s) for diskattachments.
  name: Aptible Disk Attachments API
  slug: aptible-diskattachments-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Disks API from Aptible — 2 operation(s) for disks.
  name: Aptible Disks API
  slug: aptible-disks-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The environments API from Aptible — 5 operation(s) for environments.
  name: Aptible Environments API
  slug: aptible-environments-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The EphemeralContainers API from Aptible — 3 operation(s) for ephemeralcontainers.
  name: Aptible Ephemeral Containers API
  slug: aptible-ephemeralcontainers-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The EphemeralSessions API from Aptible — 3 operation(s) for ephemeralsessions.
  name: Aptible Ephemeral Sessions API
  slug: aptible-ephemeralsessions-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Images API from Aptible — 4 operation(s) for images.
  name: Aptible Images API
  slug: aptible-images-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The IntrusionDetectionReports API from Aptible — 4 operation(s) for intrusiondetectionreports.
  name: Aptible Intrusion Detection Reports API
  slug: aptible-intrusiondetectionreports-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The LlmGatewayConfigurations API from Aptible — 2 operation(s) for llmgatewayconfigurations.
  name: Aptible Llm Gateway Configurations API
  slug: aptible-llmgatewayconfigurations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The LlmKeys API from Aptible — 5 operation(s) for llmkeys.
  name: Aptible Llm Keys API
  slug: aptible-llmkeys-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The LlmPolicies API from Aptible — 5 operation(s) for llmpolicies.
  name: Aptible Llm Policies API
  slug: aptible-llmpolicies-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The LogDrains API from Aptible — 2 operation(s) for logdrains.
  name: Aptible Log Drains API
  slug: aptible-logdrains-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Maintenances API from Aptible — 2 operation(s) for maintenances.
  name: Aptible Maintenances API
  slug: aptible-maintenances-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The MetricDrains API from Aptible — 2 operation(s) for metricdrains.
  name: Aptible Metric Drains API
  slug: aptible-metricdrains-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The operations API from Aptible — 18 operation(s) for operations.
  name: Aptible Operations API
  slug: aptible-operations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The organizations API from Aptible — 4 operation(s) for organizations.
  name: Aptible Organizations API
  slug: aptible-organizations-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Permissions API from Aptible — 3 operation(s) for permissions.
  name: Aptible Permissions API
  slug: aptible-permissions-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The PersistentDisks API from Aptible — 2 operation(s) for persistentdisks.
  name: Aptible Persistent Disks API
  slug: aptible-persistentdisks-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Plans API from Aptible — 2 operation(s) for plans.
  name: Aptible Plans API
  slug: aptible-plans-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Releases API from Aptible — 2 operation(s) for releases.
  name: Aptible Releases API
  slug: aptible-releases-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Root API from Aptible — 1 operation(s) for root.
  name: Aptible Root API
  slug: aptible-root-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Services API from Aptible — 3 operation(s) for services.
  name: Aptible Services API
  slug: aptible-services-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The ServiceSizingPolicies API from Aptible — 4 operation(s) for servicesizingpolicies.
  name: Aptible Service Sizing Policies API
  slug: aptible-servicesizingpolicies-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Settings API from Aptible — 5 operation(s) for settings.
  name: Aptible Settings API
  slug: aptible-settings-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Sources API from Aptible — 4 operation(s) for sources.
  name: Aptible Sources API
  slug: aptible-sources-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The SshPortalConnections API from Aptible — 2 operation(s) for sshportalconnections.
  name: Aptible Ssh Portal Connections API
  slug: aptible-sshportalconnections-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Stacks API from Aptible — 2 operation(s) for stacks.
  name: Aptible Stacks API
  slug: aptible-stacks-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The System API from Aptible — 1 operation(s) for system.
  name: Aptible System API
  slug: aptible-system-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Tool API from Aptible — 1 operation(s) for tool.
  name: Aptible Tool API
  slug: aptible-tool-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Tools API from Aptible — 1 operation(s) for tools.
  name: Aptible Tools API
  slug: aptible-tools-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The utilities API from Aptible — 2 operation(s) for utilities.
  name: Aptible Utilities API
  slug: aptible-utilities-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The Vhosts API from Aptible — 5 operation(s) for vhosts.
  name: Aptible Vhosts API
  slug: aptible-vhosts-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The VpcPeers API from Aptible — 2 operation(s) for vpcpeers.
  name: Aptible Vpc Peers API
  slug: aptible-vpcpeers-api
- baseURL: https://api.aptible.com
  baseurl_source: declared
  description: The worker API from Aptible — 1 operation(s) for worker.
  name: Aptible Worker API
  slug: aptible-worker-api
- baseURL: https://auth.aptible.com
  baseurl_source: declared
  description: The Activity Reports API from Aptible — 3 operation(s) for activity reports.
  name: Aptible Activity Reports API
  slug: aptible-activity-reports-api
- baseURL: https://auth.aptible.com
  baseurl_source: declared
  description: The Database Credentials API from Aptible — 2 operation(s) for database credentials.
  name: Aptible Database Credentials API
  slug: aptible-database-credentials-api
- baseURL: https://auth.aptible.com
  baseurl_source: declared
  description: The Vpn Tunnels API from Aptible — 2 operation(s) for vpn tunnels.
  name: Aptible Vpn Tunnels API
  slug: aptible-vpn-tunnels-api
artifact_total: 117
collections:
- collection_type: open
  name: Aptible API v1 Accounts API
  slug: open-aptible-accounts-api
- collection_type: open
  name: Cloud Actions API
  slug: open-aptible-actions-api
- collection_type: open
  name: Aptible API v1 Activity Reports API
  slug: open-aptible-activityreports-api
- collection_type: open
  name: Aptible API v1 Apps API
  slug: open-aptible-apps-api
- collection_type: open
  name: Cloud Assets API
  slug: open-aptible-assets-api
- collection_type: open
  name: Aptible API v1 Backup Retention Policies API
  slug: open-aptible-backupretentionpolicies-api
- collection_type: open
  name: Aptible API v1 Backups API
  slug: open-aptible-backups-api
- collection_type: open
  name: Aptible API v1 Certificates API
  slug: open-aptible-certificates-api
- collection_type: open
  name: Aptible API v1 Claims API
  slug: open-aptible-claims-api
- collection_type: open
  name: Aptible API v1 Code Scan Results API
  slug: open-aptible-codescanresults-api
- collection_type: open
  name: Aptible API v1 Configurations API
  slug: open-aptible-configurations-api
- collection_type: open
  name: Cloud Connections API
  slug: open-aptible-connections-api
- collection_type: open
  name: Aptible API v1 Containers API
  slug: open-aptible-containers-api
- collection_type: open
  name: Aptible API v1 Database Credentials API
  slug: open-aptible-databasecredentials-api
- collection_type: open
  name: Aptible API v1 Databases API
  slug: open-aptible-databases-api
- collection_type: open
  name: Aptible API v1 Deployments API
  slug: open-aptible-deployments-api
- collection_type: open
  name: Aptible API v1 Disk Attachments API
  slug: open-aptible-diskattachments-api
- collection_type: open
  name: Aptible API v1 Disks API
  slug: open-aptible-disks-api
- collection_type: open
  name: Cloud Environments API
  slug: open-aptible-environments-api
- collection_type: open
  name: Aptible API v1 Ephemeral Containers API
  slug: open-aptible-ephemeralcontainers-api
- collection_type: open
  name: Aptible API v1 Ephemeral Sessions API
  slug: open-aptible-ephemeralsessions-api
- collection_type: open
  name: Aptible API v1 Images API
  slug: open-aptible-images-api
- collection_type: open
  name: Aptible API v1 Intrusion Detection Reports API
  slug: open-aptible-intrusiondetectionreports-api
- collection_type: open
  name: Aptible API v1 Llm Gateway Configurations API
  slug: open-aptible-llmgatewayconfigurations-api
- collection_type: open
  name: Aptible API v1 Llm Keys API
  slug: open-aptible-llmkeys-api
- collection_type: open
  name: Aptible API v1 Llm Policies API
  slug: open-aptible-llmpolicies-api
- collection_type: open
  name: Aptible API v1 Log Drains API
  slug: open-aptible-logdrains-api
- collection_type: open
  name: Aptible API v1 Maintenances API
  slug: open-aptible-maintenances-api
- collection_type: open
  name: Aptible API v1 Metric Drains API
  slug: open-aptible-metricdrains-api
- collection_type: open
  name: Aptible Operations API
  slug: open-aptible-operations-api
- collection_type: open
  name: Cloud Organizations API
  slug: open-aptible-organizations-api
- collection_type: open
  name: Aptible API v1 Permissions API
  slug: open-aptible-permissions-api
- collection_type: open
  name: Aptible API v1 Persistent Disks API
  slug: open-aptible-persistentdisks-api
- collection_type: open
  name: Aptible API v1 Plans API
  slug: open-aptible-plans-api
- collection_type: open
  name: Aptible API v1 Releases API
  slug: open-aptible-releases-api
- collection_type: open
  name: Aptible API v1 Root API
  slug: open-aptible-root-api
- collection_type: open
  name: Aptible API v1 Services API
  slug: open-aptible-services-api
- collection_type: open
  name: Aptible API v1 Service Sizing Policies API
  slug: open-aptible-servicesizingpolicies-api
- collection_type: open
  name: Aptible API v1 Settings API
  slug: open-aptible-settings-api
- collection_type: open
  name: Aptible API v1 Sources API
  slug: open-aptible-sources-api
- collection_type: open
  name: Aptible API v1 Ssh Portal Connections API
  slug: open-aptible-sshportalconnections-api
- collection_type: open
  name: Aptible API v1 Stacks API
  slug: open-aptible-stacks-api
- collection_type: open
  name: Cloud System API
  slug: open-aptible-system-api
- collection_type: open
  name: Tool API
  slug: open-aptible-tool-api
- collection_type: open
  name: Tool Tools API
  slug: open-aptible-tools-api
- collection_type: open
  name: Cloud Utilities API
  slug: open-aptible-utilities-api
- collection_type: open
  name: Aptible API v1 Vhosts API
  slug: open-aptible-vhosts-api
- collection_type: open
  name: Aptible API v1 Vpc Peers API
  slug: open-aptible-vpcpeers-api
- collection_type: open
  name: Aptible API v1 Vpn Tunnels API
  slug: open-aptible-vpntunnels-api
- collection_type: open
  name: Cloud Worker API
  slug: open-aptible-worker-api
common:
- group: operate
  href: https://artifacts.apis.io/aptible/rate-limits/aptible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aptible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aptible/plans/aptible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aptible-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aptible/capabilities/aptible-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/aptible-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aptible/overlays/aptible-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aptible-cloud-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aptible/cloud-api-clients/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aptible/cloud-api-clients/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/aptible/cloud-api-clients/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/aptible/agentic-access/aptible-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aptible-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aptible/security/aptible-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aptible-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aptible/security/aptible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aptible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aptible/authentication/aptible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aptible-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.aptible.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aptible.com/docs/getting-started/home
- group: docs
  title: ''
  type: Documentation
  url: https://www.aptible.com/docs/getting-started/home
- group: docs
  title: ''
  type: APIReference
  url: https://www.aptible.com/docs/reference/aptible-cli/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aptible.com/docs/getting-started/deploy-starter-template/overview
- group: operate
  title: ''
  type: Support
  url: https://app.aptible.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.aptible.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aptible
- group: operate
  title: ''
  type: Roadmap
  url: https://portal.productboard.com/aptible/2-aptible-roadmap-portal/tabs/10-in-progress
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aptible.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.aptible.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.aptible.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aptible.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aptible.com/legal/privacy-statement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aptible.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.aptible.com/docs/core-concepts/security-compliance/overview
- group: auth
  title: ''
  type: Security
  url: https://www.aptible.com/legal/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/aptible/security/aptible-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aptible-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.aptible.com/changelog
- group: operate
  href: https://artifacts.apis.io/aptible/changelog/aptible-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aptible-changelog.yml
- group: operate
  title: ''
  type: SLA
  url: https://www.aptible.com/legal/service-level-agreement
- group: build
  href: https://artifacts.apis.io/aptible/packages/aptible-packages.yml
  title: ''
  type: Packages
  url: packages/aptible-packages.yml
- group: build
  href: https://artifacts.apis.io/aptible/packages/aptible-packages.yml
  title: ''
  type: SDKs
  url: packages/aptible-packages.yml
- group: build
  href: https://artifacts.apis.io/aptible/cli/aptible-cli.yml
  title: ''
  type: CLI
  url: cli/aptible-cli.yml
- group: agent
  href: https://artifacts.apis.io/aptible/mcp/aptible-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aptible-mcp.yml
- group: build
  href: https://artifacts.apis.io/aptible/mcp/aptible-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aptible-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aptible/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aptible/llms/aptible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aptible-llms.txt
- group: design
  href: https://artifacts.apis.io/aptible/conventions/aptible-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aptible-conventions.yml
- group: design
  href: https://artifacts.apis.io/aptible/errors/aptible-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aptible-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aptible/lifecycle/aptible-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aptible-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aptible/conformance/aptible-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aptible-conformance.yml
- group: design
  href: https://artifacts.apis.io/aptible/data-model/aptible-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aptible-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/aptible/terms/aptible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aptible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aptible/privacy/aptible-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aptible-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aptible/compliance/aptible-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aptible-compliance.yml
- group: other
  href: https://artifacts.apis.io/aptible/eligibility/aptible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aptible-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aptible/ai-preferences/aptible-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aptible-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aptible/data-license/aptible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aptible-data-license.yml
created: '2026-08-06'
description: Aptible is a Platform as a Service (PaaS) built for teams that have to prove security and compliance, not just ship. It deploys web apps, managed databases (PostgreSQL, MySQL, Redis, Elasticsearch, InfluxDB, RabbitMQ, SFTP) and AI workloads onto isolated, dedicated AWS infrastructure with encryption, host hardening, DDoS protection, managed host intrusion detection and vulnerability scanning enforced by default. Aptible ships HIPAA Business Associate Agreements, HITRUST R2 inheritance, SOC 2, PCI DSS and PIPEDA support alongside a Security & Compliance Dashboard, and more recently an LLM Gateway (400+ models behind one compliant API, with audit logging, spend limits and model access policies) and an MCP Gateway that governs how teams and agents reach MCP servers. The platform is driven by a public HAL+JSON REST API at api.aptible.com, an auth service at auth.aptible.com, a Ruby CLI, a Terraform provider, and generated Go/Ruby/Python client libraries.
finops:
- has_sources: true
  method: derived
  name: Aptible Finops
  primary_unit: gb ram/hour
  service_category: ''
  slug: aptible-finops
  template: false
image: https://framerusercontent.com/assets/sM8ECTApfoCzQMGmPJrKL9qxMFo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-gateway.aptible.com; 38 tools listed.
  name: Aptible MCP Server
  slug: aptible-mcp-yml
modified: '2026-08-06'
name: Aptible
nav: Providers
network: true
overview: 'Aptible publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Accounts API, Actions API, Apps API, and 48 more. Tagged areas include Company, Platform-as-a-Service, Cloud Infrastructure, Deployment, and Managed Database.


  The Aptible catalog on APIs.io includes 1 Spectral governance ruleset.


  Aptible''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Aptible Plans Pricing
  plan_count: 10
  slug: aptible-plans-pricing
- name: Aptible Price Estimates
  plan_count: 0
  slug: aptible-price-estimates
random_paper: 9
rate_limits:
- limit_count: 0
  name: Aptible Rate Limits
  slug: aptible-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Aptible API Rules
  rule_count: 60
  severity_counts:
    error: 35
    hint: 0
    info: 12
    warn: 13
  slug: aptible-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: base
      contribution: -3.61
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.0
  coverage:
    artifact_dirs: 41
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 68.5
    discoverability: 78.6
    operational_transparency: 52.4
  open_source:
    applies: true
    score: 25.0
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/aptible/aptible-2026-08-07T161518.png
security:
- kind: authentication
  name: Aptible Authentication
  slug: aptible-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Aptible Domain Security
  slug: aptible-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aptible Vulnerability Disclosure
  slug: aptible-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aptible Trust Center
  slug: aptible-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 5
skills:
- name: Deploy an app on Aptible
  slug: aptible-deploy-an-app
- name: Govern the Aptible LLM Gateway
  slug: aptible-govern-the-llm-gateway
- name: Provision and connect to an Aptible database
  slug: aptible-provision-a-database
- name: Pull Aptible compliance evidence
  slug: aptible-pull-compliance-evidence
- name: Scale an Aptible service and watch the operation
  slug: aptible-scale-and-observe-a-service
slug: aptible
tags:
- Company
- Platform-as-a-Service
- Cloud Infrastructure
- Deployment
- Managed Database
- Security
- Compliance
- HIPAA
- DevOps
- AI Gateway
- MCP
website: https://www.aptible.com/
---
