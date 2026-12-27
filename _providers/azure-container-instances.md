---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: Azure Container Instances Agentic Access
  operation_count: 46
  slug: azure-container-instances-agentic-access
  summary_line: 46 operations · 25 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Container Instances — 1 operation(s) for operations.
  name: Azure Container Instances Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Container Instances provider operations
    question: Which operations does the Container Instances resource provider support?
  phrasing_ops: 1
  slug: azure-container-instances-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Container Instances — 12 operation(s) for subscriptions.
  name: Azure Container Instances Subscriptions API
  phrasing_intents:
  - id: CGProfiles_ListBySubscription
    intent: List container group profiles in a subscription
    question: Which container group profiles exist across my whole subscription?
  - id: ContainerGroups_List
    intent: List container groups in a subscription
    question: What container groups exist in my subscription?
  - id: Location_ListCachedImages
    intent: List cached container images in a region
    question: Which container images are cached in a region for faster deployment?
  - id: Location_ListCapabilities
    intent: List CPU, memory and GPU capabilities of a region
    question: What CPU, memory and GPU capabilities does a region support?
  - id: Location_ListUsage
    intent: Get container instance usage in a region
    question: How much container instance capacity am I using in a region?
  - id: NGroups_List
    intent: List NGroups in a subscription
    question: What NGroups resources exist in my subscription?
  - id: CGProfiles_ListByResourceGroup
    intent: List container group profiles in a resource group
    question: Which container group profiles are in one resource group?
  - id: CGProfile_Get
    intent: Get a container group profile
    question: What are the properties of a container group profile?
  phrasing_ops: 34
  slug: azure-container-instances-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SandboxGroups API from Azure Container Instances — 4 operation(s) for sandboxgroups.
  name: Azure Container Instances Sandbox Groups API
  slug: azure-container-instances-sandboxgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Container Groups operations
  name: Azure Container Instances Container Groups API
  slug: azure-container-instances-container-groups-api
artifact_total: 115
collections:
- collection_type: open
  name: ContainerInstanceManagementClient Operations API
  slug: open-azure-container-instances-operations-api
- collection_type: open
  name: ContainerInstanceManagementClient Operations Subscriptions API
  slug: open-azure-container-instances-subscriptions-api
common:
- group: agent
  href: https://artifacts.apis.io/azure-container-instances/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/azure-container-instances/overlays/azure-container-instances-operations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azure-container-instances-operations-api-phrasing-overlay.yaml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/lifecycle/faq/azure
- group: design
  href: https://artifacts.apis.io/azure-container-instances/lifecycle/azure-container-instances-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-container-instances-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/rules/azure-container-instances-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-instances-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/rules/azure-container-instances-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-instances-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/rules/azure-container-instances-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-container-instances-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/json-ld/azure-container-instances-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-container-instances-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-container-instances/vocabulary/azure-container-instances-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-container-instances-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/data-model/azure-container-instances-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-container-instances-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-container-instances/cli/azure-container-instances-cli.yml
  title: ''
  type: CLI
  url: cli/azure-container-instances-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/conventions/azure-container-instances-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-container-instances-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/errors/azure-container-instances-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-container-instances-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-container-instances/conformance/azure-container-instances-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-container-instances-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-container-instances/llms/azure-container-instances-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-container-instances-llms.txt
- group: auth
  href: https://artifacts.apis.io/azure-container-instances/well-known/azure-container-instances-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-container-instances-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-container-instances/well-known/azure-container-instances-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-container-instances-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-container-instances/hosts/azure-container-instances-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/azure-container-instances-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-container-instances/vendors/azure-container-instances-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/azure-container-instances-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-container-instances/packages/azure-container-instances-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-container-instances-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-container-instances/packages/azure-container-instances-packages.yml
  title: ''
  type: Packages
  url: packages/azure-container-instances-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/azure-container-instances/plans/azure-container-instances-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-container-instances-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/azure-container-instances/rate-limits/azure-container-instances-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-container-instances-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-instances/finops/azure-container-instances-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-container-instances-finops.yml
- group: other
  href: https://artifacts.apis.io/azure-container-instances/capabilities/azure-container-instances-capability-edges.yml
  title: Azure Container Instances Business Capability Map
  type: X-CapabilityMap
  url: capabilities/azure-container-instances-capability-edges.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/azure-container-instances/agentic-access/azure-container-instances-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-container-instances-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-instances/security/azure-container-instances-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-container-instances-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-instances/security/azure-container-instances-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-container-instances-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-instances/authentication/azure-container-instances-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-container-instances-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-container-instances/scopes/azure-container-instances-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-container-instances-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/container-instances
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/container-instances/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/container-instances/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: commercial
  href: https://artifacts.apis.io/azure-container-instances/terms/azure-container-instances-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-container-instances-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-container-instances/privacy/azure-container-instances-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azure-container-instances-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azure-container-instances/eligibility/azure-container-instances-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-container-instances-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-container-instances/ai-preferences/azure-container-instances-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-container-instances-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-container-instances/data-license/azure-container-instances-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-container-instances-data-license.yml
coverage:
  checked: '2026-12-24'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/rest/api/container-instances/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-26'
description: Azure Container Instances (ACI) is the fastest and simplest way to run containers in Azure without having to manage virtual machines or adopt a higher-level orchestration service. It offers serverless containers with per-second billing, custom sizes, and seamless integration with the Azure ecosystem for burst and event-driven workloads.
examples:
- key_count: 4
  name: Azure Container Instances Azure File Volume Example
  slug: azure-container-instances-azure-file-volume-example
- key_count: 2
  name: Azure Container Instances Cached Images List Result Example
  slug: azure-container-instances-cached-images-list-result-example
- key_count: 6
  name: Azure Container Instances Capabilities Example
  slug: azure-container-instances-capabilities-example
- key_count: 2
  name: Azure Container Instances Capabilities List Result Example
  slug: azure-container-instances-capabilities-list-result-example
- key_count: 1
  name: Azure Container Instances Container Example
  slug: azure-container-instances-container-example
- key_count: 1
  name: Azure Container Instances Container Exec Example
  slug: azure-container-instances-container-exec-example
- key_count: 2
  name: Azure Container Instances Container Exec Request Example
  slug: azure-container-instances-container-exec-request-example
- key_count: 2
  name: Azure Container Instances Container Exec Response Example
  slug: azure-container-instances-container-exec-response-example
- key_count: 0
  name: Azure Container Instances Container Group Diagnostics Example
  slug: azure-container-instances-container-group-diagnostics-example
- key_count: 0
  name: Azure Container Instances Container Group Example
  slug: azure-container-instances-container-group-example
- key_count: 4
  name: Azure Container Instances Container Group Identity Example
  slug: azure-container-instances-container-group-identity-example
- key_count: 2
  name: Azure Container Instances Container Group List Result Example
  slug: azure-container-instances-container-group-list-result-example
- key_count: 1
  name: Azure Container Instances Container Group Network Profile Example
  slug: azure-container-instances-container-group-network-profile-example
- key_count: 3
  name: Azure Container Instances Container Http Get Example
  slug: azure-container-instances-container-http-get-example
- key_count: 2
  name: Azure Container Instances Container Port Example
  slug: azure-container-instances-container-port-example
- key_count: 5
  name: Azure Container Instances Container Probe Example
  slug: azure-container-instances-container-probe-example
- key_count: 6
  name: Azure Container Instances Container Properties Example
  slug: azure-container-instances-container-properties-example
- key_count: 5
  name: Azure Container Instances Container State Example
  slug: azure-container-instances-container-state-example
- key_count: 3
  name: Azure Container Instances Dns Configuration Example
  slug: azure-container-instances-dns-configuration-example
- key_count: 0
  name: Azure Container Instances Empty Dir Volume Example
  slug: azure-container-instances-empty-dir-volume-example
- key_count: 3
  name: Azure Container Instances Environment Variable Example
  slug: azure-container-instances-environment-variable-example
- key_count: 6
  name: Azure Container Instances Event Example
  slug: azure-container-instances-event-example
- key_count: 3
  name: Azure Container Instances Git Repo Volume Example
  slug: azure-container-instances-git-repo-volume-example
- key_count: 2
  name: Azure Container Instances Gpu Resource Example
  slug: azure-container-instances-gpu-resource-example
- key_count: 3
  name: Azure Container Instances Image Registry Credential Example
  slug: azure-container-instances-image-registry-credential-example
- key_count: 5
  name: Azure Container Instances Ip Address Example
  slug: azure-container-instances-ip-address-example
- key_count: 4
  name: Azure Container Instances Log Analytics Example
  slug: azure-container-instances-log-analytics-example
- key_count: 1
  name: Azure Container Instances Logs Example
  slug: azure-container-instances-logs-example
finops:
- has_sources: true
  method: derived
  name: Azure Container Instances Finops
  primary_unit: ''
  service_category: ''
  slug: azure-container-instances-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-container-instances.png
json_schemas:
- name: AzureFileVolume
  property_count: 4
  slug: azure-container-instances-azure-file-volume
- name: CachedImagesListResult
  property_count: 2
  slug: azure-container-instances-cached-images-list-result
- name: CapabilitiesListResult
  property_count: 2
  slug: azure-container-instances-capabilities-list-result
- name: Capabilities
  property_count: 6
  slug: azure-container-instances-capabilities
- name: ContainerAttachResponse
  property_count: 2
  slug: azure-container-instances-container-attach-response
- name: ContainerExecRequest
  property_count: 2
  slug: azure-container-instances-container-exec-request
- name: ContainerExecResponse
  property_count: 2
  slug: azure-container-instances-container-exec-response
- name: ContainerExec
  property_count: 1
  slug: azure-container-instances-container-exec
- name: ContainerGroupDiagnostics
  property_count: 1
  slug: azure-container-instances-container-group-diagnostics
- name: ContainerGroupIdentity
  property_count: 4
  slug: azure-container-instances-container-group-identity
- name: ContainerGroupListResult
  property_count: 2
  slug: azure-container-instances-container-group-list-result
- name: ContainerGroupNetworkProfile
  property_count: 1
  slug: azure-container-instances-container-group-network-profile
- name: ContainerGroupProfile
  property_count: 4
  slug: azure-container-instances-container-group-profile
- name: ContainerGroup
  property_count: 0
  slug: azure-container-instances-container-group
- name: ContainerGroupUpdate
  property_count: 6
  slug: azure-container-instances-container-group-update
- name: ContainerHttpGet
  property_count: 3
  slug: azure-container-instances-container-http-get
- name: ContainerPort
  property_count: 2
  slug: azure-container-instances-container-port
- name: ContainerProbe
  property_count: 7
  slug: azure-container-instances-container-probe
- name: ContainerProperties
  property_count: 9
  slug: azure-container-instances-container-properties
- name: Container
  property_count: 2
  slug: azure-container-instances-container
- name: ContainerState
  property_count: 5
  slug: azure-container-instances-container-state
- name: DnsConfiguration
  property_count: 3
  slug: azure-container-instances-dns-configuration
- name: EmptyDirVolume
  property_count: 0
  slug: azure-container-instances-empty-dir-volume
- name: EnvironmentVariable
  property_count: 3
  slug: azure-container-instances-environment-variable
- name: Event
  property_count: 6
  slug: azure-container-instances-event
- name: GitRepoVolume
  property_count: 3
  slug: azure-container-instances-git-repo-volume
- name: GpuResource
  property_count: 2
  slug: azure-container-instances-gpu-resource
- name: ImageRegistryCredential
  property_count: 3
  slug: azure-container-instances-image-registry-credential
- name: IpAddress
  property_count: 5
  slug: azure-container-instances-ip-address
- name: LogAnalytics
  property_count: 4
  slug: azure-container-instances-log-analytics
- name: Logs
  property_count: 1
  slug: azure-container-instances-logs
- name: NGroupPatch
  property_count: 5
  slug: azure-container-instances-ngroup-patch
- name: NGroup
  property_count: 5
  slug: azure-container-instances-ngroup
- name: OperationListResult
  property_count: 2
  slug: azure-container-instances-operation-list-result
- name: Resource
  property_count: 5
  slug: azure-container-instances-resource
- name: SandboxGroupAccessToken
  property_count: 3
  slug: azure-container-instances-sandbox-group-access-token
- name: SandboxGroupListResult
  property_count: 2
  slug: azure-container-instances-sandbox-group-list-result
- name: SandboxGroup
  property_count: 4
  slug: azure-container-instances-sandbox-group
- name: SandboxGroupTagsUpdate
  property_count: 2
  slug: azure-container-instances-sandbox-group-tags-update
json_structures:
- name: Azure Container Instances Azure File Volume Structure
  property_count: 4
  slug: azure-container-instances-azure-file-volume-structure
- name: Azure Container Instances Cached Images List Result Structure
  property_count: 2
  slug: azure-container-instances-cached-images-list-result-structure
- name: Azure Container Instances Capabilities List Result Structure
  property_count: 2
  slug: azure-container-instances-capabilities-list-result-structure
- name: Azure Container Instances Capabilities Structure
  property_count: 6
  slug: azure-container-instances-capabilities-structure
- name: Azure Container Instances Container Exec Request Structure
  property_count: 2
  slug: azure-container-instances-container-exec-request-structure
- name: Azure Container Instances Container Exec Response Structure
  property_count: 2
  slug: azure-container-instances-container-exec-response-structure
- name: Azure Container Instances Container Exec Structure
  property_count: 1
  slug: azure-container-instances-container-exec-structure
- name: Azure Container Instances Container Group Diagnostics Structure
  property_count: 1
  slug: azure-container-instances-container-group-diagnostics-structure
- name: Azure Container Instances Container Group Identity Structure
  property_count: 4
  slug: azure-container-instances-container-group-identity-structure
- name: Azure Container Instances Container Group List Result Structure
  property_count: 2
  slug: azure-container-instances-container-group-list-result-structure
- name: Azure Container Instances Container Group Network Profile Structure
  property_count: 1
  slug: azure-container-instances-container-group-network-profile-structure
- name: Azure Container Instances Container Group Structure
  property_count: 0
  slug: azure-container-instances-container-group-structure
- name: Azure Container Instances Container Http Get Structure
  property_count: 3
  slug: azure-container-instances-container-http-get-structure
- name: Azure Container Instances Container Port Structure
  property_count: 2
  slug: azure-container-instances-container-port-structure
- name: Azure Container Instances Container Probe Structure
  property_count: 7
  slug: azure-container-instances-container-probe-structure
- name: Azure Container Instances Container Properties Structure
  property_count: 9
  slug: azure-container-instances-container-properties-structure
- name: Azure Container Instances Container State Structure
  property_count: 5
  slug: azure-container-instances-container-state-structure
- name: Azure Container Instances Container Structure
  property_count: 2
  slug: azure-container-instances-container-structure
- name: Azure Container Instances Dns Configuration Structure
  property_count: 3
  slug: azure-container-instances-dns-configuration-structure
- name: Azure Container Instances Empty Dir Volume Structure
  property_count: 0
  slug: azure-container-instances-empty-dir-volume-structure
- name: Azure Container Instances Environment Variable Structure
  property_count: 3
  slug: azure-container-instances-environment-variable-structure
- name: Azure Container Instances Event Structure
  property_count: 6
  slug: azure-container-instances-event-structure
- name: Azure Container Instances Git Repo Volume Structure
  property_count: 3
  slug: azure-container-instances-git-repo-volume-structure
- name: Azure Container Instances Gpu Resource Structure
  property_count: 2
  slug: azure-container-instances-gpu-resource-structure
- name: Azure Container Instances Image Registry Credential Structure
  property_count: 3
  slug: azure-container-instances-image-registry-credential-structure
- name: Azure Container Instances Ip Address Structure
  property_count: 5
  slug: azure-container-instances-ip-address-structure
- name: Azure Container Instances Log Analytics Structure
  property_count: 4
  slug: azure-container-instances-log-analytics-structure
- name: Azure Container Instances Logs Structure
  property_count: 1
  slug: azure-container-instances-logs-structure
jsonld:
- class_count: 20
  name: Azure Container Instances Context
  property_count: 50
  slug: azure-container-instances-context
layout: provider
modified: '2026-05-19'
name: Azure Container Instances
nav: Providers
network: true
overview: 'Azure Container Instances publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Operations API, Subscriptions API, Sandbox Groups API, and 1 more. Tagged areas include Microsoft Azure, Cloud, Container Instances, Containers, and Microsoft.


  The Azure Container Instances catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Azure Container Instances'' developer surface includes CLI, changelog, getting-started guide, developer portal, authentication, documentation, pricing, and 43 more developer resources.'
plans:
- name: Azure Container Instances Plans Pricing
  plan_count: 0
  slug: azure-container-instances-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Azure Container Instances Rate Limits
  slug: azure-container-instances-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Container Instances — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-container-instances-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Azure Container Instances API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 8
  slug: azure-container-instances-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Azure Container Instances API Rules
  rule_count: 18
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 9
  slug: azure-container-instances-spectral-rules
scopes:
- name: Azure Container Instances Scopes
  scope_count: 1
  slug: azure-container-instances-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.71
  coverage:
    artifact_dirs: 47
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 60.1
    developer_ergonomics: 71.4
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/azure-container-instances/azure-container-instances-2026-06-20T172844.png
security:
- kind: authentication
  name: Azure Container Instances Authentication
  slug: azure-container-instances-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Container Instances Domain Security
  slug: azure-container-instances-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Container Instances Vulnerability Disclosure
  slug: azure-container-instances-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: manage-sandbox-group
  slug: azure-container-instances-manage-sandbox-group
  url: https://artifacts.apis.io/azure-container-instances/skills/azure-container-instances-manage-sandbox-group.md
- name: run-container-group
  slug: azure-container-instances-run-container-group
  url: https://artifacts.apis.io/azure-container-instances/skills/azure-container-instances-run-container-group.md
slug: azure-container-instances
tags:
- Microsoft Azure
- Cloud
- Container Instances
- Containers
- Microsoft
- Serverless
website: https://azure.microsoft.com/en-us/products/container-instances
---
