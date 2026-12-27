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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 168
  human_in_the_loop: 0
  name: Google Ads Agentic Access
  operation_count: 184
  slug: google-ads-agentic-access
  summary_line: 184 operations · 168 acting
api_count: 14
apis:
- description: JavaScript-based scripting interface for programmatically managing and querying Google Ads data directly in a browser-based IDE. Scripts enable automated changes to campaigns, ad groups, and reporting
  name: Google Ads Scripts
  slug: google-ads-scripts
- baseURL: https://datamanager.googleapis.com
  baseurl_source: declared
  description: The AdEvents API from Google Ads — 1 operation(s) for adevents.
  name: Google Ads Ad Events API
  phrasing_intents:
  - id: datamanager.adEvents.ingest
    intent: Ingest ad events for data upload
    question: How do I upload ad events into Data Manager for attribution?
  phrasing_ops: 1
  slug: google-ads-adevents-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The AudienceInsights API from Google Ads — 1 operation(s) for audienceinsights.
  name: Google Ads Audience Insights API
  phrasing_intents:
  - id: googleads.audienceInsights.listInsightsEligibleDates
    intent: List dates with audience insights data
    question: Which date ranges have audience insights data available?
  phrasing_ops: 1
  slug: google-ads-audienceinsights-api
- baseURL: https://datamanager.googleapis.com
  baseurl_source: declared
  description: The AudienceMembers API from Google Ads — 3 operation(s) for audiencemembers.
  name: Google Ads Audience Members API
  phrasing_intents:
  - id: datamanager.audienceMembers.ingest
    intent: Ingest audience members into a data manager audience
    question: How do I push audience members into a data manager audience?
  - id: datamanager.audienceMembers.removeAll
    intent: Remove all audience members from an audience
    question: How do I clear every member out of a data manager audience?
  - id: datamanager.audienceMembers.remove
    intent: Remove specific audience members
    question: How do I remove individual audience members from a data manager audience?
  phrasing_ops: 3
  slug: google-ads-audiencemembers-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The Customers API from Google Ads — 160 operation(s) for customers.
  name: Google Ads Customers API
  slug: google-ads-customers-api
- baseURL: https://datamanager.googleapis.com
  baseurl_source: declared
  description: The Events API from Google Ads — 1 operation(s) for events.
  name: Google Ads Events API
  phrasing_intents:
  - id: datamanager.events.ingest
    intent: Ingest data manager events
    question: How do I send events into Google Ads Data Manager?
  phrasing_ops: 1
  slug: google-ads-events-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The GeoTargetConstants API from Google Ads — 1 operation(s) for geotargetconstants.
  name: Google Ads Geo Target Constants API
  slug: google-ads-geotargetconstants-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The GoogleAdsFields API from Google Ads — 2 operation(s) for googleadsfields.
  name: Google Ads Google Ads Fields API
  slug: google-ads-googleadsfields-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The Incentives API from Google Ads — 1 operation(s) for incentives.
  name: Google Ads Incentives API
  slug: google-ads-incentives-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The KeywordThemeConstants API from Google Ads — 1 operation(s) for keywordthemeconstants.
  name: Google Ads Keyword Theme Constants API
  slug: google-ads-keywordthemeconstants-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The Media API from Google Ads — 1 operation(s) for media.
  name: Google Ads Media API
  slug: google-ads-media-api
- baseURL: https://datamanager.googleapis.com
  baseurl_source: declared
  description: The Users API from Google Ads — 2 operation(s) for users.
  name: Google Ads Users API
  phrasing_intents:
  - id: datamanager.users.remove
    intent: Remove users from a data manager account
    question: How do I remove users from my data manager account?
  - id: datamanager.users.ingest
    intent: Ingest users into Data Manager
    question: How do I load users into Data Manager?
  phrasing_ops: 2
  slug: google-ads-users-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:generateConversionRates API from Google Ads — 1 operation(s) for v26:generateconversionrates.
  name: Google Ads V26:generate Conversion Rates API
  phrasing_intents:
  - id: googleads.generateConversionRates
    intent: Get conversion rate suggestions for a campaign
    question: Can I get suggested conversion rates for a customer's campaign?
  phrasing_ops: 1
  slug: google-ads-v26-generateconversionrates-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listBenchmarksAvailableDates API from Google Ads — 1 operation(s) for v26:listbenchmarksavailabledates.
  name: Google Ads V26:list Benchmarks Available Dates API
  phrasing_intents:
  - id: googleads.listBenchmarksAvailableDates
    intent: List date ranges benchmarks cover
    question: Which dates can I request benchmarks for?
  phrasing_ops: 1
  slug: google-ads-v26-listbenchmarksavailabledates-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listBenchmarksLocations API from Google Ads — 1 operation(s) for v26:listbenchmarkslocations.
  name: Google Ads V26:list Benchmarks Locations API
  phrasing_intents:
  - id: googleads.listBenchmarksLocations
    intent: List benchmarkable locations
    question: Which countries and regions support benchmarks?
  phrasing_ops: 1
  slug: google-ads-v26-listbenchmarkslocations-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listBenchmarksProducts API from Google Ads — 1 operation(s) for v26:listbenchmarksproducts.
  name: Google Ads V26:list Benchmarks Products API
  phrasing_intents:
  - id: googleads.listBenchmarksProducts
    intent: List products that support benchmarks
    question: Which products can I get benchmark data for?
  phrasing_ops: 1
  slug: google-ads-v26-listbenchmarksproducts-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listBenchmarksSources API from Google Ads — 1 operation(s) for v26:listbenchmarkssources.
  name: Google Ads V26:list Benchmarks Sources API
  phrasing_intents:
  - id: googleads.listBenchmarksSources
    intent: List benchmark sources
    question: Which industry verticals and categories can I benchmark against?
  phrasing_ops: 1
  slug: google-ads-v26-listbenchmarkssources-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listPlannableLocations API from Google Ads — 1 operation(s) for v26:listplannablelocations.
  name: Google Ads V26:list Plannable Locations API
  phrasing_intents:
  - id: googleads.listPlannableLocations
    intent: List plannable locations
    question: Which countries and regions can I target in a campaign?
  phrasing_ops: 1
  slug: google-ads-v26-listplannablelocations-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listPlannableProducts API from Google Ads — 1 operation(s) for v26:listplannableproducts.
  name: Google Ads V26:list Plannable Products API
  phrasing_intents:
  - id: googleads.listPlannableProducts
    intent: List YouTube ad formats available for a location
    question: Which YouTube ad formats can I plan for a specific location?
  phrasing_ops: 1
  slug: google-ads-v26-listplannableproducts-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listPlannableUserInterests API from Google Ads — 1 operation(s) for v26:listplannableuserinterests.
  name: Google Ads V26:list Plannable User Interests API
  phrasing_intents:
  - id: googleads.listPlannableUserInterests
    intent: List user interests usable in reach forecasts
    question: Which user interests can I target in a reach forecast?
  phrasing_ops: 1
  slug: google-ads-v26-listplannableuserinterests-api
- baseURL: https://googleads.googleapis.com
  baseurl_source: declared
  description: The V26:listPlannableUserLists API from Google Ads — 1 operation(s) for v26:listplannableuserlists.
  name: Google Ads V26:list Plannable User Lists API
  phrasing_intents:
  - id: googleads.listPlannableUserLists
    intent: List user lists I can plan against
    question: Which of my user lists can I plan a reach campaign against?
  phrasing_ops: 1
  slug: google-ads-v26-listplannableuserlists-api
- baseURL: https://datamanager.googleapis.com
  baseurl_source: declared
  description: The Account Types API from Google Ads — 12 operation(s) for account types.
  name: Google Ads Account Types API
  phrasing_intents:
  - id: datamanager.accountTypes.accounts.insights.retrieve
    intent: Get insights for a user list
    question: What insights are available for a user list in a data manager account type?
  - id: datamanager.accountTypes.accounts.userLists.get
    intent: Get a user list
    question: How do I look up one user list by its ID?
  - id: datamanager.accountTypes.accounts.userLists.delete
    intent: Delete a user list
    question: Can I delete a user list from a data manager account type?
  - id: datamanager.accountTypes.accounts.userLists.patch
    intent: Update a user list
    question: How do I change the membership status of a user list?
  - id: datamanager.accountTypes.accounts.userLists.create
    intent: Create a user list
    question: How do I create a new user list in a data manager account type?
  - id: datamanager.accountTypes.accounts.userLists.list
    intent: List user lists
    question: Which user lists exist in a data manager account type?
  - id: datamanager.accountTypes.accounts.partnerLinks.create
    intent: Create a partner link
    question: How do I link a partner account to a data manager account type?
  - id: datamanager.accountTypes.accounts.partnerLinks.delete
    intent: Delete a partner link
    question: Can I unlink a partner account from a data manager account type?
  phrasing_ops: 19
  slug: google-ads-account-types-api
- baseURL: https://datamanager.googleapis.com
  baseurl_source: declared
  description: The Request Status API from Google Ads — 1 operation(s) for request status.
  name: Google Ads Request Status API
  phrasing_intents:
  - id: datamanager.requestStatus.retrieve
    intent: Check a data manager request's status
    question: Has my data manager request finished processing?
  phrasing_ops: 1
  slug: google-ads-request-status-api
artifact_total: 376
collections:
- collection_type: postman
  name: Google Ads Ad Groups API
  slug: postman-google-ads-ad-groups-api
- collection_type: postman
  name: Google Ad Groups Ads API
  slug: postman-google-ads-ads-api
- collection_type: postman
  name: Google Ads Ad Groups Bidding Strategies API
  slug: postman-google-ads-bidding-strategies-api
- collection_type: postman
  name: Google Ads Ad Groups Campaigns API
  slug: postman-google-ads-campaigns-api
- collection_type: postman
  name: Google Ads Ad Groups Customers API
  slug: postman-google-ads-customers-api
- collection_type: postman
  name: Google Ads Ad Groups Keywords API
  slug: postman-google-ads-keywords-api
- collection_type: postman
  name: Google Ads Ad Groups Reporting API
  slug: postman-google-ads-reporting-api
- collection_type: open
  name: Google Ads Ad Groups API
  slug: open-google-ads-ad-groups-api
- collection_type: open
  name: Google Ad Groups Ads API
  slug: open-google-ads-ads-api
- collection_type: open
  name: Google Ads API
  slug: open-google-ads-api-v25
- collection_type: open
  name: Google Ads API
  slug: open-google-ads-api
- collection_type: open
  name: Google Ads Ad Groups Bidding Strategies API
  slug: open-google-ads-bidding-strategies-api
- collection_type: open
  name: Google Ads Ad Groups Campaigns API
  slug: open-google-ads-campaigns-api
- collection_type: open
  name: Google Ads Ad Groups Customers API
  slug: open-google-ads-customers-api
- collection_type: open
  name: Google Ads Ad Groups Keywords API
  slug: open-google-ads-keywords-api
- collection_type: open
  name: Google Ads Ad Groups Reporting API
  slug: open-google-ads-reporting-api
common:
- group: design
  href: https://artifacts.apis.io/google-ads/rules/google-ads-rules.yml
  title: ''
  type: Spectral
  url: rules/google-ads-rules.yml
- group: design
  href: https://artifacts.apis.io/google-ads/rules/google-ads-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-ads-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-ads/vocabulary/google-ads-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-ads-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-ads/grpc/google-ads-google-ads-field-service.proto
  title: ''
  type: Protobuf
  url: grpc/google-ads-google-ads-field-service.proto
- group: other
  href: https://artifacts.apis.io/google-ads/grpc/google-ads-errors.proto
  title: ''
  type: Protobuf
  url: grpc/google-ads-errors.proto
- group: other
  href: https://artifacts.apis.io/google-ads/grpc/google-ads-customer-service.proto
  title: ''
  type: Protobuf
  url: grpc/google-ads-customer-service.proto
- group: other
  href: https://artifacts.apis.io/google-ads/grpc/google-ads-campaign-service.proto
  title: ''
  type: Protobuf
  url: grpc/google-ads-campaign-service.proto
- group: other
  href: https://artifacts.apis.io/google-ads/grpc/google-ads-ad-group-service.proto
  title: ''
  type: Protobuf
  url: grpc/google-ads-ad-group-service.proto
- group: other
  href: https://artifacts.apis.io/google-ads/hosts/google-ads-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-ads-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-ads/integrations/google-ads-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-ads-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1242415125:1793808266951534
- group: company
  title: ''
  type: Website
  url: https://ads.google.com/
- group: other
  href: https://artifacts.apis.io/google-ads/capabilities/google-ads-capability-edges.yml
  title: Google Ads Business Capability Map
  type: CapabilityMap
  url: capabilities/google-ads-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/google-ads/overlays/google-ads-api-v25-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-ads-api-v25-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-ads/overview
- group: agent
  href: https://artifacts.apis.io/google-ads/agentic-access/google-ads-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-ads-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-ads/security/google-ads-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-ads-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-ads/security/google-ads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-ads-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-ads/authentication/google-ads-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-ads-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-ads/scopes/google-ads-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-ads-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-ads-
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/google-ads/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/google-ads/api/docs/first-call/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/google-ads/api/docs/oauth/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: company
  title: ''
  type: Blog
  url: https://ads-developers.googleblog.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/google-ads/api/support
- group: build
  title: ''
  type: SDKs
  url: https://developers.google.com/google-ads/api/docs/client-libs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleads
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/google-ads-api
- group: operate
  title: ''
  type: Community
  url: https://groups.google.com/g/adwords-api
- group: start
  title: ''
  type: Console
  url: https://ads.google.com/
- group: start
  title: ''
  type: Signup
  url: https://ads.google.com/signup
- group: build
  title: ''
  type: Developer Tools
  url: https://developers.google.com/google-ads/api/docs/developer-toolkit/ai-assistant
- group: docs
  href: https://artifacts.apis.io/google-ads/json-schema/google-ads-campaign-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/google-ads-campaign-schema.json
- group: design
  href: https://artifacts.apis.io/google-ads/json-ld/google-ads-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-ads-context.jsonld
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/googleads/google-ads-mcp
- group: agent
  href: https://artifacts.apis.io/google-ads/mcp/google-ads-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-ads-mcp.yml
- group: build
  href: https://artifacts.apis.io/google-ads/mcp/google-ads-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-ads-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-ads/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/google-ads/llms/google-ads-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-ads-llms.txt
- group: build
  href: https://artifacts.apis.io/google-ads/packages/google-ads-packages.yml
  title: ''
  type: Packages
  url: packages/google-ads-packages.yml
- group: build
  href: https://artifacts.apis.io/google-ads/packages/google-ads-packages.yml
  title: ''
  type: SDKs
  url: packages/google-ads-packages.yml
- group: build
  href: https://artifacts.apis.io/google-ads/cli/google-ads-cli.yml
  title: ''
  type: CLI
  url: cli/google-ads-cli.yml
- group: design
  href: https://artifacts.apis.io/google-ads/conventions/google-ads-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-ads-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-ads/errors/google-ads-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-ads-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-ads/lifecycle/google-ads-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-ads-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-ads/lifecycle/google-ads-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-ads-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/google-ads/changelog/google-ads-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-ads-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-ads/conformance/google-ads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-ads-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-ads/data-model/google-ads-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-ads-data-model.yml
- group: start
  href: https://artifacts.apis.io/google-ads/sandbox/google-ads-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-ads-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/google-ads/plans/google-ads-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-ads-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-ads/rate-limits/google-ads-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-ads-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/google-ads/well-known/google-ads-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-ads-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-ads/well-known/google-ads-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-ads-security.txt
- group: auth
  href: https://artifacts.apis.io/google-ads/security/google-ads-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/google-ads-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/google-ads/grpc/google-ads-google-ads-service.proto
  title: ''
  type: Protobuf
  url: grpc/google-ads-google-ads-service.proto
- group: other
  href: https://artifacts.apis.io/google-ads/discovery/google-ads-api-v25-discovery.json
  title: ''
  type: Discovery
  url: discovery/google-ads-api-v25-discovery.json
- group: commercial
  href: https://artifacts.apis.io/google-ads/finops/google-ads-finops.yml
  title: ''
  type: FinOps
  url: finops/google-ads-finops.yml
- group: design
  href: https://artifacts.apis.io/google-ads/rules/google-ads-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-ads-jsonschema-spectral-rules.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/google-ads/api/reference/rpc/latest/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/google-ads/api/docs/start
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/google-ads/api/docs/sunset-dates
- group: commercial
  href: https://artifacts.apis.io/google-ads/terms/google-ads-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-ads-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-ads/eligibility/google-ads-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-ads-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-ads/data-license/google-ads-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-ads-data-license.yml
created: '2024-01-01'
description: The Google Ads API is the modern programmatic interface to Google Ads and the next generation of the AdWords API. It enables developers to interact directly with the Google Ads platform, vastly increasing the efficiency of managing large or complex Google Ads accounts and campaigns.
finops:
- has_sources: true
  method: derived
  name: Google Ads Finops
  primary_unit: ''
  service_category: ''
  slug: google-ads-finops
  template: true
image: https://www.gstatic.com/images/branding/product/1x/google_ads_64dp.png
json_schemas:
- name: Google Ads Campaign
  property_count: 29
  slug: google-ads-campaign
- name: GoogleAdsGoogleadsV25Resources__GoogleAdsField
  property_count: 14
  slug: google-ads-google-ads-googleads-v25-resources-google-ads-field
- name: GoogleAdsGoogleadsV25Services__AddBatchJobOperationsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-add-batch-job-operations-request
- name: GoogleAdsGoogleadsV25Services__AddBatchJobOperationsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-add-batch-job-operations-response
- name: GoogleAdsGoogleadsV25Services__AddOfflineUserDataJobOperationsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-add-offline-user-data-job-operations-request
- name: GoogleAdsGoogleadsV25Services__AddOfflineUserDataJobOperationsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-add-offline-user-data-job-operations-response
- name: GoogleAdsGoogleadsV25Services__AppendLeadConversationRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-append-lead-conversation-request
- name: GoogleAdsGoogleadsV25Services__AppendLeadConversationResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-append-lead-conversation-response
- name: GoogleAdsGoogleadsV25Services__ApplyIncentiveRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-apply-incentive-request
- name: GoogleAdsGoogleadsV25Services__ApplyIncentiveResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-apply-incentive-response
- name: GoogleAdsGoogleadsV25Services__ApplyRecommendationRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-apply-recommendation-request
- name: GoogleAdsGoogleadsV25Services__ApplyRecommendationResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-apply-recommendation-response
- name: GoogleAdsGoogleadsV25Services__BookCampaignsRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-book-campaigns-request
- name: GoogleAdsGoogleadsV25Services__BookCampaignsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-book-campaigns-response
- name: GoogleAdsGoogleadsV25Services__CreateAccountLinkRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-account-link-request
- name: GoogleAdsGoogleadsV25Services__CreateAccountLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-account-link-response
- name: GoogleAdsGoogleadsV25Services__CreateDataLinkRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-data-link-request
- name: GoogleAdsGoogleadsV25Services__CreateDataLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-data-link-response
- name: GoogleAdsGoogleadsV25Services__CreateOfflineUserDataJobRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-create-offline-user-data-job-request
- name: GoogleAdsGoogleadsV25Services__CreateOfflineUserDataJobResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-offline-user-data-job-response
- name: GoogleAdsGoogleadsV25Services__CreateProductLinkInvitationRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-product-link-invitation-request
- name: GoogleAdsGoogleadsV25Services__CreateProductLinkInvitationResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-product-link-invitation-response
- name: GoogleAdsGoogleadsV25Services__CreateProductLinkRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-product-link-request
- name: GoogleAdsGoogleadsV25Services__CreateProductLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-product-link-response
- name: GoogleAdsGoogleadsV25Services__CreateYouTubeVideoUploadRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-you-tube-video-upload-request
- name: GoogleAdsGoogleadsV25Services__CreateYouTubeVideoUploadResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-create-you-tube-video-upload-response
- name: GoogleAdsGoogleadsV25Services__DismissRecommendationRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-dismiss-recommendation-request
- name: GoogleAdsGoogleadsV25Services__DismissRecommendationResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-dismiss-recommendation-response
- name: GoogleAdsGoogleadsV25Services__EnablePMaxBrandGuidelinesRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-enable-pmax-brand-guidelines-request
- name: GoogleAdsGoogleadsV25Services__EnablePMaxBrandGuidelinesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-enable-pmax-brand-guidelines-response
- name: GoogleAdsGoogleadsV25Services__FetchIncentiveResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-fetch-incentive-response
- name: GoogleAdsGoogleadsV25Services__GenerateAudienceCompositionInsightsRequest
  property_count: 6
  slug: google-ads-google-ads-googleads-v25-services-generate-audience-composition-insights-request
- name: GoogleAdsGoogleadsV25Services__GenerateConversionRatesRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-generate-conversion-rates-request
- name: GoogleAdsGoogleadsV25Services__GenerateConversionRatesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-generate-conversion-rates-response
- name: GoogleAdsGoogleadsV25Services__GenerateCreatorInsightsRequest
  property_count: 8
  slug: google-ads-google-ads-googleads-v25-services-generate-creator-insights-request
- name: GoogleAdsGoogleadsV25Services__GenerateImagesRequest
  property_count: 5
  slug: google-ads-google-ads-googleads-v25-services-generate-images-request
- name: GoogleAdsGoogleadsV25Services__GenerateImagesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-generate-images-response
- name: GoogleAdsGoogleadsV25Services__GenerateKeywordIdeasRequest
  property_count: 13
  slug: google-ads-google-ads-googleads-v25-services-generate-keyword-ideas-request
- name: GoogleAdsGoogleadsV25Services__GenerateReachForecastRequest
  property_count: 10
  slug: google-ads-google-ads-googleads-v25-services-generate-reach-forecast-request
- name: GoogleAdsGoogleadsV25Services__GenerateRecommendationsRequest
  property_count: 19
  slug: google-ads-google-ads-googleads-v25-services-generate-recommendations-request
- name: GoogleAdsGoogleadsV25Services__GenerateRecommendationsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-generate-recommendations-response
- name: GoogleAdsGoogleadsV25Services__GenerateTextRequest
  property_count: 6
  slug: google-ads-google-ads-googleads-v25-services-generate-text-request
- name: GoogleAdsGoogleadsV25Services__GenerateTextResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-generate-text-response
- name: GoogleAdsGoogleadsV25Services__GenerateTrendingInsightsRequest
  property_count: 7
  slug: google-ads-google-ads-googleads-v25-services-generate-trending-insights-request
- name: GoogleAdsGoogleadsV25Services__GetSmartCampaignStatusResponse
  property_count: 6
  slug: google-ads-google-ads-googleads-v25-services-get-smart-campaign-status-response
- name: GoogleAdsGoogleadsV25Services__GraduateExperimentRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-graduate-experiment-request
- name: GoogleAdsGoogleadsV25Services__ListAudienceInsightsAttributesRequest
  property_count: 7
  slug: google-ads-google-ads-googleads-v25-services-list-audience-insights-attributes-request
- name: GoogleAdsGoogleadsV25Services__ListBatchJobResultsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-list-batch-job-results-response
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksAvailableDatesRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-available-dates-request
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksAvailableDatesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-available-dates-response
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksLocationsRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-locations-request
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksLocationsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-locations-response
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksProductsRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-products-request
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksProductsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-products-response
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksSourcesRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-sources-request
- name: GoogleAdsGoogleadsV25Services__ListBenchmarksSourcesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-benchmarks-sources-response
- name: GoogleAdsGoogleadsV25Services__ListCampaignDraftAsyncErrorsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-list-campaign-draft-async-errors-response
- name: GoogleAdsGoogleadsV25Services__ListExperimentAsyncErrorsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-list-experiment-async-errors-response
- name: GoogleAdsGoogleadsV25Services__ListInsightsEligibleDatesRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-insights-eligible-dates-request
- name: GoogleAdsGoogleadsV25Services__ListInsightsEligibleDatesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-list-insights-eligible-dates-response
- name: GoogleAdsGoogleadsV25Services__ListInvoicesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-invoices-response
- name: GoogleAdsGoogleadsV25Services__ListPaymentsAccountsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-payments-accounts-response
- name: GoogleAdsGoogleadsV25Services__ListPlannableLocationsRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-locations-request
- name: GoogleAdsGoogleadsV25Services__ListPlannableLocationsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-locations-response
- name: GoogleAdsGoogleadsV25Services__ListPlannableProductsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-products-request
- name: GoogleAdsGoogleadsV25Services__ListPlannableProductsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-products-response
- name: GoogleAdsGoogleadsV25Services__ListPlannableUserInterestsRequest
  property_count: 5
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-user-interests-request
- name: GoogleAdsGoogleadsV25Services__ListPlannableUserInterestsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-user-interests-response
- name: GoogleAdsGoogleadsV25Services__ListPlannableUserListsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-user-lists-request
- name: GoogleAdsGoogleadsV25Services__ListPlannableUserListsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-list-plannable-user-lists-response
- name: GoogleAdsGoogleadsV25Services__MoveManagerLinkRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-move-manager-link-request
- name: GoogleAdsGoogleadsV25Services__MoveManagerLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-move-manager-link-response
- name: GoogleAdsGoogleadsV25Services__MutateAccountBudgetProposalRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-account-budget-proposal-request
- name: GoogleAdsGoogleadsV25Services__MutateAccountBudgetProposalResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-account-budget-proposal-response
- name: GoogleAdsGoogleadsV25Services__MutateAccountLinkRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-account-link-request
- name: GoogleAdsGoogleadsV25Services__MutateAccountLinkResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-account-link-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAdLabelsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-ad-labels-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAdLabelsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-ad-labels-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAdsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-ads-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAdsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-ads-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAssetSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-asset-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAssetSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-asset-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAssetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-assets-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupAssetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-assets-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupBidModifiersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-bid-modifiers-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupBidModifiersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-bid-modifiers-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCriteriaRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-criteria-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCriteriaResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-criteria-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCriterionCustomizersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-criterion-customizers-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCriterionCustomizersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-criterion-customizers-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCriterionLabelsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-criterion-labels-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCriterionLabelsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-criterion-labels-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCustomizersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-customizers-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupCustomizersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-customizers-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupLabelsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-labels-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupLabelsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-group-labels-response
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-groups-request
- name: GoogleAdsGoogleadsV25Services__MutateAdGroupsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-groups-response
- name: GoogleAdsGoogleadsV25Services__MutateAdParametersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-parameters-request
- name: GoogleAdsGoogleadsV25Services__MutateAdParametersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ad-parameters-response
- name: GoogleAdsGoogleadsV25Services__MutateAdsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-ads-request
- name: GoogleAdsGoogleadsV25Services__MutateAdsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-ads-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupAssetsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-group-assets-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupAssetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-group-assets-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupListingGroupFiltersRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-group-listing-group-filters-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupListingGroupFiltersResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-group-listing-group-filters-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupSignalsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-group-signals-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupSignalsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-group-signals-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-groups-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetGroupsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-groups-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetSetAssetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-set-assets-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetSetAssetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-set-assets-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-asset-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateAssetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-assets-request
- name: GoogleAdsGoogleadsV25Services__MutateAssetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-assets-response
- name: GoogleAdsGoogleadsV25Services__MutateAudiencesRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-audiences-request
- name: GoogleAdsGoogleadsV25Services__MutateAudiencesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-audiences-response
- name: GoogleAdsGoogleadsV25Services__MutateBatchJobRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-batch-job-request
- name: GoogleAdsGoogleadsV25Services__MutateBatchJobResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-batch-job-response
- name: GoogleAdsGoogleadsV25Services__MutateBiddingDataExclusionsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-bidding-data-exclusions-request
- name: GoogleAdsGoogleadsV25Services__MutateBiddingDataExclusionsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-bidding-data-exclusions-response
- name: GoogleAdsGoogleadsV25Services__MutateBiddingSeasonalityAdjustmentsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-bidding-seasonality-adjustments-request
- name: GoogleAdsGoogleadsV25Services__MutateBiddingSeasonalityAdjustmentsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-bidding-seasonality-adjustments-response
- name: GoogleAdsGoogleadsV25Services__MutateBiddingStrategiesRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-bidding-strategies-request
- name: GoogleAdsGoogleadsV25Services__MutateBiddingStrategiesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-bidding-strategies-response
- name: GoogleAdsGoogleadsV25Services__MutateBillingSetupRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-billing-setup-request
- name: GoogleAdsGoogleadsV25Services__MutateBillingSetupResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-billing-setup-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignAssetSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-asset-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignAssetSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-asset-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignAssetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-assets-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignAssetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-assets-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignBidModifiersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-bid-modifiers-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignBidModifiersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-bid-modifiers-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignBudgetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-budgets-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignBudgetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-budgets-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignConversionGoalsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-conversion-goals-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignConversionGoalsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-conversion-goals-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignCriteriaRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-criteria-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignCriteriaResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-criteria-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignCustomizersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-customizers-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignCustomizersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-customizers-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignDraftsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-drafts-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignDraftsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-drafts-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignGoalConfigsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-goal-configs-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignGoalConfigsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-goal-configs-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignGroupsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-groups-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignGroupsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-groups-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignLabelsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-labels-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignLabelsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-labels-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignSharedSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-shared-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignSharedSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaign-shared-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateCampaignsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaigns-request
- name: GoogleAdsGoogleadsV25Services__MutateCampaignsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-campaigns-response
- name: GoogleAdsGoogleadsV25Services__MutateConversionActionsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-actions-request
- name: GoogleAdsGoogleadsV25Services__MutateConversionActionsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-actions-response
- name: GoogleAdsGoogleadsV25Services__MutateConversionCustomVariablesRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-custom-variables-request
- name: GoogleAdsGoogleadsV25Services__MutateConversionCustomVariablesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-custom-variables-response
- name: GoogleAdsGoogleadsV25Services__MutateConversionGoalCampaignConfigsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-goal-campaign-configs-request
- name: GoogleAdsGoogleadsV25Services__MutateConversionGoalCampaignConfigsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-goal-campaign-configs-response
- name: GoogleAdsGoogleadsV25Services__MutateConversionValueRuleSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-value-rule-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateConversionValueRuleSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-value-rule-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateConversionValueRulesRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-value-rules-request
- name: GoogleAdsGoogleadsV25Services__MutateConversionValueRulesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-conversion-value-rules-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomAudiencesRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-custom-audiences-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomAudiencesResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-custom-audiences-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomConversionGoalsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-custom-conversion-goals-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomConversionGoalsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-custom-conversion-goals-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomInterestsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-custom-interests-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomInterestsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-custom-interests-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerAssetSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-asset-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerAssetSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-asset-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerAssetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-assets-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerAssetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-assets-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerClientLinkRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-client-link-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerClientLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-client-link-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerConversionGoalsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-conversion-goals-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerConversionGoalsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-conversion-goals-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerCustomizersRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-customizers-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerCustomizersResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-customizers-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerLabelsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-labels-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerLabelsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-labels-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerManagerLinkRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-manager-link-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerManagerLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-manager-link-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerNegativeCriteriaRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-negative-criteria-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerNegativeCriteriaResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-negative-criteria-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerSkAdNetworkConversionValueSchemaRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-sk-ad-network-conversion-value-schema-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerSkAdNetworkConversionValueSchemaResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-sk-ad-network-conversion-value-schema-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerUserAccessInvitationRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-user-access-invitation-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerUserAccessInvitationResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-user-access-invitation-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomerUserAccessRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-user-access-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomerUserAccessResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-mutate-customer-user-access-response
- name: GoogleAdsGoogleadsV25Services__MutateCustomizerAttributesRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-customizer-attributes-request
- name: GoogleAdsGoogleadsV25Services__MutateCustomizerAttributesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-customizer-attributes-response
- name: GoogleAdsGoogleadsV25Services__MutateExperimentArmsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-experiment-arms-request
- name: GoogleAdsGoogleadsV25Services__MutateExperimentArmsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-experiment-arms-response
- name: GoogleAdsGoogleadsV25Services__MutateExperimentsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-experiments-request
- name: GoogleAdsGoogleadsV25Services__MutateExperimentsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-experiments-response
- name: GoogleAdsGoogleadsV25Services__MutateGoalsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-goals-request
- name: GoogleAdsGoogleadsV25Services__MutateGoalsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-goals-response
- name: GoogleAdsGoogleadsV25Services__MutateGoogleAdsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-google-ads-request
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanAdGroupKeywordsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-ad-group-keywords-request
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanAdGroupKeywordsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-ad-group-keywords-response
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanAdGroupsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-ad-groups-request
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanAdGroupsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-ad-groups-response
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanCampaignKeywordsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-campaign-keywords-request
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanCampaignKeywordsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-campaign-keywords-response
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanCampaignsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-campaigns-request
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlanCampaignsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plan-campaigns-response
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlansRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plans-request
- name: GoogleAdsGoogleadsV25Services__MutateKeywordPlansResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-keyword-plans-response
- name: GoogleAdsGoogleadsV25Services__MutateLabelsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-labels-request
- name: GoogleAdsGoogleadsV25Services__MutateLabelsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-labels-response
- name: GoogleAdsGoogleadsV25Services__MutateRecommendationSubscriptionRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-recommendation-subscription-request
- name: GoogleAdsGoogleadsV25Services__MutateRecommendationSubscriptionResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-recommendation-subscription-response
- name: GoogleAdsGoogleadsV25Services__MutateRemarketingActionsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-remarketing-actions-request
- name: GoogleAdsGoogleadsV25Services__MutateRemarketingActionsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-remarketing-actions-response
- name: GoogleAdsGoogleadsV25Services__MutateSharedCriteriaRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-shared-criteria-request
- name: GoogleAdsGoogleadsV25Services__MutateSharedCriteriaResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-shared-criteria-response
- name: GoogleAdsGoogleadsV25Services__MutateSharedSetsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-shared-sets-request
- name: GoogleAdsGoogleadsV25Services__MutateSharedSetsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-shared-sets-response
- name: GoogleAdsGoogleadsV25Services__MutateSmartCampaignSettingsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-mutate-smart-campaign-settings-request
- name: GoogleAdsGoogleadsV25Services__MutateSmartCampaignSettingsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-smart-campaign-settings-response
- name: GoogleAdsGoogleadsV25Services__MutateUserListCustomerTypesRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-user-list-customer-types-request
- name: GoogleAdsGoogleadsV25Services__MutateUserListCustomerTypesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-user-list-customer-types-response
- name: GoogleAdsGoogleadsV25Services__MutateUserListsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-mutate-user-lists-request
- name: GoogleAdsGoogleadsV25Services__MutateUserListsResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-mutate-user-lists-response
- name: GoogleAdsGoogleadsV25Services__PromoteCampaignDraftRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-promote-campaign-draft-request
- name: GoogleAdsGoogleadsV25Services__ProvideLeadFeedbackRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-provide-lead-feedback-request
- name: GoogleAdsGoogleadsV25Services__ProvideLeadFeedbackResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-provide-lead-feedback-response
- name: GoogleAdsGoogleadsV25Services__QuoteCampaignsRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-quote-campaigns-request
- name: GoogleAdsGoogleadsV25Services__QuoteCampaignsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-quote-campaigns-response
- name: GoogleAdsGoogleadsV25Services__RegenerateShareableLinkIdRequest
  property_count: 0
  slug: google-ads-google-ads-googleads-v25-services-regenerate-shareable-link-id-request
- name: GoogleAdsGoogleadsV25Services__RegenerateShareableLinkIdResponse
  property_count: 0
  slug: google-ads-google-ads-googleads-v25-services-regenerate-shareable-link-id-response
- name: GoogleAdsGoogleadsV25Services__RemoveAutomaticallyCreatedAssetsRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-automatically-created-assets-request
- name: GoogleAdsGoogleadsV25Services__RemoveDataLinkRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-data-link-request
- name: GoogleAdsGoogleadsV25Services__RemoveDataLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-data-link-response
- name: GoogleAdsGoogleadsV25Services__RemoveProductLinkInvitationRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-product-link-invitation-request
- name: GoogleAdsGoogleadsV25Services__RemoveProductLinkInvitationResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-product-link-invitation-response
- name: GoogleAdsGoogleadsV25Services__RemoveProductLinkRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-remove-product-link-request
- name: GoogleAdsGoogleadsV25Services__RemoveProductLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-product-link-response
- name: GoogleAdsGoogleadsV25Services__RemoveYouTubeVideoUploadRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-you-tube-video-upload-request
- name: GoogleAdsGoogleadsV25Services__RemoveYouTubeVideoUploadResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-remove-you-tube-video-upload-response
- name: GoogleAdsGoogleadsV25Services__ResolveMultiPartyAuthReviewRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-resolve-multi-party-auth-review-request
- name: GoogleAdsGoogleadsV25Services__ResolveMultiPartyAuthReviewResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-resolve-multi-party-auth-review-response
- name: GoogleAdsGoogleadsV25Services__RunOfflineUserDataJobRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-run-offline-user-data-job-request
- name: GoogleAdsGoogleadsV25Services__SearchGoogleAdsFieldsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-search-google-ads-fields-request
- name: GoogleAdsGoogleadsV25Services__SearchGoogleAdsFieldsResponse
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-search-google-ads-fields-response
- name: GoogleAdsGoogleadsV25Services__SearchGoogleAdsResponse
  property_count: 7
  slug: google-ads-google-ads-googleads-v25-services-search-google-ads-response
- name: GoogleAdsGoogleadsV25Services__SuggestGeoTargetConstantsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v25-services-suggest-geo-target-constants-request
- name: GoogleAdsGoogleadsV25Services__SuggestGeoTargetConstantsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-suggest-geo-target-constants-response
- name: GoogleAdsGoogleadsV25Services__SuggestKeywordThemeConstantsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v25-services-suggest-keyword-theme-constants-request
- name: GoogleAdsGoogleadsV25Services__SuggestKeywordThemeConstantsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-suggest-keyword-theme-constants-response
- name: GoogleAdsGoogleadsV25Services__UpdateDataLinkRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-update-data-link-request
- name: GoogleAdsGoogleadsV25Services__UpdateDataLinkResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-update-data-link-response
- name: GoogleAdsGoogleadsV25Services__UpdateProductLinkInvitationRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-update-product-link-invitation-request
- name: GoogleAdsGoogleadsV25Services__UpdateProductLinkInvitationResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-update-product-link-invitation-response
- name: GoogleAdsGoogleadsV25Services__UpdateYouTubeVideoUploadRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v25-services-update-you-tube-video-upload-request
- name: GoogleAdsGoogleadsV25Services__UpdateYouTubeVideoUploadResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v25-services-update-you-tube-video-upload-response
- name: GoogleAdsGoogleadsV26Resources__GoogleAdsField
  property_count: 14
  slug: google-ads-google-ads-googleads-v26-resources-google-ads-field
- name: GoogleAdsGoogleadsV26Services__CreateYouTubeVideoUploadRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v26-services-create-you-tube-video-upload-request
- name: GoogleAdsGoogleadsV26Services__CreateYouTubeVideoUploadResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v26-services-create-you-tube-video-upload-response
- name: GoogleAdsGoogleadsV26Services__FetchIncentiveResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v26-services-fetch-incentive-response
- name: GoogleAdsGoogleadsV26Services__GenerateConversionRatesRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v26-services-generate-conversion-rates-request
- name: GoogleAdsGoogleadsV26Services__ListBenchmarksAvailableDatesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v26-services-list-benchmarks-available-dates-response
- name: GoogleAdsGoogleadsV26Services__ListBenchmarksSourcesRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v26-services-list-benchmarks-sources-request
- name: GoogleAdsGoogleadsV26Services__ListInsightsEligibleDatesRequest
  property_count: 1
  slug: google-ads-google-ads-googleads-v26-services-list-insights-eligible-dates-request
- name: GoogleAdsGoogleadsV26Services__ListInsightsEligibleDatesResponse
  property_count: 2
  slug: google-ads-google-ads-googleads-v26-services-list-insights-eligible-dates-response
- name: GoogleAdsGoogleadsV26Services__ListPlannableProductsRequest
  property_count: 2
  slug: google-ads-google-ads-googleads-v26-services-list-plannable-products-request
- name: GoogleAdsGoogleadsV26Services__ListPlannableUserInterestsRequest
  property_count: 5
  slug: google-ads-google-ads-googleads-v26-services-list-plannable-user-interests-request
- name: GoogleAdsGoogleadsV26Services__ListPlannableUserListsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v26-services-list-plannable-user-lists-request
- name: GoogleAdsGoogleadsV26Services__SearchGoogleAdsFieldsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v26-services-search-google-ads-fields-request
- name: GoogleAdsGoogleadsV26Services__SearchGoogleAdsFieldsResponse
  property_count: 3
  slug: google-ads-google-ads-googleads-v26-services-search-google-ads-fields-response
- name: GoogleAdsGoogleadsV26Services__SuggestGeoTargetConstantsRequest
  property_count: 4
  slug: google-ads-google-ads-googleads-v26-services-suggest-geo-target-constants-request
- name: GoogleAdsGoogleadsV26Services__SuggestGeoTargetConstantsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v26-services-suggest-geo-target-constants-response
- name: GoogleAdsGoogleadsV26Services__SuggestKeywordThemeConstantsRequest
  property_count: 3
  slug: google-ads-google-ads-googleads-v26-services-suggest-keyword-theme-constants-request
- name: GoogleAdsGoogleadsV26Services__SuggestKeywordThemeConstantsResponse
  property_count: 1
  slug: google-ads-google-ads-googleads-v26-services-suggest-keyword-theme-constants-response
- name: GoogleLongrunning__CancelOperationRequest
  property_count: 0
  slug: google-ads-google-longrunning-cancel-operation-request
- name: GoogleLongrunning__ListOperationsResponse
  property_count: 3
  slug: google-ads-google-longrunning-list-operations-response
- name: GoogleLongrunning__Operation
  property_count: 5
  slug: google-ads-google-longrunning-operation
- name: GoogleLongrunning__WaitOperationRequest
  property_count: 1
  slug: google-ads-google-longrunning-wait-operation-request
- name: GoogleProtobuf__Empty
  property_count: 0
  slug: google-ads-google-protobuf-empty
- name: IngestAdEventsRequest
  property_count: 3
  slug: google-ads-ingest-ad-events-request
- name: IngestAdEventsResponse
  property_count: 0
  slug: google-ads-ingest-ad-events-response
- name: IngestAudienceMembersRequest
  property_count: 7
  slug: google-ads-ingest-audience-members-request
- name: IngestAudienceMembersResponse
  property_count: 2
  slug: google-ads-ingest-audience-members-response
- name: IngestEventsRequest
  property_count: 6
  slug: google-ads-ingest-events-request
- name: IngestEventsResponse
  property_count: 2
  slug: google-ads-ingest-events-response
- name: IngestUsersRequest
  property_count: 5
  slug: google-ads-ingest-users-request
- name: IngestUsersResponse
  property_count: 1
  slug: google-ads-ingest-users-response
- name: ListUserListGlobalLicenseCustomerInfosResponse
  property_count: 2
  slug: google-ads-list-user-list-global-license-customer-infos-response
- name: MutateAdGroupAdsRequest
  property_count: 3
  slug: google-ads-mutate-ad-group-ads-request
- name: MutateAdGroupAdsResponse
  property_count: 2
  slug: google-ads-mutate-ad-group-ads-response
- name: MutateAdGroupCriteriaRequest
  property_count: 3
  slug: google-ads-mutate-ad-group-criteria-request
- name: MutateAdGroupCriteriaResponse
  property_count: 2
  slug: google-ads-mutate-ad-group-criteria-response
- name: MutateAdGroupsRequest
  property_count: 3
  slug: google-ads-mutate-ad-groups-request
- name: MutateAdGroupsResponse
  property_count: 2
  slug: google-ads-mutate-ad-groups-response
- name: MutateBiddingStrategiesRequest
  property_count: 3
  slug: google-ads-mutate-bidding-strategies-request
- name: MutateBiddingStrategiesResponse
  property_count: 2
  slug: google-ads-mutate-bidding-strategies-response
- name: MutateCampaignBudgetsRequest
  property_count: 3
  slug: google-ads-mutate-campaign-budgets-request
- name: MutateCampaignBudgetsResponse
  property_count: 2
  slug: google-ads-mutate-campaign-budgets-response
- name: MutateCampaignsRequest
  property_count: 3
  slug: google-ads-mutate-campaigns-request
- name: MutateCampaignsResponse
  property_count: 2
  slug: google-ads-mutate-campaigns-response
- name: PartnerLink
  property_count: 7
  slug: google-ads-partner-link
- name: RemoveAllAudienceMembersRequest
  property_count: 3
  slug: google-ads-remove-all-audience-members-request
- name: RemoveAllAudienceMembersResponse
  property_count: 1
  slug: google-ads-remove-all-audience-members-response
- name: RemoveAudienceMembersRequest
  property_count: 5
  slug: google-ads-remove-audience-members-request
- name: RemoveAudienceMembersResponse
  property_count: 1
  slug: google-ads-remove-audience-members-response
- name: RemoveUsersRequest
  property_count: 5
  slug: google-ads-remove-users-request
- name: RemoveUsersResponse
  property_count: 1
  slug: google-ads-remove-users-response
- name: RetrievePartnerMatchReportResponse
  property_count: 2
  slug: google-ads-retrieve-partner-match-report-response
- name: RetrieveRequestStatusResponse
  property_count: 1
  slug: google-ads-retrieve-request-status-response
- name: SearchGoogleAdsRequest
  property_count: 6
  slug: google-ads-search-google-ads-request
- name: SearchGoogleAdsResponse
  property_count: 5
  slug: google-ads-search-google-ads-response
- name: SearchGoogleAdsStreamRequest
  property_count: 2
  slug: google-ads-search-google-ads-stream-request
- name: SearchGoogleAdsStreamResponse
  property_count: 4
  slug: google-ads-search-google-ads-stream-response
- name: UserListDirectLicense
  property_count: 10
  slug: google-ads-user-list-direct-license
- name: UserListGlobalLicense
  property_count: 8
  slug: google-ads-user-list-global-license
- name: UserList
  property_count: 14
  slug: google-ads-user-list
jsonld:
- class_count: 70
  name: Google Ads Context
  property_count: 36
  slug: google-ads-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Google's first-party Model Context Protocol server for the Google Ads API. It is a Python (FastMCP) server that Google publishes as source and installs from git; Google does not operate a hosted endpo
  name: Google Ads MCP Server
  slug: google-ads-mcp-server
modified: '2026-09-16'
name: Google Ads
nav: Providers
network: true
overview: 'Google Ads publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Ad Events API, Audience Insights API, Audience Members API, and 20 more. Tagged areas include Advertising, Campaign Management, Digital Advertising, Google, and Marketing.


  The Google Ads catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Ads'' developer surface includes authentication, developer portal, getting-started guide, engineering blog, support, Stack Overflow tag, developer console, and 62 more developer resources.'
plans:
- name: Google Ads Plans Pricing
  plan_count: 4
  slug: google-ads-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 8
  name: Google Ads Rate Limits
  slug: google-ads-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Ads — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-ads-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Ads API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 6
  slug: google-ads-rules
scopes:
- name: Google Ads Scopes
  scope_count: 1
  slug: google-ads-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 71.9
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
    base: 68.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.94
  coverage:
    artifact_dirs: 49
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 82.0
    discoverability: 76.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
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
screenshot: https://apis.io/screenshots/google-ads/google-ads-2026-06-20T182011.png
security:
- kind: authentication
  name: Google Ads Authentication
  slug: google-ads-authentication
  summary_line: oauth2 · 4 schemes
- kind: domain-security
  name: Google Ads Domain Security
  slug: google-ads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Ads Vulnerability Disclosure
  slug: google-ads-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: google-ads-bulk-mutate-batch-jobs
  slug: google-ads-bulk-mutate-batch-jobs
  url: https://artifacts.apis.io/google-ads/skills/google-ads-bulk-mutate-batch-jobs.md
- name: google-ads-launch-search-campaign
  slug: google-ads-launch-search-campaign
  url: https://artifacts.apis.io/google-ads/skills/google-ads-launch-search-campaign.md
- name: google-ads-plan-keywords
  slug: google-ads-plan-keywords
  url: https://artifacts.apis.io/google-ads/skills/google-ads-plan-keywords.md
- name: google-ads-report-performance
  slug: google-ads-report-performance
  url: https://artifacts.apis.io/google-ads/skills/google-ads-report-performance.md
- name: google-ads-upload-offline-conversions
  slug: google-ads-upload-offline-conversions
  url: https://artifacts.apis.io/google-ads/skills/google-ads-upload-offline-conversions.md
slug: google-ads
tags:
- Advertising
- Campaign Management
- Digital Advertising
- Google
- Marketing
- PPC
- Google Ads
- AdTech
website: https://ads.google.com/
---
