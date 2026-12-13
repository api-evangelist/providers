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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 89
  human_in_the_loop: 7
  name: Azure Automation Agentic Access
  operation_count: 178
  slug: microsoft-azure-automation-agentic-access
  summary_line: 178 operations · 89 acting · 7 human-in-the-loop
api_count: 2
apis:
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: Operations operations
  name: Azure Automation Operations API
  slug: microsoft-azure-automation-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Activity API from Azure Automation — 2 operation(s) for activity.
  name: Azure Automation Activity API
  slug: microsoft-azure-automation-activity-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AgentRegistrationInformation API from Azure Automation — 2 operation(s) for agentregistrationinformation.
  name: Azure Automation Agent Registration Information API
  slug: microsoft-azure-automation-agentregistrationinformation-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AutomationAccount API from Azure Automation — 3 operation(s) for automationaccount.
  name: Azure Automation Automation Account API
  slug: microsoft-azure-automation-automationaccount-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Certificate API from Azure Automation — 2 operation(s) for certificate.
  name: Azure Automation Certificate API
  slug: microsoft-azure-automation-certificate-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Connection API from Azure Automation — 2 operation(s) for connection.
  name: Azure Automation Connection API
  slug: microsoft-azure-automation-connection-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectionType API from Azure Automation — 2 operation(s) for connectiontype.
  name: Azure Automation Connection Type API
  slug: microsoft-azure-automation-connectiontype-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Credential API from Azure Automation — 2 operation(s) for credential.
  name: Azure Automation Credential API
  slug: microsoft-azure-automation-credential-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DeletedAutomationAccounts API from Azure Automation — 1 operation(s) for deletedautomationaccounts.
  name: Azure Automation Deleted Automation Accounts API
  slug: microsoft-azure-automation-deletedautomationaccounts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscConfiguration API from Azure Automation — 3 operation(s) for dscconfiguration.
  name: Azure Automation Dsc Configuration API
  slug: microsoft-azure-automation-dscconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscNode API from Azure Automation — 2 operation(s) for dscnode.
  name: Azure Automation Dsc Node API
  slug: microsoft-azure-automation-dscnode-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscNodeConfiguration API from Azure Automation — 2 operation(s) for dscnodeconfiguration.
  name: Azure Automation Dsc Node Configuration API
  slug: microsoft-azure-automation-dscnodeconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HybridRunbookWorker API from Azure Automation — 3 operation(s) for hybridrunbookworker.
  name: Azure Automation Hybrid Runbook Worker API
  slug: microsoft-azure-automation-hybridrunbookworker-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HybridRunbookWorkerGroup API from Azure Automation — 2 operation(s) for hybridrunbookworkergroup.
  name: Azure Automation Hybrid Runbook Worker Group API
  slug: microsoft-azure-automation-hybridrunbookworkergroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Job API from Azure Automation — 7 operation(s) for job.
  name: Azure Automation Job API
  slug: microsoft-azure-automation-job-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobSchedule API from Azure Automation — 2 operation(s) for jobschedule.
  name: Azure Automation Job Schedule API
  slug: microsoft-azure-automation-jobschedule-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobStream API from Azure Automation — 2 operation(s) for jobstream.
  name: Azure Automation Job Stream API
  slug: microsoft-azure-automation-jobstream-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LinkedWorkspace API from Azure Automation — 1 operation(s) for linkedworkspace.
  name: Azure Automation Linked Workspace API
  slug: microsoft-azure-automation-linkedworkspace-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ListAllHybridRunbookWorkerGroupInAutomationAccount API from Azure Automation — 1 operation(s) for listallhybridrunbookworkergroupinautomationaccount.
  name: Azure Automation List All Hybrid Runbook Worker Group In Automation Account API
  slug: microsoft-azure-automation-listallhybridrunbookworkergroupinautomationaccount-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ListDeletedRunbooks API from Azure Automation — 1 operation(s) for listdeletedrunbooks.
  name: Azure Automation List Deleted Runbooks API
  slug: microsoft-azure-automation-listdeletedrunbooks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ListKeys API from Azure Automation — 1 operation(s) for listkeys.
  name: Azure Automation List Keys API
  slug: microsoft-azure-automation-listkeys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Module API from Azure Automation — 2 operation(s) for module.
  name: Azure Automation Module API
  slug: microsoft-azure-automation-module-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NodeCountInformation API from Azure Automation — 1 operation(s) for nodecountinformation.
  name: Azure Automation Node Count Information API
  slug: microsoft-azure-automation-nodecountinformation-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NodeReports API from Azure Automation — 3 operation(s) for nodereports.
  name: Azure Automation Node Reports API
  slug: microsoft-azure-automation-nodereports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ObjectDataTypes API from Azure Automation — 2 operation(s) for objectdatatypes.
  name: Azure Automation Object Data Types API
  slug: microsoft-azure-automation-objectdatatypes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Package API from Azure Automation — 2 operation(s) for package.
  name: Azure Automation Package API
  slug: microsoft-azure-automation-package-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Automation — 1 operation(s) for privatelinkresources.
  name: Azure Automation Private Link Resources API
  slug: microsoft-azure-automation-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Python2Package API from Azure Automation — 2 operation(s) for python2package.
  name: Azure Automation Python2 Package API
  slug: microsoft-azure-automation-python2package-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Python3Package API from Azure Automation — 2 operation(s) for python3package.
  name: Azure Automation Python3 Package API
  slug: microsoft-azure-automation-python3package-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Runbook API from Azure Automation — 4 operation(s) for runbook.
  name: Azure Automation Runbook API
  slug: microsoft-azure-automation-runbook-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RunbookDraft API from Azure Automation — 3 operation(s) for runbookdraft.
  name: Azure Automation Runbook Draft API
  slug: microsoft-azure-automation-runbookdraft-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RuntimeEnvironment API from Azure Automation — 2 operation(s) for runtimeenvironment.
  name: Azure Automation Runtime Environment API
  slug: microsoft-azure-automation-runtimeenvironment-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Schedule API from Azure Automation — 2 operation(s) for schedule.
  name: Azure Automation Schedule API
  slug: microsoft-azure-automation-schedule-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Software Update Configuration API from Azure Automation — 2 operation(s) for software update configuration.
  name: Azure Automation Software Update Configuration API
  slug: microsoft-azure-automation-software-update-configuration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Software Update Configuration Machine Run API from Azure Automation — 2 operation(s) for software update configuration machine run.
  name: Azure Automation Software Update Configuration Machine Run API
  slug: microsoft-azure-automation-software-update-configuration-machine-run-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Software Update Configuration Run API from Azure Automation — 2 operation(s) for software update configuration run.
  name: Azure Automation Software Update Configuration Run API
  slug: microsoft-azure-automation-software-update-configuration-run-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SourceControlSyncJob API from Azure Automation — 2 operation(s) for sourcecontrolsyncjob.
  name: Azure Automation Source Control Sync Job API
  slug: microsoft-azure-automation-sourcecontrolsyncjob-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SourceControlSyncJobStreams API from Azure Automation — 2 operation(s) for sourcecontrolsyncjobstreams.
  name: Azure Automation Source Control Sync Job Streams API
  slug: microsoft-azure-automation-sourcecontrolsyncjobstreams-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Statistics API from Azure Automation — 1 operation(s) for statistics.
  name: Azure Automation Statistics API
  slug: microsoft-azure-automation-statistics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TestJob API from Azure Automation — 4 operation(s) for testjob.
  name: Azure Automation Test Job API
  slug: microsoft-azure-automation-testjob-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TestJobStream API from Azure Automation — 2 operation(s) for testjobstream.
  name: Azure Automation Test Job Stream API
  slug: microsoft-azure-automation-testjobstream-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TypeFields API from Azure Automation — 1 operation(s) for typefields.
  name: Azure Automation Type Fields API
  slug: microsoft-azure-automation-typefields-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure Automation — 1 operation(s) for usages.
  name: Azure Automation Usages API
  slug: microsoft-azure-automation-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Variable API from Azure Automation — 2 operation(s) for variable.
  name: Azure Automation Variable API
  slug: microsoft-azure-automation-variable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Watcher API from Azure Automation — 4 operation(s) for watcher.
  name: Azure Automation Watcher API
  slug: microsoft-azure-automation-watcher-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Webhook API from Azure Automation — 3 operation(s) for webhook.
  name: Azure Automation Webhook API
  slug: microsoft-azure-automation-webhook-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Automation — 2 operation(s) for private endpoint connections.
  name: Azure Automation Private Endpoint Connections API
  slug: microsoft-azure-automation-private-endpoint-connections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Source Control API from Azure Automation — 2 operation(s) for source control.
  name: Azure Automation Source Control API
  slug: microsoft-azure-automation-source-control-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Automation Accounts operations
  name: Azure Automation Automation Accounts API
  slug: microsoft-azure-automation-automation-accounts-api
artifact_total: 179
collections:
- collection_type: open
  name: Azure Automation REST Automation Accounts API
  slug: open-microsoft-azure-automation-automation-accounts-api
- collection_type: open
  name: Azure Automation REST Automation Accounts Operations API
  slug: open-microsoft-azure-automation-operations-api
- collection_type: open
  name: Azure Automation REST API
  slug: open-microsoft-azure-automation
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/rules/microsoft-azure-automation-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-automation-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/json-ld/microsoft-azure-automation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-automation-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/vocabulary/microsoft-azure-automation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-automation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/data-model/microsoft-azure-automation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-automation-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-automation/cli/microsoft-azure-automation-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-automation-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/conventions/microsoft-azure-automation-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-automation-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/conventions/microsoft-azure-automation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-automation-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/errors/microsoft-azure-automation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-automation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-automation/conformance/microsoft-azure-automation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-automation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-automation/llms/microsoft-azure-automation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-automation-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-automation/well-known/microsoft-azure-automation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-automation-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-automation/well-known/microsoft-azure-automation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-automation-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-automation/hosts/microsoft-azure-automation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-automation-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-automation/vendors/microsoft-azure-automation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-automation-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-automation/packages/microsoft-azure-automation-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-automation-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-automation/packages/microsoft-azure-automation-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-automation-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-automation/security/microsoft-azure-automation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-automation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-automation/security/microsoft-azure-automation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-automation-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-automation/plans/microsoft-azure-automation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-automation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-automation/rate-limits/microsoft-azure-automation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-automation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-automation/finops/microsoft-azure-automation-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-automation-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-automation/capabilities/microsoft-azure-automation-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-automation-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/automation/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/automation/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-automation/agentic-access/microsoft-azure-automation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-automation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-automation/security/microsoft-azure-automation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-automation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-automation/authentication/microsoft-azure-automation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-automation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-automation/scopes/microsoft-azure-automation-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-automation-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/azureautomation
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/automation/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-automation/terms/microsoft-azure-automation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-automation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-automation/eligibility/microsoft-azure-automation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-automation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-automation/ai-preferences/microsoft-azure-automation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-automation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-automation/data-license/microsoft-azure-automation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-automation-data-license.yml
created: '2026-03-13'
description: Azure Automation is Microsoft Azure's cloud automation service, providing a highly reliable and scalable workflow execution engine to automate frequently repeated management tasks - PowerShell and Python runbooks, schedules, webhooks, State Configuration (DSC), hybrid runbook workers and update management - managed through the Azure Resource Manager REST API, Azure CLI and SDKs.
finops:
- has_sources: true
  method: derived
  name: Azure Automation Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-automation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-automation.png
json_schemas:
- name: ActivityListResult
  property_count: 2
  slug: microsoft-azure-automation-activity-list-result
- name: Activity
  property_count: 3
  slug: microsoft-azure-automation-activity
- name: AgentRegistrationRegenerateKeyParameter
  property_count: 1
  slug: microsoft-azure-automation-agent-registration-regenerate-key-parameter
- name: AgentRegistration
  property_count: 4
  slug: microsoft-azure-automation-agent-registration
- name: AutomationAccountCreateOrUpdateParameters
  property_count: 5
  slug: microsoft-azure-automation-automation-account-create-or-update-parameters
- name: AutomationAccountListResult
  property_count: 2
  slug: microsoft-azure-automation-automation-account-list-result
- name: AutomationAccount
  property_count: 5
  slug: microsoft-azure-automation-automation-account
- name: AutomationAccountUpdateParameters
  property_count: 5
  slug: microsoft-azure-automation-automation-account-update-parameters
- name: CertificateCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-certificate-create-or-update-parameters
- name: CertificateListResult
  property_count: 2
  slug: microsoft-azure-automation-certificate-list-result
- name: Certificate
  property_count: 1
  slug: microsoft-azure-automation-certificate
- name: CertificateUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-certificate-update-parameters
- name: ConnectionCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-connection-create-or-update-parameters
- name: ConnectionListResult
  property_count: 2
  slug: microsoft-azure-automation-connection-list-result
- name: Connection
  property_count: 1
  slug: microsoft-azure-automation-connection
- name: ConnectionTypeCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-connection-type-create-or-update-parameters
- name: ConnectionTypeListResult
  property_count: 2
  slug: microsoft-azure-automation-connection-type-list-result
- name: ConnectionType
  property_count: 1
  slug: microsoft-azure-automation-connection-type
- name: ConnectionUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-connection-update-parameters
- name: CredentialCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-credential-create-or-update-parameters
- name: CredentialListResult
  property_count: 2
  slug: microsoft-azure-automation-credential-list-result
- name: Credential
  property_count: 1
  slug: microsoft-azure-automation-credential
- name: CredentialUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-credential-update-parameters
- name: DeletedAutomationAccountListResult
  property_count: 1
  slug: microsoft-azure-automation-deleted-automation-account-list-result
- name: DeletedRunbookListResult
  property_count: 2
  slug: microsoft-azure-automation-deleted-runbook-list-result
- name: DscConfigurationCreateOrUpdateParameters
  property_count: 4
  slug: microsoft-azure-automation-dsc-configuration-create-or-update-parameters
- name: DscConfigurationListResult
  property_count: 3
  slug: microsoft-azure-automation-dsc-configuration-list-result
- name: DscConfiguration
  property_count: 4
  slug: microsoft-azure-automation-dsc-configuration
- name: DscConfigurationUpdateParameters
  property_count: 3
  slug: microsoft-azure-automation-dsc-configuration-update-parameters
- name: DscNodeConfigurationCreateOrUpdateParameters
  property_count: 3
  slug: microsoft-azure-automation-dsc-node-configuration-create-or-update-parameters
- name: DscNodeConfigurationListResult
  property_count: 3
  slug: microsoft-azure-automation-dsc-node-configuration-list-result
- name: DscNodeConfiguration
  property_count: 1
  slug: microsoft-azure-automation-dsc-node-configuration
- name: DscNodeListResult
  property_count: 3
  slug: microsoft-azure-automation-dsc-node-list-result
- name: DscNodeReportListResult
  property_count: 2
  slug: microsoft-azure-automation-dsc-node-report-list-result
- name: DscNodeReport
  property_count: 19
  slug: microsoft-azure-automation-dsc-node-report
- name: DscNode
  property_count: 1
  slug: microsoft-azure-automation-dsc-node
- name: DscNodeUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-dsc-node-update-parameters
- name: HybridRunbookWorkerCreateParameters
  property_count: 2
  slug: microsoft-azure-automation-hybrid-runbook-worker-create-parameters
- name: HybridRunbookWorkerGroupCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-hybrid-runbook-worker-group-create-or-update-parameters
- name: HybridRunbookWorkerGroup
  property_count: 3
  slug: microsoft-azure-automation-hybrid-runbook-worker-group
- name: HybridRunbookWorkerGroupsListResult
  property_count: 2
  slug: microsoft-azure-automation-hybrid-runbook-worker-groups-list-result
- name: HybridRunbookWorkerMoveParameters
  property_count: 1
  slug: microsoft-azure-automation-hybrid-runbook-worker-move-parameters
- name: HybridRunbookWorker
  property_count: 3
  slug: microsoft-azure-automation-hybrid-runbook-worker
- name: HybridRunbookWorkersListResult
  property_count: 2
  slug: microsoft-azure-automation-hybrid-runbook-workers-list-result
- name: JobCreateParameters
  property_count: 1
  slug: microsoft-azure-automation-job-create-parameters
- name: JobListResultV2
  property_count: 2
  slug: microsoft-azure-automation-job-list-result-v2
- name: JobScheduleCreateParameters
  property_count: 1
  slug: microsoft-azure-automation-job-schedule-create-parameters
- name: JobScheduleListResult
  property_count: 2
  slug: microsoft-azure-automation-job-schedule-list-result
- name: JobSchedule
  property_count: 1
  slug: microsoft-azure-automation-job-schedule
- name: Job
  property_count: 1
  slug: microsoft-azure-automation-job
- name: JobStreamListResult
  property_count: 2
  slug: microsoft-azure-automation-job-stream-list-result
- name: JobStream
  property_count: 2
  slug: microsoft-azure-automation-job-stream
- name: KeyListResult
  property_count: 1
  slug: microsoft-azure-automation-key-list-result
- name: LinkedWorkspace
  property_count: 1
  slug: microsoft-azure-automation-linked-workspace
- name: ModuleCreateOrUpdateParameters
  property_count: 4
  slug: microsoft-azure-automation-module-create-or-update-parameters
- name: ModuleListResult
  property_count: 2
  slug: microsoft-azure-automation-module-list-result
- name: Module
  property_count: 4
  slug: microsoft-azure-automation-module
- name: ModuleUpdateParameters
  property_count: 4
  slug: microsoft-azure-automation-module-update-parameters
- name: NodeCounts
  property_count: 2
  slug: microsoft-azure-automation-node-counts
- name: OperationList
  property_count: 2
  slug: microsoft-azure-automation-operation-list
- name: PackageCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-package-create-or-update-parameters
- name: PackageListResult
  property_count: 2
  slug: microsoft-azure-automation-package-list-result
- name: Package
  property_count: 3
  slug: microsoft-azure-automation-package
- name: PackageUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-package-update-parameters
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-automation-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 1
  slug: microsoft-azure-automation-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: microsoft-azure-automation-private-link-resource-list-result
- name: PythonPackageCreateParameters
  property_count: 2
  slug: microsoft-azure-automation-python-package-create-parameters
- name: PythonPackageUpdateParameters
  property_count: 1
  slug: microsoft-azure-automation-python-package-update-parameters
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-automation-resource-list
- name: Resource
  property_count: 6
  slug: microsoft-azure-automation-resource
- name: RunbookCreateOrUpdateParameters
  property_count: 4
  slug: microsoft-azure-automation-runbook-create-or-update-parameters
- name: RunbookDraft
  property_count: 6
  slug: microsoft-azure-automation-runbook-draft
- name: RunbookDraftUndoEditResult
  property_count: 2
  slug: microsoft-azure-automation-runbook-draft-undo-edit-result
- name: RunbookListResult
  property_count: 2
  slug: microsoft-azure-automation-runbook-list-result
- name: Runbook
  property_count: 4
  slug: microsoft-azure-automation-runbook
- name: RunbookUpdateParameters
  property_count: 4
  slug: microsoft-azure-automation-runbook-update-parameters
- name: RuntimeEnvironmentListResult
  property_count: 2
  slug: microsoft-azure-automation-runtime-environment-list-result
- name: RuntimeEnvironment
  property_count: 3
  slug: microsoft-azure-automation-runtime-environment
- name: RuntimeEnvironmentUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-runtime-environment-update-parameters
- name: ScheduleCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-schedule-create-or-update-parameters
- name: ScheduleListResult
  property_count: 2
  slug: microsoft-azure-automation-schedule-list-result
- name: Schedule
  property_count: 1
  slug: microsoft-azure-automation-schedule
- name: ScheduleUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-schedule-update-parameters
- name: softwareUpdateConfigurationListResult
  property_count: 1
  slug: microsoft-azure-automation-software-update-configuration-list-result
- name: softwareUpdateConfigurationMachineRunListResult
  property_count: 2
  slug: microsoft-azure-automation-software-update-configuration-machine-run-list-result
- name: softwareUpdateConfigurationMachineRun
  property_count: 3
  slug: microsoft-azure-automation-software-update-configuration-machine-run
- name: softwareUpdateConfigurationRunListResult
  property_count: 2
  slug: microsoft-azure-automation-software-update-configuration-run-list-result
- name: softwareUpdateConfigurationRun
  property_count: 3
  slug: microsoft-azure-automation-software-update-configuration-run
- name: softwareUpdateConfiguration
  property_count: 1
  slug: microsoft-azure-automation-software-update-configuration
- name: SourceControlCreateOrUpdateParameters
  property_count: 1
  slug: microsoft-azure-automation-source-control-create-or-update-parameters
- name: SourceControlListResult
  property_count: 2
  slug: microsoft-azure-automation-source-control-list-result
- name: SourceControl
  property_count: 1
  slug: microsoft-azure-automation-source-control
- name: SourceControlSyncJobById
  property_count: 2
  slug: microsoft-azure-automation-source-control-sync-job-by-id
- name: SourceControlSyncJobCreateParameters
  property_count: 1
  slug: microsoft-azure-automation-source-control-sync-job-create-parameters
- name: SourceControlSyncJobListResult
  property_count: 2
  slug: microsoft-azure-automation-source-control-sync-job-list-result
- name: SourceControlSyncJob
  property_count: 4
  slug: microsoft-azure-automation-source-control-sync-job
- name: SourceControlSyncJobStreamById
  property_count: 2
  slug: microsoft-azure-automation-source-control-sync-job-stream-by-id
- name: SourceControlSyncJobStreamsListBySyncJob
  property_count: 2
  slug: microsoft-azure-automation-source-control-sync-job-streams-list-by-sync-job
- name: SourceControlUpdateParameters
  property_count: 1
  slug: microsoft-azure-automation-source-control-update-parameters
- name: StatisticsListResult
  property_count: 2
  slug: microsoft-azure-automation-statistics-list-result
- name: TestJobCreateParameters
  property_count: 3
  slug: microsoft-azure-automation-test-job-create-parameters
- name: TestJob
  property_count: 11
  slug: microsoft-azure-automation-test-job
- name: TypeFieldListResult
  property_count: 2
  slug: microsoft-azure-automation-type-field-list-result
- name: UsageListResult
  property_count: 2
  slug: microsoft-azure-automation-usage-list-result
- name: VariableCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-variable-create-or-update-parameters
- name: VariableListResult
  property_count: 2
  slug: microsoft-azure-automation-variable-list-result
- name: Variable
  property_count: 1
  slug: microsoft-azure-automation-variable
- name: VariableUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-variable-update-parameters
- name: WatcherListResult
  property_count: 2
  slug: microsoft-azure-automation-watcher-list-result
- name: Watcher
  property_count: 4
  slug: microsoft-azure-automation-watcher
- name: WatcherUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-watcher-update-parameters
- name: WebhookCreateOrUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-webhook-create-or-update-parameters
- name: WebhookListResult
  property_count: 2
  slug: microsoft-azure-automation-webhook-list-result
- name: Webhook
  property_count: 1
  slug: microsoft-azure-automation-webhook
- name: WebhookUpdateParameters
  property_count: 2
  slug: microsoft-azure-automation-webhook-update-parameters
jsonld:
- class_count: 5
  name: Microsoft Azure Automation Context
  property_count: 11
  slug: microsoft-azure-automation-context
layout: provider
modified: '2026-09-16'
name: Azure Automation
nav: Providers
network: true
overview: 'Azure Automation publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Operations API, Activity API, Agent Registration Information API, and 46 more. Tagged areas include Automation, Configuration Management, Runbooks, Update Management, and Microsoft Azure.


  The Azure Automation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Automation''s developer surface includes CLI, changelog, getting-started guide, documentation, API reference, authentication, developer portal, and 39 more developer resources.'
plans:
- name: Azure Automation Plans Pricing
  plan_count: 5
  slug: microsoft-azure-automation-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Azure Automation Rate Limits
  slug: microsoft-azure-automation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Azure Automation API Rules
  rule_count: 61
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 15
  slug: microsoft-azure-automation-rules
scopes:
- name: Azure Automation Scopes
  scope_count: 1
  slug: microsoft-azure-automation-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.24
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 72.1
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-automation/microsoft-azure-automation-2026-06-20T185358.png
security:
- kind: authentication
  name: Azure Automation Authentication
  slug: microsoft-azure-automation-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Automation Domain Security
  slug: microsoft-azure-automation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Automation Vulnerability Disclosure
  slug: microsoft-azure-automation-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Automation Trust Center
  slug: microsoft-azure-automation-trust-center
  summary_line: GDPR
slug: microsoft-azure-automation
tags:
- Automation
- Configuration Management
- Runbooks
- Update Management
- Microsoft Azure
- PowerShell
website: https://www.microsoft.com/
---
