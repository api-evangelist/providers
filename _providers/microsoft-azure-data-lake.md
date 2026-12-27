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
  - rate-limits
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Azure Data Lake Storage Agentic Access
  operation_count: 39
  slug: microsoft-azure-data-lake-agentic-access
  summary_line: 39 operations · 22 acting
api_count: 3
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Accounts API from Azure Data Lake Storage — 5 operation(s) for accounts.
  name: Azure Data Lake Storage Accounts API
  slug: microsoft-azure-data-lake-accounts-api
- baseURL: https://{account}.dfs.core.windows.net/
  baseurl_source: declared
  description: The Azure Data Lake Storage REST API API from Azure Data Lake Storage — 1 operation(s) for azure data lake storage rest api.
  name: Azure Data Lake Storage Azure Data Lake Storage REST API
  slug: microsoft-azure-data-lake-azure-data-lake-storage-rest-api-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Locations API from Azure Data Lake Storage — 1 operation(s) for locations.
  name: Azure Data Lake Storage Locations API
  slug: microsoft-azure-data-lake-locations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LocationUsage API from Azure Data Lake Storage — 1 operation(s) for locationusage.
  name: Azure Data Lake Storage Location Usage API
  slug: microsoft-azure-data-lake-locationusage-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Data Lake Storage — 1 operation(s) for operations.
  name: Azure Data Lake Storage Operations API
  slug: microsoft-azure-data-lake-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TrustedIdProviders API from Azure Data Lake Storage — 2 operation(s) for trustedidproviders.
  name: Azure Data Lake Storage Trusted ID Providers API
  slug: microsoft-azure-data-lake-trustedidproviders-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkRules API from Azure Data Lake Storage — 2 operation(s) for virtualnetworkrules.
  name: Azure Data Lake Storage Virtual Network Rules API
  slug: microsoft-azure-data-lake-virtualnetworkrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Firewall Rules API from Azure Data Lake Storage — 2 operation(s) for firewall rules.
  name: Azure Data Lake Storage Firewall Rules API
  slug: microsoft-azure-data-lake-firewall-rules-api
artifact_total: 49
collections:
- collection_type: open
  name: Azure Data Lake Storage Gen2 REST Filesystems API
  slug: open-microsoft-azure-data-lake-filesystems-api
- collection_type: open
  name: Azure Data Lake Storage Gen2 REST API
  slug: open-microsoft-azure-data-lake
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-data-lake/capabilities/microsoft-azure-data-lake-capability-edges.yml
  title: Azure Data Lake Storage Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-data-lake-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/rules/microsoft-azure-data-lake-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-data-lake-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/json-ld/microsoft-azure-data-lake-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-data-lake-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/vocabulary/microsoft-azure-data-lake-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-data-lake-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-data-lake/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/data-model/microsoft-azure-data-lake-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-data-lake-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-data-lake/cli/microsoft-azure-data-lake-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-data-lake-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/conventions/microsoft-azure-data-lake-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-data-lake-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/rest/api/storageservices/versioning-for-the-azure-storage-services
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/lifecycle/microsoft-azure-data-lake-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-data-lake-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/errors/microsoft-azure-data-lake-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-data-lake-error-codes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/errors/microsoft-azure-data-lake-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-data-lake-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-data-lake/conformance/microsoft-azure-data-lake-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-data-lake-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-data-lake/llms/microsoft-azure-data-lake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-data-lake-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-data-lake/mcp/microsoft-azure-data-lake-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-data-lake-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-data-lake/mcp/microsoft-azure-data-lake-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-data-lake-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-data-lake/well-known/microsoft-azure-data-lake-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-data-lake-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-data-lake/well-known/microsoft-azure-data-lake-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-data-lake-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-data-lake/hosts/microsoft-azure-data-lake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-data-lake-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-data-lake/vendors/microsoft-azure-data-lake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-data-lake-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-data-lake/packages/microsoft-azure-data-lake-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-data-lake-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-data-lake/packages/microsoft-azure-data-lake-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-data-lake-packages.yml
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
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/mcpp/blog/marketplace-blog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.azure.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-data-lake/scopes/microsoft-azure-data-lake-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-data-lake-scopes.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-data-lake/security/microsoft-azure-data-lake-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-data-lake-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-data-lake/security/microsoft-azure-data-lake-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-data-lake-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-data-lake/plans/microsoft-azure-data-lake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-data-lake-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-data-lake/rate-limits/microsoft-azure-data-lake-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-data-lake-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-data-lake/finops/microsoft-azure-data-lake-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-data-lake-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-data-lake/agentic-access/microsoft-azure-data-lake-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-data-lake-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-data-lake/security/microsoft-azure-data-lake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-data-lake-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-data-lake/authentication/microsoft-azure-data-lake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-data-lake-authentication.yml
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
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-data-lake/terms/microsoft-azure-data-lake-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-data-lake-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-data-lake/deprecation/microsoft-azure-data-lake-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-data-lake-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-data-lake/eligibility/microsoft-azure-data-lake-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-data-lake-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-data-lake/ai-preferences/microsoft-azure-data-lake-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-data-lake-ai-preferences.yml
created: '2024-01-01'
description: Azure Data Lake Storage Gen2 REST API provides a file system interface for big data analytics workloads on Azure Blob Storage. It supports creating file systems, managing directories and files with hierarchical namespace, setting ACLs, and integrating with analytics engines.
finops:
- has_sources: false
  method: generated
  name: Azure Data Lake Storage Finops
  primary_unit: request
  service_category: API
  slug: microsoft-azure-data-lake-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-data-lake.png
json_schemas:
- name: CapabilityInformation
  property_count: 5
  slug: microsoft-azure-data-lake-capability-information
- name: CheckNameAvailabilityParameters
  property_count: 2
  slug: microsoft-azure-data-lake-check-name-availability-parameters
- name: CreateDataLakeStoreAccountParameters
  property_count: 4
  slug: microsoft-azure-data-lake-create-data-lake-store-account-parameters
- name: CreateOrUpdateFirewallRuleParameters
  property_count: 1
  slug: microsoft-azure-data-lake-create-or-update-firewall-rule-parameters
- name: CreateOrUpdateTrustedIdProviderParameters
  property_count: 1
  slug: microsoft-azure-data-lake-create-or-update-trusted-id-provider-parameters
- name: CreateOrUpdateVirtualNetworkRuleParameters
  property_count: 1
  slug: microsoft-azure-data-lake-create-or-update-virtual-network-rule-parameters
- name: DataLakeStoreAccountListResult
  property_count: 2
  slug: microsoft-azure-data-lake-data-lake-store-account-list-result
- name: DataLakeStoreAccount
  property_count: 7
  slug: microsoft-azure-data-lake-data-lake-store-account
- name: FileSystemList
  property_count: 1
  slug: microsoft-azure-data-lake-file-system-list
- name: FirewallRuleListResult
  property_count: 2
  slug: microsoft-azure-data-lake-firewall-rule-list-result
- name: FirewallRule
  property_count: 4
  slug: microsoft-azure-data-lake-firewall-rule
- name: ListBlobsHierarchySegmentResponse
  property_count: 8
  slug: microsoft-azure-data-lake-list-blobs-hierarchy-segment-response
- name: NameAvailabilityInformation
  property_count: 3
  slug: microsoft-azure-data-lake-name-availability-information
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-data-lake-operation-list-result
- name: PathList
  property_count: 1
  slug: microsoft-azure-data-lake-path-list
- name: SetAccessControlRecursiveResponse
  property_count: 4
  slug: microsoft-azure-data-lake-set-access-control-recursive-response
- name: TrustedIdProviderListResult
  property_count: 2
  slug: microsoft-azure-data-lake-trusted-id-provider-list-result
- name: TrustedIdProvider
  property_count: 4
  slug: microsoft-azure-data-lake-trusted-id-provider
- name: UpdateDataLakeStoreAccountParameters
  property_count: 2
  slug: microsoft-azure-data-lake-update-data-lake-store-account-parameters
- name: UpdateFirewallRuleParameters
  property_count: 1
  slug: microsoft-azure-data-lake-update-firewall-rule-parameters
- name: UpdateTrustedIdProviderParameters
  property_count: 1
  slug: microsoft-azure-data-lake-update-trusted-id-provider-parameters
- name: UpdateVirtualNetworkRuleParameters
  property_count: 1
  slug: microsoft-azure-data-lake-update-virtual-network-rule-parameters
- name: UsageListResult
  property_count: 1
  slug: microsoft-azure-data-lake-usage-list-result
- name: VirtualNetworkRuleListResult
  property_count: 2
  slug: microsoft-azure-data-lake-virtual-network-rule-list-result
- name: VirtualNetworkRule
  property_count: 4
  slug: microsoft-azure-data-lake-virtual-network-rule
jsonld:
- class_count: 12
  name: Microsoft Azure Data Lake Context
  property_count: 67
  slug: microsoft-azure-data-lake-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 8 tools listed.
  name: Azure MCP Server (Storage tools)
  slug: azure-mcp-server-storage-tools
modified: '2026-05-19'
name: Azure Data Lake Storage
nav: Providers
network: true
overview: 'Azure Data Lake Storage publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Azure Data Lake Storage REST API, Locations API, and 5 more. Tagged areas include Analytics, Big Data, Data Lake, and Hierarchical Storage.


  The Azure Data Lake Storage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Data Lake Storage''s developer surface includes CLI, changelog, engineering blog, getting-started guide, documentation, authentication, developer portal, and 43 more developer resources.'
plans:
- name: Azure Data Lake Storage Plans Pricing
  plan_count: 4
  slug: microsoft-azure-data-lake-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Azure Data Lake Storage Rate Limits
  slug: microsoft-azure-data-lake-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Azure Data Lake Storage API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 8
  slug: microsoft-azure-data-lake-rules
scopes:
- name: Azure Data Lake Storage Scopes
  scope_count: 2
  slug: microsoft-azure-data-lake-scopes
  summary_line: 2 scopes · implicit
score:
  band: exemplar
  composite: 69.3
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
    base: 63.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.31
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 73.8
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 87.5
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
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
screenshot: https://apis.io/screenshots/microsoft-azure-data-lake/microsoft-azure-data-lake-2026-06-20T185410.png
security:
- kind: authentication
  name: Azure Data Lake Storage Authentication
  slug: microsoft-azure-data-lake-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Azure Data Lake Storage Domain Security
  slug: microsoft-azure-data-lake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Data Lake Storage Vulnerability Disclosure
  slug: microsoft-azure-data-lake-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Data Lake Storage Trust Center
  slug: microsoft-azure-data-lake-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: set-data-lake-access-control
  slug: microsoft-azure-data-lake-manage-acl
  url: https://artifacts.apis.io/microsoft-azure-data-lake/skills/microsoft-azure-data-lake-manage-acl.md
- name: upload-file-to-data-lake
  slug: microsoft-azure-data-lake-upload-file
  url: https://artifacts.apis.io/microsoft-azure-data-lake/skills/microsoft-azure-data-lake-upload-file.md
slug: microsoft-azure-data-lake
tags:
- Analytics
- Big Data
- Data Lake
- Hierarchical Storage
website: https://www.microsoft.com/
---
