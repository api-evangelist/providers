---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 109
  human_in_the_loop: 3
  name: Amazon Systems Manager Agentic Access
  operation_count: 152
  slug: amazon-systems-manager-agentic-access
  summary_line: 152 operations · 109 acting · 3 human-in-the-loop
api_count: 34
apis:
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing automation executions.
  name: Amazon Systems Manager Automation API
  slug: amazon-systems-manager-automation-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SSM documents.
  name: Amazon Systems Manager Documents API
  slug: amazon-systems-manager-documents-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing instance information.
  name: Amazon Systems Manager Managed Instances API
  slug: amazon-systems-manager-managed-instances-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing parameters.
  name: Amazon Systems Manager Parameter Store API
  slug: amazon-systems-manager-parameter-store-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: Operations for running commands on managed instances.
  name: Amazon Systems Manager Run Command API
  slug: amazon-systems-manager-run-command-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Activation API from Amazon Systems Manager — 3 operation(s) for systems manager activation.
  name: Amazon Systems Manager Systems Manager Activation API
  slug: amazon-systems-manager-activation-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Association API from Amazon Systems Manager — 5 operation(s) for systems manager association.
  name: Amazon Systems Manager Systems Manager Association API
  slug: amazon-systems-manager-association-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Automation Execution API from Amazon Systems Manager — 3 operation(s) for systems manager automation execution.
  name: Amazon Systems Manager Systems Manager Automation Execution API
  slug: amazon-systems-manager-automation-execution-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Cloud Connector API from Amazon Systems Manager — 6 operation(s) for systems manager cloud connector.
  name: Amazon Systems Manager Systems Manager Cloud Connector API
  slug: amazon-systems-manager-cloud-connector-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Inventory API from Amazon Systems Manager — 3 operation(s) for systems manager inventory.
  name: Amazon Systems Manager Systems Manager Inventory API
  slug: amazon-systems-manager-inventory-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Maintenance Window API from Amazon Systems Manager — 6 operation(s) for systems manager maintenance window.
  name: Amazon Systems Manager Systems Manager Maintenance Window API
  slug: amazon-systems-manager-maintenance-window-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Maintenance Window Execution API from Amazon Systems Manager — 3 operation(s) for systems manager maintenance window execution.
  name: Amazon Systems Manager Systems Manager Maintenance Window Execution API
  slug: amazon-systems-manager-maintenance-window-execution-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Maintenance Window Task API from Amazon Systems Manager — 3 operation(s) for systems manager maintenance window task.
  name: Amazon Systems Manager Systems Manager Maintenance Window Task API
  slug: amazon-systems-manager-maintenance-window-task-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Operations API from Amazon Systems Manager — 68 operation(s) for systems manager operations.
  name: Amazon Systems Manager Systems Manager Operations API
  slug: amazon-systems-manager-operations-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Ops Item API from Amazon Systems Manager — 5 operation(s) for systems manager ops item.
  name: Amazon Systems Manager Systems Manager Ops Item API
  slug: amazon-systems-manager-ops-item-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Ops Item Related Item API from Amazon Systems Manager — 3 operation(s) for systems manager ops item related item.
  name: Amazon Systems Manager Systems Manager Ops Item Related Item API
  slug: amazon-systems-manager-ops-item-related-item-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Ops Metadata API from Amazon Systems Manager — 5 operation(s) for systems manager ops metadata.
  name: Amazon Systems Manager Systems Manager Ops Metadata API
  slug: amazon-systems-manager-ops-metadata-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Parameter API from Amazon Systems Manager — 5 operation(s) for systems manager parameter.
  name: Amazon Systems Manager Systems Manager Parameter API
  slug: amazon-systems-manager-parameter-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Patch Baseline API from Amazon Systems Manager — 8 operation(s) for systems manager patch baseline.
  name: Amazon Systems Manager Systems Manager Patch Baseline API
  slug: amazon-systems-manager-patch-baseline-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Resource Data Sync API from Amazon Systems Manager — 4 operation(s) for systems manager resource data sync.
  name: Amazon Systems Manager Systems Manager Resource Data Sync API
  slug: amazon-systems-manager-resource-data-sync-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Resource Policy API from Amazon Systems Manager — 3 operation(s) for systems manager resource policy.
  name: Amazon Systems Manager Systems Manager Resource Policy API
  slug: amazon-systems-manager-resource-policy-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Service Setting API from Amazon Systems Manager — 3 operation(s) for systems manager service setting.
  name: Amazon Systems Manager Systems Manager Service Setting API
  slug: amazon-systems-manager-service-setting-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Tag API from Amazon Systems Manager — 3 operation(s) for systems manager tag.
  name: Amazon Systems Manager Systems Manager Tag API
  slug: amazon-systems-manager-tag-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Applications API from Amazon Systems Manager — 2 operation(s) for systems manager applications.
  name: Amazon Systems Manager Systems Manager Applications API
  slug: amazon-systems-manager-applications-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Configurationmanager API from Amazon Systems Manager — 2 operation(s) for systems manager configurationmanager.
  name: Amazon Systems Manager Systems Manager Configurationmanager API
  slug: amazon-systems-manager-configurationmanager-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Configurationprofiles API from Amazon Systems Manager — 2 operation(s) for systems manager configurationprofiles.
  name: Amazon Systems Manager Systems Manager Configurationprofiles API
  slug: amazon-systems-manager-configurationprofiles-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Deployments API from Amazon Systems Manager — 2 operation(s) for systems manager deployments.
  name: Amazon Systems Manager Systems Manager Deployments API
  slug: amazon-systems-manager-deployments-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Deploymentstrategies API from Amazon Systems Manager — 2 operation(s) for systems manager deploymentstrategies.
  name: Amazon Systems Manager Systems Manager Deploymentstrategies API
  slug: amazon-systems-manager-deploymentstrategies-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Environments API from Amazon Systems Manager — 2 operation(s) for systems manager environments.
  name: Amazon Systems Manager Systems Manager Environments API
  slug: amazon-systems-manager-environments-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Experimentdefinitions API from Amazon Systems Manager — 3 operation(s) for systems manager experimentdefinitions.
  name: Amazon Systems Manager Systems Manager Experimentdefinitions API
  slug: amazon-systems-manager-experimentdefinitions-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Experimentruns API from Amazon Systems Manager — 2 operation(s) for systems manager experimentruns.
  name: Amazon Systems Manager Systems Manager Experimentruns API
  slug: amazon-systems-manager-experimentruns-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Extensionassociations API from Amazon Systems Manager — 2 operation(s) for systems manager extensionassociations.
  name: Amazon Systems Manager Systems Manager Extensionassociations API
  slug: amazon-systems-manager-extensionassociations-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Extensions API from Amazon Systems Manager — 2 operation(s) for systems manager extensions.
  name: Amazon Systems Manager Systems Manager Extensions API
  slug: amazon-systems-manager-extensions-api
- baseURL: https://ssm.amazonaws.com
  baseurl_source: declared
  description: The Systems Manager Hostedconfigurationversions API from Amazon Systems Manager — 2 operation(s) for systems manager hostedconfigurationversions.
  name: Amazon Systems Manager Systems Manager Hostedconfigurationversions API
  slug: amazon-systems-manager-hostedconfigurationversions-api
artifact_total: 248
collections:
- collection_type: postman
  name: Amazon Systems Manager Automation API
  slug: postman-amazon-systems-manager-automation-api
- collection_type: postman
  name: Amazon Systems Manager Automation Documents API
  slug: postman-amazon-systems-manager-documents-api
- collection_type: postman
  name: Amazon Systems Manager Automation Managed Instances API
  slug: postman-amazon-systems-manager-managed-instances-api
- collection_type: postman
  name: Amazon Systems Manager Automation Parameter Store API
  slug: postman-amazon-systems-manager-parameter-store-api
- collection_type: postman
  name: Amazon Systems Manager Automation Run Command API
  slug: postman-amazon-systems-manager-run-command-api
- collection_type: open
  name: Amazon Systems Manager Automation API
  slug: open-amazon-systems-manager-automation-api
- collection_type: open
  name: Amazon Systems Manager Automation Documents API
  slug: open-amazon-systems-manager-documents-api
- collection_type: open
  name: Amazon Systems Manager Automation Managed Instances API
  slug: open-amazon-systems-manager-managed-instances-api
- collection_type: open
  name: Amazon Systems Manager Automation Parameter Store API
  slug: open-amazon-systems-manager-parameter-store-api
- collection_type: open
  name: Amazon Systems Manager Automation Run Command API
  slug: open-amazon-systems-manager-run-command-api
- collection_type: open
  name: Amazon Systems Manager
  slug: open-amazon-systems-manager
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/rules/amazon-systems-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-systems-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/rules/amazon-systems-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-systems-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/rules/amazon-systems-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-systems-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/json-ld/amazon-systems-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-systems-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/vocabulary/amazon-systems-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-systems-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/data-model/amazon-systems-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-systems-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-systems-manager/cli/amazon-systems-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-systems-manager-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-systems-manager/changelog/amazon-systems-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-systems-manager-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/conventions/amazon-systems-manager-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-systems-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/conventions/amazon-systems-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-systems-manager-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/lifecycle/amazon-systems-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-systems-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/errors/amazon-systems-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-systems-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-systems-manager/conformance/amazon-systems-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-systems-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/llms/amazon-systems-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-systems-manager-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/mcp/amazon-systems-manager-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-systems-manager-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/well-known/amazon-systems-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-systems-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/well-known/amazon-systems-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-systems-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/hosts/amazon-systems-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-systems-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/vendors/amazon-systems-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-systems-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-systems-manager/packages/amazon-systems-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-systems-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-systems-manager/packages/amazon-systems-manager-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-systems-manager-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/authentication/amazon-systems-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-systems-manager-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-systems-manager/plans/amazon-systems-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-systems-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-systems-manager/rate-limits/amazon-systems-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-systems-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-systems-manager/finops/amazon-systems-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-systems-manager-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/capabilities/amazon-systems-manager-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/amazon-systems-manager-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-systems-manager/overview
- group: agent
  href: https://artifacts.apis.io/amazon-systems-manager/agentic-access/amazon-systems-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-systems-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/security/amazon-systems-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-systems-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/security/amazon-systems-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-systems-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-systems-manager/security/amazon-systems-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-systems-manager-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/systems-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/systems-manager/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/systems-manager/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/amazon-systems-manager/terms/amazon-systems-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-systems-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/privacy/amazon-systems-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-systems-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-systems-manager/compliance/amazon-systems-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-systems-manager-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-systems-manager/ai-preferences/amazon-systems-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-systems-manager-ai-preferences.yml
created: '2024-01-15'
description: AWS Systems Manager is an operational management service that provides a unified interface for managing AWS resources and on-premises infrastructure. It enables automation of operational tasks, configuration management, patch management, parameter storage, and run command execution across your hybrid cloud environment at scale.
examples:
- key_count: 2
  name: Amazon Systems Manager Example
  slug: amazon-systems-manager-example
features:
- description: Automate operational tasks with Amazon Systems Manager.
  name: Automation
- description: Programmatic access to Amazon Systems Manager resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Systems Manager Finops
  primary_unit: node per hour
  service_category: ''
  slug: amazon-systems-manager-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AddTagsToResourceRequest
  property_count: 3
  slug: amazon-systems-manager-add-tags-to-resource-request
- name: AppconfigApplication
  property_count: 3
  slug: amazon-systems-manager-appconfig-application
- name: AppconfigTagResourceRequest
  property_count: 2
  slug: amazon-systems-manager-appconfig-tag-resource-request
- name: Applications
  property_count: 2
  slug: amazon-systems-manager-applications
- name: AssociateOpsItemRelatedItemRequest
  property_count: 4
  slug: amazon-systems-manager-associate-ops-item-related-item-request
- name: AssociateOpsItemRelatedItemResponse
  property_count: 1
  slug: amazon-systems-manager-associate-ops-item-related-item-response
- name: CancelMaintenanceWindowExecutionRequest
  property_count: 1
  slug: amazon-systems-manager-cancel-maintenance-window-execution-request
- name: CancelMaintenanceWindowExecutionResult
  property_count: 1
  slug: amazon-systems-manager-cancel-maintenance-window-execution-result
- name: ConfigurationProfile
  property_count: 10
  slug: amazon-systems-manager-configuration-profile
- name: CreateActivationRequest
  property_count: 7
  slug: amazon-systems-manager-create-activation-request
- name: CreateActivationResult
  property_count: 2
  slug: amazon-systems-manager-create-activation-result
- name: CreateApplicationRequest
  property_count: 3
  slug: amazon-systems-manager-create-application-request
- name: CreateAssociationRequest
  property_count: 22
  slug: amazon-systems-manager-create-association-request
- name: CreateCloudConnectorRequest
  property_count: 6
  slug: amazon-systems-manager-create-cloud-connector-request
- name: CreateConfigurationManagerInput
  property_count: 4
  slug: amazon-systems-manager-create-configuration-manager-input
- name: CreateConfigurationManagerOutput
  property_count: 1
  slug: amazon-systems-manager-create-configuration-manager-output
- name: CreateConfigurationProfileRequest
  property_count: 9
  slug: amazon-systems-manager-create-configuration-profile-request
- name: CreateDeploymentStrategyRequest
  property_count: 8
  slug: amazon-systems-manager-create-deployment-strategy-request
- name: CreateDocumentRequest
  property_count: 10
  slug: amazon-systems-manager-create-document-request
- name: CreateEnvironmentRequest
  property_count: 5
  slug: amazon-systems-manager-create-environment-request
- name: CreateExperimentDefinitionRequest
  property_count: 12
  slug: amazon-systems-manager-create-experiment-definition-request
- name: CreateExtensionAssociationRequest
  property_count: 5
  slug: amazon-systems-manager-create-extension-association-request
- name: CreateExtensionRequest
  property_count: 6
  slug: amazon-systems-manager-create-extension-request
- name: CreateHostedConfigurationVersionRequest
  property_count: 7
  slug: amazon-systems-manager-create-hosted-configuration-version-request
- name: CreateMaintenanceWindowRequest
  property_count: 12
  slug: amazon-systems-manager-create-maintenance-window-request
- name: CreateOpsItemRequest
  property_count: 16
  slug: amazon-systems-manager-create-ops-item-request
- name: CreateOpsItemResponse
  property_count: 2
  slug: amazon-systems-manager-create-ops-item-response
- name: CreateOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-create-ops-metadata-request
- name: CreatePatchBaselineRequest
  property_count: 14
  slug: amazon-systems-manager-create-patch-baseline-request
- name: CreateResourceDataSyncRequest
  property_count: 4
  slug: amazon-systems-manager-create-resource-data-sync-request
- name: CreateResourceDataSyncResult
  property_count: 0
  slug: amazon-systems-manager-create-resource-data-sync-result
- name: DeleteActivationRequest
  property_count: 1
  slug: amazon-systems-manager-delete-activation-request
- name: DeleteActivationResult
  property_count: 0
  slug: amazon-systems-manager-delete-activation-result
- name: DeleteAssociationRequest
  property_count: 3
  slug: amazon-systems-manager-delete-association-request
- name: DeleteConfigurationManagerInput
  property_count: 1
  slug: amazon-systems-manager-delete-configuration-manager-input
- name: DeleteConfigurationProfileRequest
  property_count: 3
  slug: amazon-systems-manager-delete-configuration-profile-request
- name: DeleteDocumentRequest
  property_count: 4
  slug: amazon-systems-manager-delete-document-request
- name: DeleteEnvironmentRequest
  property_count: 3
  slug: amazon-systems-manager-delete-environment-request
- name: DeleteExperimentDefinitionRequest
  property_count: 3
  slug: amazon-systems-manager-delete-experiment-definition-request
- name: DeleteExtensionAssociationRequest
  property_count: 1
  slug: amazon-systems-manager-delete-extension-association-request
- name: DeleteHostedConfigurationVersionRequest
  property_count: 3
  slug: amazon-systems-manager-delete-hosted-configuration-version-request
- name: DeleteInventoryRequest
  property_count: 4
  slug: amazon-systems-manager-delete-inventory-request
- name: DeleteInventoryResult
  property_count: 3
  slug: amazon-systems-manager-delete-inventory-result
- name: DeleteResourceDataSyncRequest
  property_count: 2
  slug: amazon-systems-manager-delete-resource-data-sync-request
- name: DeleteResourcePolicyRequest
  property_count: 4
  slug: amazon-systems-manager-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: amazon-systems-manager-delete-resource-policy-response
- name: Deployment
  property_count: 22
  slug: amazon-systems-manager-deployment
- name: DeploymentStrategies
  property_count: 2
  slug: amazon-systems-manager-deployment-strategies
- name: DeploymentStrategy
  property_count: 8
  slug: amazon-systems-manager-deployment-strategy
- name: Deployments
  property_count: 2
  slug: amazon-systems-manager-deployments
- name: DeregisterManagedInstanceRequest
  property_count: 1
  slug: amazon-systems-manager-deregister-managed-instance-request
- name: DeregisterManagedInstanceResult
  property_count: 0
  slug: amazon-systems-manager-deregister-managed-instance-result
- name: DescribeActivationsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-activations-request
- name: DescribeActivationsResult
  property_count: 2
  slug: amazon-systems-manager-describe-activations-result
- name: DescribeAssociationRequest
  property_count: 4
  slug: amazon-systems-manager-describe-association-request
- name: DescribeAutomationExecutionsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-automation-executions-request
- name: DescribeAutomationExecutionsResult
  property_count: 2
  slug: amazon-systems-manager-describe-automation-executions-result
- name: DescribeInstanceInformationRequest
  property_count: 4
  slug: amazon-systems-manager-describe-instance-information-request
- name: DescribeInstanceInformationResult
  property_count: 2
  slug: amazon-systems-manager-describe-instance-information-result
- name: DescribeMaintenanceWindowExecutionsRequest
  property_count: 4
  slug: amazon-systems-manager-describe-maintenance-window-executions-request
- name: DescribeMaintenanceWindowExecutionsResult
  property_count: 2
  slug: amazon-systems-manager-describe-maintenance-window-executions-result
- name: DescribeMaintenanceWindowTasksRequest
  property_count: 4
  slug: amazon-systems-manager-describe-maintenance-window-tasks-request
- name: DescribeMaintenanceWindowTasksResult
  property_count: 2
  slug: amazon-systems-manager-describe-maintenance-window-tasks-result
- name: DescribeMaintenanceWindowsForTargetRequest
  property_count: 4
  slug: amazon-systems-manager-describe-maintenance-windows-for-target-request
- name: DescribeMaintenanceWindowsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-maintenance-windows-request
- name: DescribeOpsItemsRequest
  property_count: 3
  slug: amazon-systems-manager-describe-ops-items-request
- name: DescribeOpsItemsResponse
  property_count: 2
  slug: amazon-systems-manager-describe-ops-items-response
- name: DescribeParametersRequest
  property_count: 5
  slug: amazon-systems-manager-describe-parameters-request
- name: DescribePatchBaselinesRequest
  property_count: 3
  slug: amazon-systems-manager-describe-patch-baselines-request
- name: DescribePatchGroupStateResult
  property_count: 13
  slug: amazon-systems-manager-describe-patch-group-state-result
- name: DisassociateOpsItemRelatedItemRequest
  property_count: 2
  slug: amazon-systems-manager-disassociate-ops-item-related-item-request
- name: DisassociateOpsItemRelatedItemResponse
  property_count: 0
  slug: amazon-systems-manager-disassociate-ops-item-related-item-response
- name: Environment
  property_count: 6
  slug: amazon-systems-manager-environment
- name: Environments
  property_count: 2
  slug: amazon-systems-manager-environments
- name: ExperimentDefinition
  property_count: 16
  slug: amazon-systems-manager-experiment-definition
- name: ExperimentRun
  property_count: 12
  slug: amazon-systems-manager-experiment-run
- name: ExperimentRuns
  property_count: 2
  slug: amazon-systems-manager-experiment-runs
- name: ExtensionAssociation
  property_count: 6
  slug: amazon-systems-manager-extension-association
- name: ExtensionAssociations
  property_count: 2
  slug: amazon-systems-manager-extension-associations
- name: GetApplicationRequest
  property_count: 1
  slug: amazon-systems-manager-get-application-request
- name: GetAutomationExecutionRequest
  property_count: 1
  slug: amazon-systems-manager-get-automation-execution-request
- name: GetCloudConnectorResult
  property_count: 8
  slug: amazon-systems-manager-get-cloud-connector-result
- name: GetCommandInvocationResult
  property_count: 17
  slug: amazon-systems-manager-get-command-invocation-result
- name: GetConfigurationManagerInput
  property_count: 1
  slug: amazon-systems-manager-get-configuration-manager-input
- name: GetConfigurationManagerOutput
  property_count: 8
  slug: amazon-systems-manager-get-configuration-manager-output
- name: GetConfigurationProfileRequest
  property_count: 2
  slug: amazon-systems-manager-get-configuration-profile-request
- name: GetDeploymentRequest
  property_count: 3
  slug: amazon-systems-manager-get-deployment-request
- name: GetDeploymentStrategyRequest
  property_count: 1
  slug: amazon-systems-manager-get-deployment-strategy-request
- name: GetDocumentRequest
  property_count: 4
  slug: amazon-systems-manager-get-document-request
- name: GetDocumentResult
  property_count: 13
  slug: amazon-systems-manager-get-document-result
- name: GetExperimentDefinitionRequest
  property_count: 2
  slug: amazon-systems-manager-get-experiment-definition-request
- name: GetExperimentRunRequest
  property_count: 3
  slug: amazon-systems-manager-get-experiment-run-request
- name: GetHostedConfigurationVersionRequest
  property_count: 3
  slug: amazon-systems-manager-get-hosted-configuration-version-request
- name: GetInventoryRequest
  property_count: 5
  slug: amazon-systems-manager-get-inventory-request
- name: GetInventoryResult
  property_count: 2
  slug: amazon-systems-manager-get-inventory-result
- name: GetMaintenanceWindowExecutionRequest
  property_count: 1
  slug: amazon-systems-manager-get-maintenance-window-execution-request
- name: GetMaintenanceWindowExecutionResult
  property_count: 6
  slug: amazon-systems-manager-get-maintenance-window-execution-result
- name: GetMaintenanceWindowExecutionTaskResult
  property_count: 15
  slug: amazon-systems-manager-get-maintenance-window-execution-task-result
- name: GetMaintenanceWindowResult
  property_count: 15
  slug: amazon-systems-manager-get-maintenance-window-result
- name: GetMaintenanceWindowTaskRequest
  property_count: 2
  slug: amazon-systems-manager-get-maintenance-window-task-request
- name: GetMaintenanceWindowTaskResult
  property_count: 16
  slug: amazon-systems-manager-get-maintenance-window-task-result
- name: GetOpsItemRequest
  property_count: 2
  slug: amazon-systems-manager-get-ops-item-request
- name: GetOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-get-ops-metadata-request
- name: GetOpsMetadataResult
  property_count: 3
  slug: amazon-systems-manager-get-ops-metadata-result
- name: GetParameterRequest
  property_count: 2
  slug: amazon-systems-manager-get-parameter-request
- name: GetParameterResult
  property_count: 1
  slug: amazon-systems-manager-get-parameter-result
- name: GetParametersByPathRequest
  property_count: 6
  slug: amazon-systems-manager-get-parameters-by-path-request
- name: GetParametersRequest
  property_count: 2
  slug: amazon-systems-manager-get-parameters-request
- name: GetPatchBaselineForPatchGroupResult
  property_count: 3
  slug: amazon-systems-manager-get-patch-baseline-for-patch-group-result
- name: GetPatchBaselineResult
  property_count: 16
  slug: amazon-systems-manager-get-patch-baseline-result
- name: GetResourcePoliciesRequest
  property_count: 3
  slug: amazon-systems-manager-get-resource-policies-request
- name: GetResourcePoliciesResponse
  property_count: 2
  slug: amazon-systems-manager-get-resource-policies-response
- name: GetServiceSettingRequest
  property_count: 1
  slug: amazon-systems-manager-get-service-setting-request
- name: GetServiceSettingResult
  property_count: 1
  slug: amazon-systems-manager-get-service-setting-result
- name: GetServiceSettingsOutput
  property_count: 1
  slug: amazon-systems-manager-get-service-settings-output
- name: HostedConfigurationVersion
  property_count: 8
  slug: amazon-systems-manager-hosted-configuration-version
- name: HostedConfigurationVersions
  property_count: 2
  slug: amazon-systems-manager-hosted-configuration-versions
- name: ListApplicationsRequest
  property_count: 2
  slug: amazon-systems-manager-list-applications-request
- name: ListAssociationsRequest
  property_count: 3
  slug: amazon-systems-manager-list-associations-request
- name: ListAssociationsResult
  property_count: 2
  slug: amazon-systems-manager-list-associations-result
- name: ListCloudConnectorsRequest
  property_count: 3
  slug: amazon-systems-manager-list-cloud-connectors-request
- name: ListCommandsRequest
  property_count: 5
  slug: amazon-systems-manager-list-commands-request
- name: ListCommandsResult
  property_count: 2
  slug: amazon-systems-manager-list-commands-result
- name: ListConfigurationProfilesRequest
  property_count: 4
  slug: amazon-systems-manager-list-configuration-profiles-request
- name: ListDeploymentStrategiesRequest
  property_count: 2
  slug: amazon-systems-manager-list-deployment-strategies-request
- name: ListDeploymentsRequest
  property_count: 4
  slug: amazon-systems-manager-list-deployments-request
- name: ListDocumentsRequest
  property_count: 4
  slug: amazon-systems-manager-list-documents-request
- name: ListEnvironmentsRequest
  property_count: 3
  slug: amazon-systems-manager-list-environments-request
- name: ListExperimentDefinitionsRequest
  property_count: 6
  slug: amazon-systems-manager-list-experiment-definitions-request
- name: ListExperimentRunsRequest
  property_count: 5
  slug: amazon-systems-manager-list-experiment-runs-request
- name: ListExtensionAssociationsRequest
  property_count: 5
  slug: amazon-systems-manager-list-extension-associations-request
- name: ListHostedConfigurationVersionsRequest
  property_count: 5
  slug: amazon-systems-manager-list-hosted-configuration-versions-request
- name: ListOpsItemRelatedItemsRequest
  property_count: 4
  slug: amazon-systems-manager-list-ops-item-related-items-request
- name: ListOpsItemRelatedItemsResponse
  property_count: 2
  slug: amazon-systems-manager-list-ops-item-related-items-response
- name: ListOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-list-ops-metadata-request
- name: ListOpsMetadataResult
  property_count: 2
  slug: amazon-systems-manager-list-ops-metadata-result
- name: ListResourceDataSyncRequest
  property_count: 3
  slug: amazon-systems-manager-list-resource-data-sync-request
- name: ListResourceDataSyncResult
  property_count: 2
  slug: amazon-systems-manager-list-resource-data-sync-result
- name: ListTagsForResourceRequest
  property_count: 2
  slug: amazon-systems-manager-list-tags-for-resource-request
- name: Parameter
  property_count: 9
  slug: amazon-systems-manager-parameter
- name: PutComplianceItemsRequest
  property_count: 7
  slug: amazon-systems-manager-put-compliance-items-request
- name: PutInventoryRequest
  property_count: 2
  slug: amazon-systems-manager-put-inventory-request
- name: PutInventoryResult
  property_count: 1
  slug: amazon-systems-manager-put-inventory-result
- name: PutParameterRequest
  property_count: 11
  slug: amazon-systems-manager-put-parameter-request
- name: PutParameterResult
  property_count: 2
  slug: amazon-systems-manager-put-parameter-result
- name: PutResourcePolicyRequest
  property_count: 4
  slug: amazon-systems-manager-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 2
  slug: amazon-systems-manager-put-resource-policy-response
- name: RegisterTaskWithMaintenanceWindowRequest
  property_count: 16
  slug: amazon-systems-manager-register-task-with-maintenance-window-request
- name: RemoveTagsFromResourceRequest
  property_count: 3
  slug: amazon-systems-manager-remove-tags-from-resource-request
- name: ResetServiceSettingRequest
  property_count: 1
  slug: amazon-systems-manager-reset-service-setting-request
- name: SendCommandRequest
  property_count: 18
  slug: amazon-systems-manager-send-command-request
- name: SendCommandResult
  property_count: 1
  slug: amazon-systems-manager-send-command-result
- name: StartAutomationExecutionRequest
  property_count: 14
  slug: amazon-systems-manager-start-automation-execution-request
- name: StartAutomationExecutionResult
  property_count: 1
  slug: amazon-systems-manager-start-automation-execution-result
- name: StartChangeRequestExecutionRequest
  property_count: 11
  slug: amazon-systems-manager-start-change-request-execution-request
- name: StartDeploymentRequest
  property_count: 10
  slug: amazon-systems-manager-start-deployment-request
- name: StartExperimentRunRequest
  property_count: 7
  slug: amazon-systems-manager-start-experiment-run-request
- name: StopAutomationExecutionRequest
  property_count: 2
  slug: amazon-systems-manager-stop-automation-execution-request
- name: StopDeploymentRequest
  property_count: 4
  slug: amazon-systems-manager-stop-deployment-request
- name: TagResourceInput
  property_count: 2
  slug: amazon-systems-manager-tag-resource-input
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-systems-manager-untag-resource-request
- name: UpdateApplicationRequest
  property_count: 3
  slug: amazon-systems-manager-update-application-request
- name: UpdateAssociationRequest
  property_count: 22
  slug: amazon-systems-manager-update-association-request
- name: UpdateCloudConnectorRequest
  property_count: 4
  slug: amazon-systems-manager-update-cloud-connector-request
- name: UpdateConfigurationManagerInput
  property_count: 3
  slug: amazon-systems-manager-update-configuration-manager-input
- name: UpdateConfigurationProfileRequest
  property_count: 7
  slug: amazon-systems-manager-update-configuration-profile-request
- name: UpdateDeploymentStrategyRequest
  property_count: 6
  slug: amazon-systems-manager-update-deployment-strategy-request
- name: UpdateDocumentRequest
  property_count: 8
  slug: amazon-systems-manager-update-document-request
- name: UpdateEnvironmentRequest
  property_count: 5
  slug: amazon-systems-manager-update-environment-request
- name: UpdateExperimentDefinitionRequest
  property_count: 8
  slug: amazon-systems-manager-update-experiment-definition-request
- name: UpdateExtensionAssociationRequest
  property_count: 2
  slug: amazon-systems-manager-update-extension-association-request
- name: UpdateMaintenanceWindowRequest
  property_count: 13
  slug: amazon-systems-manager-update-maintenance-window-request
- name: UpdateMaintenanceWindowResult
  property_count: 12
  slug: amazon-systems-manager-update-maintenance-window-result
- name: UpdateMaintenanceWindowTaskRequest
  property_count: 16
  slug: amazon-systems-manager-update-maintenance-window-task-request
- name: UpdateMaintenanceWindowTaskResult
  property_count: 15
  slug: amazon-systems-manager-update-maintenance-window-task-result
- name: UpdateOpsItemRequest
  property_count: 16
  slug: amazon-systems-manager-update-ops-item-request
- name: UpdateOpsMetadataRequest
  property_count: 3
  slug: amazon-systems-manager-update-ops-metadata-request
- name: UpdatePatchBaselineRequest
  property_count: 13
  slug: amazon-systems-manager-update-patch-baseline-request
- name: UpdatePatchBaselineResult
  property_count: 15
  slug: amazon-systems-manager-update-patch-baseline-result
- name: UpdateResourceDataSyncRequest
  property_count: 3
  slug: amazon-systems-manager-update-resource-data-sync-request
- name: UpdateServiceSettingRequest
  property_count: 2
  slug: amazon-systems-manager-update-service-setting-request
- name: UpdateServiceSettingsInput
  property_count: 1
  slug: amazon-systems-manager-update-service-settings-input
- name: ValidateCloudConnectorRequest
  property_count: 3
  slug: amazon-systems-manager-validate-cloud-connector-request
- name: ValidateCloudConnectorResult
  property_count: 2
  slug: amazon-systems-manager-validate-cloud-connector-result
json_structures:
- name: Amazon Systems Manager Parameter Structure
  property_count: 0
  slug: amazon-systems-manager-parameter-structure
jsonld:
- class_count: 0
  name: Amazon Systems Manager Context
  property_count: 5
  slug: amazon-systems-manager-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Systems Manager MCP
  slug: amazon-systems-manager-mcp
modified: '2026-05-19'
name: Amazon Systems Manager
nav: Providers
network: true
overview: 'Amazon Systems Manager is listed with 34 APIs on the [APIs.io](https://apis.io/) network, including Automation API, Documents API, Managed Instances API, and 31 more. Tagged areas include Automation, Amazon Web Services, and Management.


  The Amazon Systems Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Systems Manager''s developer surface includes getting-started guide, CLI, changelog, authentication, developer portal, documentation, support, and 44 more developer resources.'
plans:
- name: Amazon Systems Manager Plans Pricing
  plan_count: 16
  slug: amazon-systems-manager-plans-pricing
- name: Amazon Systems Manager Price Estimates
  plan_count: 0
  slug: amazon-systems-manager-price-estimates
random_paper: 23
rate_limits:
- limit_count: 5
  name: Amazon Systems Manager Rate Limits
  slug: amazon-systems-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Systems Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-systems-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Systems Manager API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: amazon-systems-manager-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Amazon Systems Manager API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 8
  slug: amazon-systems-manager-spectral-rules
score:
  band: exemplar
  composite: 74.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.31
  coverage:
    artifact_dirs: 45
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 77.5
    developer_ergonomics: 70.2
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 74.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.1
      total: 35
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-systems-manager/amazon-systems-manager-2026-06-20T171837.png
security:
- kind: authentication
  name: Amazon Systems Manager Authentication
  slug: amazon-systems-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Systems Manager Domain Security
  slug: amazon-systems-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Systems Manager Vulnerability Disclosure
  slug: amazon-systems-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Systems Manager Trust Center
  slug: amazon-systems-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-systems-manager
tags:
- Automation
- Amazon Web Services
- Management
use_cases:
- description: Use Amazon Systems Manager to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/systems-manager/
---
