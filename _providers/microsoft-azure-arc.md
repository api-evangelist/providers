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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Azure Arc Agentic Access
  operation_count: 79
  slug: microsoft-azure-arc-agentic-access
  summary_line: 79 operations · 37 acting
api_count: 2
apis:
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: Machines operations
  name: Azure Arc Machines API
  slug: microsoft-azure-arc-machines-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectedClusters API from Azure Arc — 4 operation(s) for connectedclusters.
  name: Azure Arc Connected Clusters API
  slug: microsoft-azure-arc-connectedclusters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The extensions API from Azure Arc — 6 operation(s) for extensions.
  name: Azure Arc Extensions API
  slug: microsoft-azure-arc-extensions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The gateways API from Azure Arc — 3 operation(s) for gateways.
  name: Azure Arc Gateways API
  slug: microsoft-azure-arc-gateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The licenseProfiles API from Azure Arc — 2 operation(s) for licenseprofiles.
  name: Azure Arc License Profiles API
  slug: microsoft-azure-arc-licenseprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The licenses API from Azure Arc — 4 operation(s) for licenses.
  name: Azure Arc Licenses API
  slug: microsoft-azure-arc-licenses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachineExtensions API from Azure Arc — 2 operation(s) for machineextensions.
  name: Azure Arc Machine Extensions API
  slug: microsoft-azure-arc-machineextensions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachineExtensions Setup API from Azure Arc — 1 operation(s) for machineextensions setup.
  name: Azure Arc MachineExtensions Setup API
  slug: microsoft-azure-arc-machineextensions-setup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachineExtensions Upgrade API from Azure Arc — 1 operation(s) for machineextensions upgrade.
  name: Azure Arc MachineExtensions Upgrade API
  slug: microsoft-azure-arc-machineextensions-upgrade-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachineNetworkProfile API from Azure Arc — 1 operation(s) for machinenetworkprofile.
  name: Azure Arc Machine Network Profile API
  slug: microsoft-azure-arc-machinenetworkprofile-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MachineRunCommands API from Azure Arc — 2 operation(s) for machineruncommands.
  name: Azure Arc Machine Run Commands API
  slug: microsoft-azure-arc-machineruncommands-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterConfiguration API from Azure Arc — 3 operation(s) for networksecurityperimeterconfiguration.
  name: Azure Arc Network Security Perimeter Configuration API
  slug: microsoft-azure-arc-networksecurityperimeterconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Arc — 2 operation(s) for privatelinkresources.
  name: Azure Arc Private Link Resources API
  slug: microsoft-azure-arc-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Settings API from Azure Arc — 1 operation(s) for settings.
  name: Azure Arc Settings API
  slug: microsoft-azure-arc-settings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Arc — 5 operation(s) for subscriptions.
  name: Azure Arc Subscriptions API
  slug: microsoft-azure-arc-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VmApplications API from Azure Arc — 3 operation(s) for vmapplications.
  name: Azure Arc Vm Applications API
  slug: microsoft-azure-arc-vmapplications-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Arc — 2 operation(s) for operations.
  name: Azure Arc Operations API
  slug: microsoft-azure-arc-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Arc — 2 operation(s) for private endpoint connections.
  name: Azure Arc Private Endpoint Connections API
  slug: microsoft-azure-arc-private-endpoint-connections-api
artifact_total: 85
collections:
- collection_type: open
  name: Azure Arc Hybrid Compute REST Machines API
  slug: open-microsoft-azure-arc-machines-api
- collection_type: open
  name: Azure Arc Hybrid Compute REST Machines Operations API
  slug: open-microsoft-azure-arc-operations-api
- collection_type: open
  name: Azure Arc Hybrid Compute REST API
  slug: open-microsoft-azure-arc
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/rules/microsoft-azure-arc-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-arc-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/json-ld/microsoft-azure-arc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-arc-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/vocabulary/microsoft-azure-arc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-arc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-arc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/data-model/microsoft-azure-arc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-arc-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-arc/cli/microsoft-azure-arc-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-arc-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-arc/changelog/microsoft-azure-arc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-arc-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/conventions/microsoft-azure-arc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-arc-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/resource-providers-and-types
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/lifecycle/microsoft-azure-arc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-arc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/errors/microsoft-azure-arc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-arc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-arc/conformance/microsoft-azure-arc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-arc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-arc/llms/microsoft-azure-arc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-arc-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-arc/well-known/microsoft-azure-arc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-arc-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-arc/well-known/microsoft-azure-arc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-arc-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-arc/hosts/microsoft-azure-arc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-arc-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-arc/vendors/microsoft-azure-arc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-arc-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-arc/packages/microsoft-azure-arc-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-arc-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-arc/packages/microsoft-azure-arc-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-arc-packages.yml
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
  href: https://artifacts.apis.io/microsoft-azure-arc/security/microsoft-azure-arc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-arc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-arc/security/microsoft-azure-arc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-arc-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-arc/plans/microsoft-azure-arc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-arc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-arc/rate-limits/microsoft-azure-arc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-arc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-arc/finops/microsoft-azure-arc-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-arc-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-arc/capabilities/microsoft-azure-arc-capability-edges.yml
  title: Azure Arc Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-arc-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-arc/agentic-access/microsoft-azure-arc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-arc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-arc/security/microsoft-azure-arc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-arc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-arc/authentication/microsoft-azure-arc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-arc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-arc/scopes/microsoft-azure-arc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-arc-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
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
  href: https://artifacts.apis.io/microsoft-azure-arc/terms/microsoft-azure-arc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-arc-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-arc/deprecation/microsoft-azure-arc-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-arc-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-arc/eligibility/microsoft-azure-arc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-arc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-arc/ai-preferences/microsoft-azure-arc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-arc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-arc/data-license/microsoft-azure-arc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-arc-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-arc/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/hybridcompute/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: start
  title: ''
  type: Login
  url: https://account.microsoft.com/
created: '2026-03-13'
description: Azure Arc is Microsoft's hybrid and multi-cloud management service that projects servers, Kubernetes clusters and other infrastructure running outside Azure into Azure Resource Manager, so they can be governed, patched, extended and monitored with Azure tooling. Its REST surface is the Hybrid Compute (Microsoft.HybridCompute) and Hybrid Kubernetes (Microsoft.Kubernetes) resource providers on management.azure.com.
finops:
- has_sources: true
  method: derived
  name: Azure Arc Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-arc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-arc.png
json_schemas:
- name: ConnectedClusterList
  property_count: 2
  slug: microsoft-azure-arc-connected-cluster-list
- name: ConnectedClusterPatch
  property_count: 2
  slug: microsoft-azure-arc-connected-cluster-patch
- name: ConnectedCluster
  property_count: 5
  slug: microsoft-azure-arc-connected-cluster
- name: CredentialResults
  property_count: 2
  slug: microsoft-azure-arc-credential-results
- name: ExtensionPublisherListResult
  property_count: 2
  slug: microsoft-azure-arc-extension-publisher-list-result
- name: ExtensionTypeListResult
  property_count: 2
  slug: microsoft-azure-arc-extension-type-list-result
- name: ExtensionValueListResult
  property_count: 2
  slug: microsoft-azure-arc-extension-value-list-result
- name: ExtensionValueListResultV2
  property_count: 2
  slug: microsoft-azure-arc-extension-value-list-result-v2
- name: ExtensionValue
  property_count: 1
  slug: microsoft-azure-arc-extension-value
- name: ExtensionValueV2
  property_count: 1
  slug: microsoft-azure-arc-extension-value-v2
- name: Gateway
  property_count: 3
  slug: microsoft-azure-arc-gateway
- name: GatewayUpdate
  property_count: 2
  slug: microsoft-azure-arc-gateway-update
- name: GatewaysListResult
  property_count: 2
  slug: microsoft-azure-arc-gateways-list-result
- name: HybridComputePrivateLinkScopeListResult
  property_count: 2
  slug: microsoft-azure-arc-hybrid-compute-private-link-scope-list-result
- name: HybridComputePrivateLinkScope
  property_count: 3
  slug: microsoft-azure-arc-hybrid-compute-private-link-scope
- name: LicenseProfile
  property_count: 3
  slug: microsoft-azure-arc-license-profile
- name: LicenseProfileUpdate
  property_count: 2
  slug: microsoft-azure-arc-license-profile-update
- name: LicenseProfilesListResult
  property_count: 2
  slug: microsoft-azure-arc-license-profiles-list-result
- name: License
  property_count: 3
  slug: microsoft-azure-arc-license
- name: LicenseUpdate
  property_count: 2
  slug: microsoft-azure-arc-license-update
- name: LicensesListResult
  property_count: 2
  slug: microsoft-azure-arc-licenses-list-result
- name: ListClusterUserCredentialProperties
  property_count: 2
  slug: microsoft-azure-arc-list-cluster-user-credential-properties
- name: MachineAssessPatchesResult
  property_count: 10
  slug: microsoft-azure-arc-machine-assess-patches-result
- name: MachineExtension
  property_count: 3
  slug: microsoft-azure-arc-machine-extension
- name: MachineExtensionUpdate
  property_count: 2
  slug: microsoft-azure-arc-machine-extension-update
- name: MachineExtensionUpgrade
  property_count: 1
  slug: microsoft-azure-arc-machine-extension-upgrade
- name: MachineExtensionsListResult
  property_count: 2
  slug: microsoft-azure-arc-machine-extensions-list-result
- name: MachineInstallPatchesParameters
  property_count: 4
  slug: microsoft-azure-arc-machine-install-patches-parameters
- name: MachineInstallPatchesResult
  property_count: 15
  slug: microsoft-azure-arc-machine-install-patches-result
- name: MachineListResult
  property_count: 2
  slug: microsoft-azure-arc-machine-list-result
- name: MachineRunCommand
  property_count: 3
  slug: microsoft-azure-arc-machine-run-command
- name: MachineRunCommandsListResult
  property_count: 2
  slug: microsoft-azure-arc-machine-run-commands-list-result
- name: Machine
  property_count: 10
  slug: microsoft-azure-arc-machine
- name: MachineUpdate
  property_count: 4
  slug: microsoft-azure-arc-machine-update
- name: NetworkProfile
  property_count: 1
  slug: microsoft-azure-arc-network-profile
- name: NetworkSecurityPerimeterConfigurationListResult
  property_count: 2
  slug: microsoft-azure-arc-network-security-perimeter-configuration-list-result
- name: NetworkSecurityPerimeterConfigurationReconcileResult
  property_count: 1
  slug: microsoft-azure-arc-network-security-perimeter-configuration-reconcile-result
- name: NetworkSecurityPerimeterConfiguration
  property_count: 1
  slug: microsoft-azure-arc-network-security-perimeter-configuration
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-arc-operation-list-result
- name: OperationList
  property_count: 2
  slug: microsoft-azure-arc-operation-list
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-arc-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 1
  slug: microsoft-azure-arc-private-endpoint-connection
- name: PrivateLinkResourceListResult
  property_count: 2
  slug: microsoft-azure-arc-private-link-resource-list-result
- name: PrivateLinkResource
  property_count: 1
  slug: microsoft-azure-arc-private-link-resource
- name: PrivateLinkScopeValidationDetails
  property_count: 3
  slug: microsoft-azure-arc-private-link-scope-validation-details
- name: Settings
  property_count: 1
  slug: microsoft-azure-arc-settings
- name: SetupExtensionRequest
  property_count: 1
  slug: microsoft-azure-arc-setup-extension-request
- name: TagsResource
  property_count: 1
  slug: microsoft-azure-arc-tags-resource
- name: VmApplication
  property_count: 3
  slug: microsoft-azure-arc-vm-application
- name: VmApplicationUpdate
  property_count: 2
  slug: microsoft-azure-arc-vm-application-update
- name: VmApplicationsListResult
  property_count: 2
  slug: microsoft-azure-arc-vm-applications-list-result
jsonld:
- class_count: 120
  name: Microsoft Azure Arc Context
  property_count: 217
  slug: microsoft-azure-arc-context
layout: provider
modified: '2026-05-19'
name: Azure Arc
nav: Providers
network: true
overview: 'Azure Arc publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Machines API, Connected Clusters API, Extensions API, and 15 more. Tagged areas include Arc, Hybrid Cloud, Kubernetes, Multi-Cloud, and Server Management.


  The Azure Arc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Arc''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, pricing, support, and 46 more developer resources.'
plans:
- name: Azure Arc Plans Pricing
  plan_count: 2
  slug: microsoft-azure-arc-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: Azure Arc Rate Limits
  slug: microsoft-azure-arc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Azure Arc API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 6
  slug: microsoft-azure-arc-rules
scopes:
- name: Azure Arc Scopes
  scope_count: 1
  slug: microsoft-azure-arc-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.6
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 61.4
    developer_ergonomics: 73.8
    discoverability: 85.7
    operational_transparency: 83.3
  previous_composite: 73.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-arc/microsoft-azure-arc-2026-06-20T185355.png
security:
- kind: authentication
  name: Azure Arc Authentication
  slug: microsoft-azure-arc-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Arc Domain Security
  slug: microsoft-azure-arc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Arc Vulnerability Disclosure
  slug: microsoft-azure-arc-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Arc Trust Center
  slug: microsoft-azure-arc-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: manage-machine-extension
  slug: microsoft-azure-arc-manage-machine-extension
  url: https://artifacts.apis.io/microsoft-azure-arc/skills/microsoft-azure-arc-manage-machine-extension.md
- name: patch-arc-machine
  slug: microsoft-azure-arc-patch-arc-machine
  url: https://artifacts.apis.io/microsoft-azure-arc/skills/microsoft-azure-arc-patch-arc-machine.md
slug: microsoft-azure-arc
tags:
- Arc
- Hybrid Cloud
- Kubernetes
- Multi-Cloud
- Server Management
website: https://www.microsoft.com/
---
