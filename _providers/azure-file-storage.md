---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Azure Files Agentic Access
  operation_count: 66
  slug: azure-file-storage-agentic-access
  summary_line: 66 operations · 45 acting
api_count: 5
apis:
- description: Azure Resource Manager REST API for managing storage accounts, FileService settings, and FileShare resources at the control-plane level. Authentication uses Microsoft Entra ID OAuth 2.0 bearer tokens.
  name: Azure Storage Resource Provider API (File Services / Shares)
  slug: storage-rp-api
- baseURL: https://{account}.file.core.windows.net
  baseurl_source: declared
  description: The Azure Files FileREST data-plane API (version 2027-03-07, from Microsoft's azure-rest-api-specs) for operating on shares, directories and files in a storage account over HTTPS, addressed per accoun
  name: Azure Files Azure File Storage API
  slug: azure-file-storage-azure-file-storage-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Account-level file service operations
  name: Azure Files Account API
  slug: azure-file-storage-account-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Directory operations within a share
  name: Azure Files Directories API
  slug: azure-file-storage-directories-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Directory API from Azure Files, for directory.
  name: Azure Files Directory API
  slug: azure-file-storage-directory-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The File API from Azure Files, for file.
  name: Azure Files File API
  slug: azure-file-storage-file-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: File operations
  name: Azure Files Files API
  slug: azure-file-storage-files-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Service API from Azure Files, for service.
  name: Azure Files Service API
  slug: azure-file-storage-service-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Share API from Azure Files, for share.
  name: Azure Files Share API
  slug: azure-file-storage-share-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: File share operations
  name: Azure Files Shares API
  slug: azure-file-storage-shares-api
artifact_total: 35
collections:
- collection_type: open
  name: Azure Files FileREST Account API
  slug: open-azure-file-storage-account-api
- collection_type: open
  name: Azure Files FileREST Account Directories API
  slug: open-azure-file-storage-directories-api
- collection_type: open
  name: Azure FileREST Account Files API
  slug: open-azure-file-storage-files-api
- collection_type: open
  name: Azure Files FileREST Account Shares API
  slug: open-azure-file-storage-shares-api
- collection_type: open
  name: Azure Files FileREST API
  slug: open-azure-file-storage
common:
- group: other
  href: https://artifacts.apis.io/azure-file-storage/capabilities/azure-file-storage-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/azure-file-storage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/azure-file-storage/llms/azure-file-storage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-file-storage-llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://azure.microsoft.com/en-us/get-started/
- group: operate
  href: https://artifacts.apis.io/azure-file-storage/rate-limits/azure-file-storage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-file-storage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-file-storage/plans/azure-file-storage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-file-storage-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/rules/azure-file-storage-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-file-storage-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/json-ld/azure-file-storage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-file-storage-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-file-storage/vocabulary/azure-file-storage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-file-storage-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azure-file-storage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/data-model/azure-file-storage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-file-storage-data-model.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/conventions/azure-file-storage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-file-storage-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/azure-file-storage/lifecycle/azure-file-storage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-file-storage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/errors/azure-file-storage-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-file-storage-error-codes.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/errors/azure-file-storage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-file-storage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-file-storage/conformance/azure-file-storage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-file-storage-conformance.yml
- group: auth
  href: https://artifacts.apis.io/azure-file-storage/well-known/azure-file-storage-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-file-storage-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-file-storage/well-known/azure-file-storage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-file-storage-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-file-storage/hosts/azure-file-storage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-file-storage-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-file-storage/vendors/azure-file-storage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-file-storage-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-file-storage/packages/azure-file-storage-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-file-storage-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-file-storage/packages/azure-file-storage-packages.yml
  title: ''
  type: Packages
  url: packages/azure-file-storage-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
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
  href: https://artifacts.apis.io/azure-file-storage/agentic-access/azure-file-storage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-file-storage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-file-storage/security/azure-file-storage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-file-storage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-file-storage/security/azure-file-storage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-file-storage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-file-storage/authentication/azure-file-storage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-file-storage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-file-storage/scopes/azure-file-storage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-file-storage-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/storage/files/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/storage/files/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/storage/files/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=AzureStorageBlog
- group: commercial
  href: https://artifacts.apis.io/azure-file-storage/terms/azure-file-storage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azure-file-storage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azure-file-storage/eligibility/azure-file-storage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azure-file-storage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azure-file-storage/ai-preferences/azure-file-storage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azure-file-storage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azure-file-storage/data-license/azure-file-storage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azure-file-storage-data-license.yml
created: '2026-05-11'
description: Azure Files is a fully managed cloud file share service from Microsoft Azure that provides hosted SMB and NFS file shares accessible from cloud and on-premises clients using standard file system protocols and the FileREST HTTPS API. It supports identity-based authentication via Active Directory and Microsoft Entra ID, snapshots, soft delete, and Azure File Sync for hybrid scenarios. The FileREST data-plane API uses shared key, shared access signatures (SAS), or Microsoft Entra ID OAuth 2.0 bearer tokens for authentication, while the control plane uses Azure Resource Manager.
finops:
- has_sources: true
  method: derived
  name: Azure Files Finops
  primary_unit: ''
  service_category: ''
  slug: azure-file-storage-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-file-storage.png
json_schemas:
- name: KeyInfo
  property_count: 3
  slug: azure-file-storage-key-info
- name: ListFilesAndDirectoriesSegmentResponse
  property_count: 11
  slug: azure-file-storage-list-files-and-directories-segment-response
- name: ListHandlesResponse
  property_count: 2
  slug: azure-file-storage-list-handles-response
- name: ListSharesResponse
  property_count: 6
  slug: azure-file-storage-list-shares-response
- name: ShareFileRangeList
  property_count: 3
  slug: azure-file-storage-share-file-range-list
- name: SharePermission
  property_count: 2
  slug: azure-file-storage-share-permission
- name: StorageServiceProperties
  property_count: 4
  slug: azure-file-storage-storage-service-properties
- name: UserDelegationKey
  property_count: 8
  slug: azure-file-storage-user-delegation-key
jsonld:
- class_count: 34
  name: Azure File Storage Context
  property_count: 103
  slug: azure-file-storage-context
layout: provider
modified: '2026-09-16'
name: Azure Files
nav: Providers
network: true
overview: 'Azure Files publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Azure File Storage API, Account API, Directories API, and 7 more. Tagged areas include Storage, File Storage, File Shares, NFS, and Cloud.


  The Azure Files catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Files'' developer surface includes changelog, getting-started guide, developer portal, support, authentication, documentation, pricing, and 36 more developer resources.'
plans:
- name: Azure Files Plans Pricing
  plan_count: 3
  slug: azure-file-storage-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 7
  name: Azure Files Rate Limits
  slug: azure-file-storage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Azure Files API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: azure-file-storage-rules
scopes:
- name: Azure Files Scopes
  scope_count: 1
  slug: azure-file-storage-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.84
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 57.6
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 88.9
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/azure-file-storage/azure-file-storage-2026-06-20T172902.png
security:
- kind: authentication
  name: Azure Files Authentication
  slug: azure-file-storage-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Files Domain Security
  slug: azure-file-storage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Files Vulnerability Disclosure
  slug: azure-file-storage-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: azure-file-storage-restore-deleted-share
  slug: azure-file-storage-restore-deleted-share
- name: azure-file-storage-upload-file
  slug: azure-file-storage-upload-file
slug: azure-file-storage
tags:
- Storage
- File Storage
- File Shares
- NFS
- Cloud
- Microsoft Azure
- Server Message Block
website: https://azure.microsoft.com/en-us/products/storage/files/
---
