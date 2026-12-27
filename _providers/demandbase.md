---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Demandbase Agentic Access
  operation_count: 54
  slug: demandbase-agentic-access
  summary_line: 54 operations · 19 acting
api_count: 8
apis:
- description: Hosted remote Model Context Protocol server exposing Demandbase account, person, intent, buying-group, account-brief, global company/contact and reference capabilities to AI assistants. OAuth 2.1 auth
  name: Demandbase MCP Server
  slug: demandbase-mcp-server
- description: 'Real-time visitor identification: resolves a visitor IP address to a Demandbase company ID, firmographics and corporate hierarchy for web personalization, forms enrichment and analytics integrations. '
  name: Demandbase IP-API v3
  slug: demandbase-ip-api-v3
- baseURL: https://uapi.demandbase.com/import/v1
  baseurl_source: contract
  description: The Activities Management API from Demandbase — 3 operation(s) for activities management.
  name: Demandbase Activities Management API
  phrasing_intents:
  - id: postActivityType
    intent: Create an activity type for data import
    question: How do I define a new activity type for importing account or contact activities?
  - id: getActivityType
    intent: List activity types for data import
    question: Which activity types are configured for importing data into Demandbase?
  - id: getActivityTypeByIdentifier
    intent: Look up an activity type by identifier
    question: How do I get the details of an activity type when I only have its identifier?
  - id: putActivityTypeByActivityTypeId
    intent: Update an existing activity type
    question: How do I change the fields of an activity type I already created?
  phrasing_ops: 4
  slug: demandbase-activities-management-api
- baseURL: https://uapi.demandbase.com/data/b2b/v1
  baseurl_source: declared
  description: Asynchronous bulk jobs for high-volume data retrieval and matching.
  name: Demandbase Asynchronous (Batch) API
  phrasing_intents:
  - id: getBulkJobStatus
    intent: Check a bulk job's status
    question: Has my bulk company or contact fetch finished?
  - id: match
    intent: Enrich companies and contacts in bulk
    question: How do I enrich a list of company and contact records in one bulk request?
  - id: createBulkJob
    intent: Start a bulk company or contact export
    question: How do I export a large list of company or contact records asynchronously?
  phrasing_ops: 3
  slug: demandbase-asynchronous-batch-api-api
- baseURL: https://uapi.demandbase.com
  baseurl_source: contract
  description: The Auth API from Demandbase — 1 operation(s) for auth.
  name: Demandbase Auth API
  phrasing_intents:
  - id: postAuthV1Token
    intent: Get an access token for Demandbase APIs
    question: How do I get a bearer token to call Demandbase APIs?
  phrasing_ops: 1
  slug: demandbase-auth-api
- baseURL: https://uapi.demandbase.com/data/intent/v1
  baseurl_source: contract
  description: Retrieve company-level intent signals and research activity.
  name: Demandbase Company Intent API
  phrasing_intents:
  - id: companyIntent
    intent: Get company intent signals for keywords
    question: Which companies are showing research intent around a keyword in a date range?
  phrasing_ops: 1
  slug: demandbase-company-intent-api
- baseURL: https://uapi.demandbase.com/data/export
  baseurl_source: contract
  description: The Create Export Job API from Demandbase — 3 operation(s) for create export job.
  name: Demandbase Create Export Job API
  phrasing_intents:
  - id: createExportJob
    intent: Export accounts, opportunities or people
    question: How do I export a list of accounts from Demandbase?
  - id: fetchAccountListJob
    intent: Export an account list
    question: How do I export a saved account list?
  - id: fetchPersonListJob
    intent: Export a person list
    question: How do I export a list of company contacts as a file?
  phrasing_ops: 3
  slug: demandbase-create-export-job-api
- baseURL: https://uapi.demandbase.com
  baseurl_source: contract
  description: The Credit Usage API from Demandbase — 1 operation(s) for credit usage.
  name: Demandbase Credit Usage API
  phrasing_intents:
  - id: getCreditUsageDetails
    intent: Get credit usage for an API product
    question: How many credits have I used on a given API product?
  phrasing_ops: 1
  slug: demandbase-credit-usage-api
- baseURL: https://uapi.demandbase.demandbase.com
  baseurl_source: contract
  description: Create and manage custom sources.
  name: Demandbase Custom Sources API
  phrasing_intents:
  - id: getIntegrationV1CustomSources
    intent: List custom data sources
    question: Which custom sources are configured in Demandbase?
  - id: postIntegrationV1CustomSources
    intent: Create a custom source
    question: How do I add a custom data source with its own priority?
  - id: getIntegrationV1CustomSourcesById
    intent: Get a custom source
    question: What priority and description does a custom source have?
  - id: putIntegrationV1CustomSourcesById
    intent: Update a custom source
    question: How do I change the priority of an existing custom source?
  - id: deleteIntegrationV1CustomSourcesById
    intent: Delete a custom source
    question: How do I remove a custom data source?
  phrasing_ops: 5
  slug: demandbase-custom-sources-api
- baseURL: https://uapi.demandbase.demandbase.com
  baseurl_source: contract
  description: Configure field mappings for a source and object type.
  name: Demandbase Field Mappings API
  phrasing_intents:
  - id: getIntegrationV1CustomSourcesBySourceIdFieldMappingsByObjectType
    intent: Get a custom source's field mappings
    question: Which fields does a custom source map to for a given object type?
  - id: putIntegrationV1CustomSourcesBySourceIdFieldMappingsByObjectType
    intent: Set a custom source's field mappings
    question: How do I map fields from a custom source to an object type?
  phrasing_ops: 2
  slug: demandbase-field-mappings-api
- baseURL: https://uapi.demandbase.com/data/export
  baseurl_source: contract
  description: The Get Fields API from Demandbase — 1 operation(s) for get fields.
  name: Demandbase Get Fields API
  phrasing_intents:
  - id: fetchFields
    intent: List fields available for export
    question: Which fields can I export for a given entity type?
  phrasing_ops: 1
  slug: demandbase-get-fields-api
- baseURL: https://uapi.demandbase.com/data/export
  baseurl_source: contract
  description: The Get Job Details API from Demandbase — 2 operation(s) for get job details.
  name: Demandbase Get Job Details API
  phrasing_intents:
  - id: fetchExportJobsInfo
    intent: List submitted data export jobs
    question: Which data export jobs have I submitted?
  - id: checkExportJobStatus
    intent: Check a data export job's status
    question: Has my data export finished?
  phrasing_ops: 2
  slug: demandbase-get-job-details-api
- baseURL: https://uapi.demandbase.com/data/export
  baseurl_source: contract
  description: The Get Reference Data API from Demandbase — 2 operation(s) for get reference data.
  name: Demandbase Get Reference Data API
  phrasing_intents:
  - id: get-reference
    intent: List reference data objects
    question: Which reference data objects can I export?
  - id: get-support-object
    intent: Get fields of a reference object
    question: What fields does a given reference object have?
  phrasing_ops: 2
  slug: demandbase-get-reference-data-api
- baseURL: https://uapi.demandbase.com/import/v1
  baseurl_source: contract
  description: The Import Job API from Demandbase — 5 operation(s) for import job.
  name: Demandbase Import Job API
  phrasing_intents:
  - id: postJob
    intent: Create a data import job
    question: How do I start a bulk import of accounts or people into Demandbase?
  - id: getByEntityTypeSources
    intent: List sources for an import entity type
    question: Which file sources can I use for importing accounts?
  - id: putJobByIdData
    intent: Submit data to an import job
    question: How do I upload the actual data file to an import job?
  - id: getJobById
    intent: Check an import job's status
    question: Has my data import finished processing?
  - id: getJobs
    intent: List data import jobs
    question: Which account and person import jobs have run recently?
  phrasing_ops: 5
  slug: demandbase-import-job-api
- baseURL: https://uapi.demandbase.com/data/b2b/v1
  baseurl_source: declared
  description: Reference schemas and allowed values used by the B2B API.
  name: Demandbase Reference Tables API
  phrasing_intents:
  - id: getReferenceData
    intent: Get reference values for an object
    question: What reference values exist for a given object?
  phrasing_ops: 1
  slug: demandbase-reference-tables-api
- baseURL: https://uapi.demandbase.com/data/b2b/v1
  baseurl_source: declared
  description: Subscription creation, updates, status, alerts, and lifecycle operations.
  name: Demandbase Subscription API
  phrasing_intents:
  - id: updateSubscription
    intent: Update a subscription's entity list
    question: How do I replace the company IDs on an existing subscription?
  - id: updateSubscription_1
    intent: Create a subscription for company or person changes
    question: How do I get notified when a company's address or phone changes?
  - id: getSubscriptionEntityDetails
    intent: List the entity IDs in a subscription
    question: Which company IDs are in my subscription?
  - id: getSubscriptionAlertDetails
    intent: Get one subscription alert
    question: What changed to trigger a specific subscription alert?
  - id: getSubscriptionAlertsList
    intent: List a subscription's alerts
    question: What alerts has my subscription generated?
  - id: getSubscriptionDetails
    intent: Get a subscription's details
    question: When does my subscription next notify me?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I stop a subscription from sending notifications?
  - id: subscriptionJobsListFetch
    intent: List subscription jobs
    question: Which subscription jobs have failed recently?
  phrasing_ops: 10
  slug: demandbase-subscription-api-api
- baseURL: https://uapi.demandbase.com/data/b2b/v1
  baseurl_source: declared
  description: Synchronous company, contact, matching, news, and logo operations.
  name: Demandbase Sync API
  phrasing_intents:
  - id: contactSearch_1
    intent: Search people at companies
    question: How do I find the people at a company by name, website or job title?
  - id: companySearch_1
    intent: Search companies
    question: How do I find companies by website, ticker or industry?
  - id: contactFetch
    intent: Get a contact's details
    question: What job title and phone number does a specific contact hold?
  - id: companyFetch
    intent: Get a company's details
    question: What revenue, employee count and industry does a company have?
  - id: companyNewsCategoryFetch
    intent: Get a company's news by category
    question: What acquisitions or leadership changes has a company had recently?
  - id: companyNewsFetch
    intent: Get a company's news feed
    question: What is the latest news about a company in a general feed?
  - id: companyLogoFetch
    intent: Get a company's logo
    question: Can I download a company's logo in a specific size?
  - id: match_1
    intent: Match companies and contacts
    question: How do I match a list of companies and contacts against Demandbase?
  phrasing_ops: 8
  slug: demandbase-sync-api-api
- baseURL: https://uapi.demandbase.com
  baseurl_source: contract
  description: The User Management API from Demandbase — 3 operation(s) for user management.
  name: Demandbase User Management API
  phrasing_intents:
  - id: postAdminV1User
    intent: Create a new user
    question: How do I add a new user to my Demandbase account with permission sets?
  - id: put-users
    intent: Update an existing user
    question: How do I change the department or permission sets of a user already in my account?
  - id: getAdminV1Users
    intent: List users
    question: Which users belong to a particular department or workspace?
  - id: getAdminV1UserById
    intent: Get a user by external id
    question: How do I look up a user's details using their external id?
  - id: delete-users
    intent: Delete a user by external id
    question: How do I remove a user from my account using their external id?
  phrasing_ops: 5
  slug: demandbase-user-management-api
artifact_total: 41
asyncapis:
- description: ''
  name: Demandbase Webhooks
  slug: demandbase-webhooks
collections:
- collection_type: open
  name: Admin API
  slug: open-demandbase-admin
- collection_type: open
  name: Demandbase Auth API
  slug: open-demandbase-auth
- collection_type: open
  name: B2B API
  slug: open-demandbase-b2b
- collection_type: open
  name: Custom Sources API
  slug: open-demandbase-custom-sources
- collection_type: open
  name: Data Export API
  slug: open-demandbase-data-export
- collection_type: open
  name: Data Import API
  slug: open-demandbase-data-import
- collection_type: open
  name: Intent API
  slug: open-demandbase-intent
- collection_type: open
  name: Usage API
  slug: open-demandbase-usage
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/demandbase/overview
- group: other
  href: https://artifacts.apis.io/demandbase/capabilities/demandbase-capability-edges.yml
  title: Demandbase Business Capability Map
  type: CapabilityMap
  url: capabilities/demandbase-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.demandbase.com/
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-b2b-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-b2b-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-data-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-data-export-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-data-import-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-data-import-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-intent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-intent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-usage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-usage-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-custom-sources-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-custom-sources-overlay.yaml
- group: other
  href: https://artifacts.apis.io/demandbase/overlays/demandbase-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demandbase-auth-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/demandbase/agentic-access/demandbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demandbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/demandbase/security/demandbase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/demandbase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/demandbase/security/demandbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demandbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/demandbase/authentication/demandbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demandbase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/demandbase
- group: operate
  title: ''
  type: StatusPage
  url: https://status.demandbase.com/
- group: operate
  title: ''
  type: Support
  url: https://support.demandbase.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.demandbase.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.demandbase.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/demandbase/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Demandbase
- group: start
  title: ''
  type: Portal
  url: https://developer.demandbase.com
- group: other
  title: ''
  type: KnowledgeBase
  url: https://kb.demandbase.com/hc/en-us
- group: company
  title: ''
  type: Partners
  url: https://partners.demandbase.com/
- group: build
  title: ''
  type: Integrations
  url: https://partners.demandbase.com/t/partners/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.demandbase.com/terms-of-use/
- group: start
  title: ''
  type: Signup
  url: https://www.demandbase.com/products/data/api-integration/api-trial/
- group: design
  href: https://artifacts.apis.io/demandbase/vocabulary/demandbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/demandbase-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/demandbase/packages/demandbase-packages.yml
  title: ''
  type: Packages
  url: packages/demandbase-packages.yml
- group: build
  href: https://artifacts.apis.io/demandbase/packages/demandbase-packages.yml
  title: ''
  type: SDKs
  url: packages/demandbase-packages.yml
- group: agent
  href: https://artifacts.apis.io/demandbase/well-known/demandbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demandbase-well-known.yml
- group: agent
  href: https://artifacts.apis.io/demandbase/mcp/demandbase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demandbase-mcp.yml
- group: build
  href: https://artifacts.apis.io/demandbase/mcp/demandbase-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/demandbase-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/demandbase/llms/demandbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demandbase-llms.txt
- group: design
  href: https://artifacts.apis.io/demandbase/conformance/demandbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demandbase-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.demandbase.com/
- group: design
  href: https://artifacts.apis.io/demandbase/errors/demandbase-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/demandbase-error-codes.yml
- group: design
  href: https://artifacts.apis.io/demandbase/errors/demandbase-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/demandbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/demandbase/lifecycle/demandbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demandbase-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.demandbase.com/docs/migrating-from-legacy-tokens-to-api-keysets
- group: auth
  href: https://artifacts.apis.io/demandbase/scopes/demandbase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/demandbase-scopes.yml
- group: design
  href: https://artifacts.apis.io/demandbase/conventions/demandbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demandbase-conventions.yml
- group: operate
  href: https://artifacts.apis.io/demandbase/changelog/demandbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/demandbase-changelog.yml
- group: design
  href: https://artifacts.apis.io/demandbase/data-model/demandbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demandbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/demandbase/asyncapi/demandbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/demandbase-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/demandbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/demandbase/rate-limits/demandbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/demandbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/demandbase/plans/demandbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demandbase-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/demandbase/finops/demandbase-finops.yml
  title: ''
  type: FinOps
  url: finops/demandbase-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.demandbase.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.demandbase.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developer.demandbase.com/reference/generate_access_token
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.demandbase.com/docs/api-getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.demandbase.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.demandbase.com/products/data/api-integration/api-trial/
- group: start
  title: ''
  type: Login
  url: https://web.demandbase.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.demandbase.com/hc/en-us
- group: build
  title: ''
  type: SDK
  url: https://pypi.org/project/demandbase-sdk/
- group: operate
  title: ''
  type: Contact
  url: https://www.demandbase.com/company/contact-us/
- group: commercial
  href: https://artifacts.apis.io/demandbase/terms/demandbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/demandbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/demandbase/privacy/demandbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/demandbase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/demandbase/eligibility/demandbase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/demandbase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/demandbase/ai-preferences/demandbase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/demandbase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/demandbase/data-license/demandbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/demandbase-data-license.yml
created: '2024-01-20'
description: Demandbase is a B2B go-to-market platform that unifies account intelligence, intent data, advertising, orchestration, personalization and sales intelligence into a single pipeline engine. Its developer surface is eight OpenAPI-documented REST APIs on uapi.demandbase.com — B2B company/contact intelligence, Data Export, Data Import, Admin, Intent (beta), Usage, Custom Sources and Auth — plus a hosted, OAuth-protected Model Context Protocol server that exposes account, person, intent, buying-group and account-brief capabilities to AI assistants, an official Python SDK, and a change-subscription webhook surface.
finops:
- has_sources: true
  method: derived
  name: Demandbase Finops
  primary_unit: ''
  service_category: ''
  slug: demandbase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/demandbase.png
layout: provider
mcp_servers:
- description: Remote MCP server at gateway.demandbase.com over HTTP requiring OAuth.
  name: Demandbase MCP Server
  slug: db-mcp
modified: '2026-08-13'
name: Demandbase
nav: Providers
network: true
overview: 'Demandbase publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Activities Management API, Asynchronous (Batch) API, Auth API, and 15 more. Tagged areas include Account Based Marketing, Advertising, AI Agents, B2B Marketing, and Company Data.


  The Demandbase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Demandbase''s developer surface includes authentication, support, engineering blog, developer portal, signup flow, changelog, documentation, and 58 more developer resources.'
plans:
- name: Demandbase Plans Pricing
  plan_count: 0
  slug: demandbase-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 15
  name: Demandbase Rate Limits
  slug: demandbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Demandbase API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 9
    warn: 9
  slug: demandbase-rules
scopes:
- name: Demandbase Scopes
  scope_count: 4
  slug: demandbase-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.23
  coverage:
    artifact_dirs: 40
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 59.4
    developer_ergonomics: 65.7
    discoverability: 80.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 87.5
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/demandbase/demandbase-2026-06-20T175908.png
security:
- kind: authentication
  name: Demandbase Authentication
  slug: demandbase-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Demandbase Domain Security
  slug: demandbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Demandbase Trust Center
  slug: demandbase-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: Enrich a company and its contacts with Demandbase
  slug: demandbase-enrich-company-and-contacts
  url: https://artifacts.apis.io/demandbase/skills/demandbase-enrich-company-and-contacts.md
- name: Export Demandbase platform data
  slug: demandbase-export-platform-data
  url: https://artifacts.apis.io/demandbase/skills/demandbase-export-platform-data.md
- name: Run a bulk match or bulk retrieval job on Demandbase
  slug: demandbase-run-a-bulk-match-job
  url: https://artifacts.apis.io/demandbase/skills/demandbase-run-a-bulk-match-job.md
- name: Subscribe to Demandbase company and person changes
  slug: demandbase-subscribe-to-company-changes
  url: https://artifacts.apis.io/demandbase/skills/demandbase-subscribe-to-company-changes.md
slug: demandbase
tags:
- Account Based Marketing
- Advertising
- AI Agents
- B2B Marketing
- Company Data
- Contact Data
- Data Enrichment
- Intent Data
- MCP
- Personalization
- Sales Intelligence
- Technographics
website: https://www.demandbase.com/
---
