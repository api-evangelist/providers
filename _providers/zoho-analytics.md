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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 1
  name: Zoho Analytics Agentic Access
  operation_count: 161
  slug: zoho-analytics-agentic-access
  summary_line: 161 operations · 103 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Asynchronous operations for exporting data in bulk.
  name: Zoho Analytics Bulk Export - Asynchronous API
  slug: zoho-analytics-bulk-export-asynchronous-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Synchronous operations for exporting data.
  name: Zoho Analytics Bulk Export - Synchronous API
  slug: zoho-analytics-bulk-export-synchronous-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Asynchronous operations for importing data in bulk.
  name: Zoho Analytics Bulk Import - Asynchronous API
  slug: zoho-analytics-bulk-import-asynchronous-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Operations for importing large data files in batches.
  name: Zoho Analytics Bulk Import - Batch API
  slug: zoho-analytics-bulk-import-batch-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Synchronous operations for importing data.
  name: Zoho Analytics Bulk Import - Synchronous API
  slug: zoho-analytics-bulk-import-synchronous-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Data APIs are used to perform addition, update, deletion actions on Zoho Analytics tables.
  name: Zoho Analytics Data APIs API
  slug: zoho-analytics-data-apis-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Embed APIs let you dynamically integrate Zoho Analytics reports and dashboards into your websites and applications.
  name: Zoho Analytics Embed APIs API
  slug: zoho-analytics-embed-apis-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Metadata APIs are used to fetch information about the reporting Workspaces, tables, reports, and dashboards created in Zoho Analytics.
  name: Zoho Analytics Metadata APIs API
  slug: zoho-analytics-metadata-apis-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Modeling APIs manage workspaces, views, columns, and folders, and support copying across or within Zoho Analytics accounts.
  name: Zoho Analytics Modeling APIs API
  slug: zoho-analytics-modeling-apis-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: APIs for sharing views (reports and dashboards) with users, managing permissions, and removing sharing in Zoho Analytics.
  name: Zoho Analytics Sharing & Collaboration APIs API
  slug: zoho-analytics-sharing-collaboration-apis-api
- baseURL: https://analyticsapi.zoho.com/restapi/v2
  baseurl_source: declared
  description: Manage User APIs allow you to add, remove, activate, or deactivate users in your Zoho Analytics organization programmatically.
  name: Zoho Analytics User Management APIs API
  slug: zoho-analytics-user-management-apis-api
artifact_total: 80
collections:
- collection_type: open
  name: API Collection
  slug: open-zoho-analytics-api-common
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous API
  slug: open-zoho-analytics-bulk-export-asynchronous-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Bulk Export - Synchronous API
  slug: open-zoho-analytics-bulk-export-synchronous-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Bulk Import - Asynchronous API
  slug: open-zoho-analytics-bulk-import-asynchronous-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Bulk Import - Batch API
  slug: open-zoho-analytics-bulk-import-batch-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Bulk Import - Synchronous API
  slug: open-zoho-analytics-bulk-import-synchronous-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Data APIs API
  slug: open-zoho-analytics-data-apis-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Embed APIs API
  slug: open-zoho-analytics-embed-apis-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Metadata APIs API
  slug: open-zoho-analytics-metadata-apis-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Modeling APIs API
  slug: open-zoho-analytics-modeling-apis-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous Sharing & Collaboration APIs API
  slug: open-zoho-analytics-sharing-collaboration-apis-api
- collection_type: open
  name: Zoho Analytics Bulk Bulk Export - Asynchronous User Management APIs API
  slug: open-zoho-analytics-user-management-apis-api
common:
- group: design
  href: https://artifacts.apis.io/zoho-analytics/rules/zoho-analytics-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-analytics-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/rules/zoho-analytics-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-analytics-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/json-ld/zoho-analytics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-analytics-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-analytics/vocabulary/zoho-analytics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-analytics-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoho-analytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/data-model/zoho-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-analytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/components/zoho-analytics-components.yml
  title: ''
  type: Components
  url: components/zoho-analytics-components.yml
- group: build
  href: https://artifacts.apis.io/zoho-analytics/cli/zoho-analytics-cli.yml
  title: ''
  type: CLI
  url: cli/zoho-analytics-cli.yml
- group: operate
  href: https://artifacts.apis.io/zoho-analytics/changelog/zoho-analytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zoho-analytics-changelog.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/conventions/zoho-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-analytics-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: operate
  title: ''
  type: Deprecation
  url: https://www.zoho.com/analytics/api/v2/release-notes.html
- group: design
  href: https://artifacts.apis.io/zoho-analytics/lifecycle/zoho-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/errors/zoho-analytics-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-analytics-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/errors/zoho-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-analytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-analytics/conformance/zoho-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-analytics/llms/zoho-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-analytics-llms.txt
- group: build
  href: https://artifacts.apis.io/zoho-analytics/mcp/zoho-analytics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zoho-analytics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zoho-analytics/mcp/zoho-analytics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zoho-analytics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zoho-analytics/well-known/zoho-analytics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-analytics-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-analytics/well-known/zoho-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-analytics-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-analytics/hosts/zoho-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-analytics-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-analytics/integrations/zoho-analytics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-analytics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-analytics/vendors/zoho-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-analytics-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho-analytics/packages/zoho-analytics-packages.yml
  title: ''
  type: SDKs
  url: packages/zoho-analytics-packages.yml
- group: build
  href: https://artifacts.apis.io/zoho-analytics/packages/zoho-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-analytics-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: other
  href: https://artifacts.apis.io/zoho-analytics/capabilities/zoho-analytics-capability-edges.yml
  title: Zoho Analytics Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-analytics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zoho-analytics/agentic-access/zoho-analytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-analytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-analytics/security/zoho-analytics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-analytics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-analytics/security/zoho-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-analytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-analytics/authentication/zoho-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-analytics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-analytics/scopes/zoho-analytics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-analytics-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/analytics/
- group: docs
  title: ''
  type: APIReference
  url: https://www.zoho.com/analytics/api/v2/introduction.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/analytics/api/v2/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zohoanalytics/
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/analytics/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/analytics/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com/
- group: other
  title: ''
  type: X
  url: https://x.com/ZohoAnalytics
- group: commercial
  href: https://artifacts.apis.io/zoho-analytics/plans/zoho-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-analytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-analytics/rate-limits/zoho-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-analytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-analytics/finops/zoho-analytics-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-analytics-finops.yml
created: '2026-06-13'
description: Zoho Analytics is a business intelligence and self-service analytics platform that provides a REST API for managing workspaces, views, reports, dashboards, data import and export, and sharing analytics content. The API enables ISVs, developers, and system integrators to embed powerful reporting and analytical capabilities into their applications. It supports OAuth 2.0 authentication, regional endpoints across eight data centers, and provides SDKs for Java, C#, Python, PHP, Go, and Node.js.
examples:
- key_count: 27
  name: Zoho Analytics Examples
  slug: zoho-analytics-examples
finops:
- has_sources: false
  method: generated
  name: Zoho Analytics Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-analytics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-analytics.png
json_schemas:
- name: AddColumnConfig
  property_count: 4
  slug: zoho-analytics-add-column-config
- name: AddRowConfig
  property_count: 3
  slug: zoho-analytics-add-row-config
- name: BatchImportSuccessResponse
  property_count: 3
  slug: zoho-analytics-batch-import-success-response
- name: ChangeWorkspaceUsersRoleConfig
  property_count: 3
  slug: zoho-analytics-change-workspace-users-role-config
- name: ChangeWorkspaceUsersStatusConfig
  property_count: 3
  slug: zoho-analytics-change-workspace-users-status-config
- name: CreateAutoMLAnalysisConfig
  property_count: 8
  slug: zoho-analytics-create-auto-mlanalysis-config
- name: CreateAutoMLAnalysisDeploymentConfig
  property_count: 9
  slug: zoho-analytics-create-auto-mlanalysis-deployment-config
- name: CreateGroupConfig
  property_count: 7
  slug: zoho-analytics-create-group-config
- name: CreatePrivateUrlConfig
  property_count: 10
  slug: zoho-analytics-create-private-url-config
- name: CreateReportConfig
  property_count: 10
  slug: zoho-analytics-create-report-config
- name: CreateSimilarViewsConfig
  property_count: 4
  slug: zoho-analytics-create-similar-views-config
- name: DeleteRowsConfig
  property_count: 2
  slug: zoho-analytics-delete-rows-config
- name: ExistImportSuccessResponse
  property_count: 3
  slug: zoho-analytics-exist-import-success-response
- name: ExportJobCreationResponse
  property_count: 3
  slug: zoho-analytics-export-job-creation-response
- name: ExportJobDetailsResponse
  property_count: 3
  slug: zoho-analytics-export-job-details-response
- name: GetAutoMLAnalysisDetailsResponse
  property_count: 3
  slug: zoho-analytics-get-auto-mlanalysis-details-response
- name: GetColumnDependentsResponse
  property_count: 3
  slug: zoho-analytics-get-column-dependents-response
- name: GetDashboardsResponse
  property_count: 3
  slug: zoho-analytics-get-dashboards-response
- name: GetDatasourcesResponse
  property_count: 3
  slug: zoho-analytics-get-datasources-response
- name: GetPublishConfigurationsResponse
  property_count: 3
  slug: zoho-analytics-get-publish-configurations-response
- name: GetQueryTableDetailsResponse
  property_count: 3
  slug: zoho-analytics-get-query-table-details-response
- name: GetResourceDetailsResponse
  property_count: 3
  slug: zoho-analytics-get-resource-details-response
- name: GetSlideshowDetailsResponse
  property_count: 3
  slug: zoho-analytics-get-slideshow-details-response
- name: GetSlideshowsResponse
  property_count: 3
  slug: zoho-analytics-get-slideshows-response
- name: GetSubscriptionDetailsResponse
  property_count: 3
  slug: zoho-analytics-get-subscription-details-response
- name: GetTableMetadataResponse
  property_count: 3
  slug: zoho-analytics-get-table-metadata-response
- name: GetUsersResponse
  property_count: 3
  slug: zoho-analytics-get-users-response
- name: GetWorkspaceSharedDetailsResponse
  property_count: 3
  slug: zoho-analytics-get-workspace-shared-details-response
- name: GetWorkspaceUsersResponse
  property_count: 3
  slug: zoho-analytics-get-workspace-users-response
- name: GroupMembersConfig
  property_count: 3
  slug: zoho-analytics-group-members-config
- name: GroupMembersRemovalConfig
  property_count: 3
  slug: zoho-analytics-group-members-removal-config
- name: ImportJobCreationResponse
  property_count: 3
  slug: zoho-analytics-import-job-creation-response
- name: ImportJobDetailsResponse
  property_count: 3
  slug: zoho-analytics-import-job-details-response
- name: ImportSuccessResponse
  property_count: 3
  slug: zoho-analytics-import-success-response
- name: MakeViewsPublicConfig
  property_count: 6
  slug: zoho-analytics-make-views-public-config
- name: ShareViewsConfig
  property_count: 15
  slug: zoho-analytics-share-views-config
- name: UpdatePublishConfigurationsConfig
  property_count: 13
  slug: zoho-analytics-update-publish-configurations-config
- name: UpdateReportConfig
  property_count: 8
  slug: zoho-analytics-update-report-config
- name: UpdateRowsConfig
  property_count: 6
  slug: zoho-analytics-update-rows-config
- name: UpdateSharedDetailsConfig
  property_count: 10
  slug: zoho-analytics-update-shared-details-config
- name: Zoho Analytics API Schemas
  property_count: 0
  slug: zoho-analytics
jsonld:
- class_count: 0
  name: Zoho Analytics Context
  property_count: 0
  slug: zoho-analytics-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zoho.com requiring OAuth; 17 tools listed.
  name: Zoho Analytics MCP Server
  slug: zoho-analytics-mcp-server
modified: '2026-11-25'
name: Zoho Analytics
nav: Providers
network: true
overview: 'Zoho Analytics publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Bulk Export - Asynchronous API, Bulk Export - Synchronous API, Bulk Import - Asynchronous API, and 8 more. Tagged areas include Business Intelligence, Analytics, Dashboards, Reports, and Data Import.


  The Zoho Analytics catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zoho Analytics'' developer surface includes CLI, changelog, support, signup flow, getting-started guide, authentication, API reference, and 43 more developer resources.'
plans:
- name: Zoho Analytics Plans Pricing
  plan_count: 6
  slug: zoho-analytics-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: Zoho Analytics Rate Limits
  slug: zoho-analytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Zoho Analytics — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: zoho-analytics-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Zoho Analytics API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 10
  slug: zoho-analytics-rules
scopes:
- name: Zoho Analytics Scopes
  scope_count: 31
  slug: zoho-analytics-scopes
  summary_line: 31 scopes · authorizationCode
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.27
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 73.8
    discoverability: 90.0
    operational_transparency: 83.3
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-analytics/zoho-analytics-2026-06-20T201934.png
security:
- kind: authentication
  name: Zoho Analytics Authentication
  slug: zoho-analytics-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Analytics Domain Security
  slug: zoho-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Analytics Vulnerability Disclosure
  slug: zoho-analytics-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: zoho-analytics-export-query
  slug: zoho-analytics-export-query
  url: https://artifacts.apis.io/zoho-analytics/skills/zoho-analytics-export-query.md
- name: zoho-analytics-import-data
  slug: zoho-analytics-import-data
  url: https://artifacts.apis.io/zoho-analytics/skills/zoho-analytics-import-data.md
- name: zoho-analytics-share-view
  slug: zoho-analytics-share-view
  url: https://artifacts.apis.io/zoho-analytics/skills/zoho-analytics-share-view.md
slug: zoho-analytics
tags:
- Business Intelligence
- Analytics
- Dashboards
- Reports
- Data Import
- Data Export
- Workspace
- Visualization
- Data Visualization
website: https://www.zoho.com/analytics/
---
