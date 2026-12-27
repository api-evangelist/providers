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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Azure Resource Health Agentic Access
  operation_count: 26
  slug: azure-devops-health-agentic-access
  summary_line: 26 operations · 5 acting
api_count: 1
apis:
- description: Resource health helps you diagnose and get support when an Azure issue impacts your resources
  name: Azure DevOps Health
  slug: azure-devops-health
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailabilityStatuses API from Azure DevOps Health — 4 operation(s) for availabilitystatuses.
  name: Azure DevOps Health Availability Statuses API
  slug: azure-devops-health-availabilitystatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ChildAvailabilityStatuses API from Azure DevOps Health — 2 operation(s) for childavailabilitystatuses.
  name: Azure DevOps Health Child Availability Statuses API
  slug: azure-devops-health-childavailabilitystatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ChildResources API from Azure DevOps Health — 1 operation(s) for childresources.
  name: Azure DevOps Health Child Resources API
  slug: azure-devops-health-childresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EmergingIssues API from Azure DevOps Health — 2 operation(s) for emergingissues.
  name: Azure DevOps Health Emerging Issues API
  slug: azure-devops-health-emergingissues-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Event API from Azure DevOps Health — 5 operation(s) for event.
  name: Azure DevOps Health Event API
  slug: azure-devops-health-event-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EventImpactedResources API from Azure DevOps Health — 4 operation(s) for eventimpactedresources.
  name: Azure DevOps Health Event Impacted Resources API
  slug: azure-devops-health-eventimpactedresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Events API from Azure DevOps Health — 3 operation(s) for events.
  name: Azure DevOps Health Events API
  slug: azure-devops-health-events-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Metadata API from Azure DevOps Health — 2 operation(s) for metadata.
  name: Azure DevOps Health Metadata API
  slug: azure-devops-health-metadata-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure DevOps Health — 1 operation(s) for operations.
  name: Azure DevOps Health Operations API
  slug: azure-devops-health-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityAdvisoryImpactedResources API from Azure DevOps Health — 2 operation(s) for securityadvisoryimpactedresources.
  name: Azure DevOps Health Security Advisory Impacted Resources API
  slug: azure-devops-health-securityadvisoryimpactedresources-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/azure-devops-health/agentic-access/azure-devops-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-devops-health-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/azure-devops-health/rate-limits/azure-devops-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-devops-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/azure-devops-health/rules/azure-devops-health-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-devops-health-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-devops-health/json-ld/azure-devops-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-devops-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-devops-health/vocabulary/azure-devops-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-devops-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azure-devops-health/data-model/azure-devops-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-devops-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/azure-devops-health/conventions/azure-devops-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-devops-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/azure-devops-health/errors/azure-devops-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-devops-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-devops-health/conformance/azure-devops-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-devops-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-devops-health/llms/azure-devops-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-devops-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/azure-devops-health/well-known/azure-devops-health-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-devops-health-www-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-devops-health/well-known/azure-devops-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-devops-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-devops-health/hosts/azure-devops-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-devops-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-devops-health/vendors/azure-devops-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-devops-health-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-devops-health/packages/azure-devops-health-packages.yml
  title: ''
  type: SDKs
  url: packages/azure-devops-health-packages.yml
- group: build
  href: https://artifacts.apis.io/azure-devops-health/packages/azure-devops-health-packages.yml
  title: ''
  type: Packages
  url: packages/azure-devops-health-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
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
- group: auth
  href: https://artifacts.apis.io/azure-devops-health/scopes/azure-devops-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-devops-health-scopes.yml
- group: auth
  href: https://artifacts.apis.io/azure-devops-health/authentication/azure-devops-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-devops-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-devops-health/security/azure-devops-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-devops-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/azure-devops-health/security/azure-devops-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-devops-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/service-health/resource-health-overview
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/resourcehealth/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go.microsoft.com/fwlink/?LinkID=206977
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/request-limits-and-throttling
created: '2026-05-28'
description: Azure Resource Health is the Microsoft Azure Resource Manager API (Microsoft.ResourceHealth) that reports the current and past availability status of Azure resources, service health events, emerging issues, security advisories and impacted resources at subscription, resource group, resource and tenant scope, so you can diagnose and get support when an Azure issue impacts your resources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-devops-health.png
json_schemas:
- name: availabilityStatusListResult
  property_count: 2
  slug: azure-devops-health-availability-status-list-result
- name: availabilityStatus
  property_count: 5
  slug: azure-devops-health-availability-status
- name: emergingIssueListResult
  property_count: 2
  slug: azure-devops-health-emerging-issue-list-result
- name: emergingIssuesGetResult
  property_count: 1
  slug: azure-devops-health-emerging-issues-get-result
- name: eventImpactedResourceListResult
  property_count: 2
  slug: azure-devops-health-event-impacted-resource-list-result
- name: eventImpactedResource
  property_count: 1
  slug: azure-devops-health-event-impacted-resource
- name: event
  property_count: 1
  slug: azure-devops-health-event
- name: events
  property_count: 2
  slug: azure-devops-health-events
- name: MetadataEntityListResult
  property_count: 2
  slug: azure-devops-health-metadata-entity-list-result
- name: MetadataEntity
  property_count: 1
  slug: azure-devops-health-metadata-entity
- name: operationListResult
  property_count: 1
  slug: azure-devops-health-operation-list-result
jsonld:
- class_count: 53
  name: Azure Devops Health Context
  property_count: 122
  slug: azure-devops-health-context
layout: provider
modified: '2026-11-12'
name: Azure Resource Health
nav: Providers
network: true
overview: 'Azure Resource Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Azure DevOps Health Availability Statuses API, Azure DevOps Health Child Availability Statuses API, Azure DevOps Health Child Resources API, and 8 more. Tagged areas include Continuous Integration, Developer Tools, Public APIs, Microsoft Azure, and Microsoft.


  The Azure Resource Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Resource Health''s developer surface includes changelog, engineering blog, getting-started guide, authentication, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: Azure Resource Health Plans Pricing
  plan_count: 0
  slug: azure-devops-health-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Azure Resource Health Rate Limits
  slug: azure-devops-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Azure Resource Health API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: azure-devops-health-rules
scopes:
- name: Azure Resource Health Scopes
  scope_count: 1
  slug: azure-devops-health-scopes
  summary_line: 1 scope · implicit
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 12.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 62.8
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/azure-devops-health/azure-devops-health-2026-06-20T172851.png
security:
- kind: authentication
  name: Azure Resource Health Authentication
  slug: azure-devops-health-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Resource Health Domain Security
  slug: azure-devops-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Resource Health Vulnerability Disclosure
  slug: azure-devops-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: azure-devops-health
tags:
- Continuous Integration
- Developer Tools
- Public APIs
- Microsoft Azure
- Microsoft
- Monitoring
- Service Health
website: https://azure.microsoft.com/
---
