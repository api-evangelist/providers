---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Google Search Console Agentic Access
  operation_count: 13
  slug: google-search-console-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 2
apis:
- baseURL: https://searchconsole.googleapis.com
  baseurl_source: declared
  description: Submit and manage sitemaps and sitemap indexes for your site. List submitted sitemaps, check their processing status, submit new sitemaps, and delete previously submitted sitemaps.
  name: Google Search Console Sitemaps API
  phrasing_intents:
  - id: webmasters.sitemaps.submit
    intent: Submit or resubmit a sitemap
    question: How do I tell Google about a new sitemap for my site?
  - id: webmasters.sitemaps.get
    intent: Check the status of one sitemap
    question: Did Google report errors or warnings when it processed my sitemap?
  - id: webmasters.sitemaps.delete
    intent: Remove a sitemap from Search Console
    question: How do I remove an old sitemap from my Search Console list?
  - id: webmasters.sitemaps.list
    intent: List the sitemaps submitted for a site
    question: Which sitemaps has Google picked up for my site, including ones found through robots.txt?
  phrasing_ops: 4
  slug: google-search-console-sitemaps-api
- baseURL: https://searchconsole.googleapis.com
  baseurl_source: declared
  description: Manage site-level access and verification. List verified sites, get details about a specific site, add new sites, and remove sites from your Search Console account.
  name: Google Search Console Sites API
  phrasing_intents:
  - id: webmasters.sites.get
    intent: Check my permission level on a site
    question: What permission level do I have on a particular Search Console property?
  - id: webmasters.sites.delete
    intent: Remove a site from Search Console
    question: How can I take a property off my Search Console site list?
  - id: webmasters.sites.add
    intent: Add a site to Search Console
    question: How do I add a new website or domain property to my Search Console account?
  - id: webmasters.sites.list
    intent: List my Search Console properties
    question: Which websites do I have access to in Search Console?
  phrasing_ops: 4
  slug: google-search-console-sites-api
- baseURL: https://searchconsole.googleapis.com
  baseurl_source: declared
  description: The Search Console Searchanalytics API from Google Search Console — 1 operation(s) for search console searchanalytics.
  name: Google Search Console Search Console Searchanalytics API
  phrasing_intents:
  - id: webmasters.searchanalytics.query
    intent: Query search performance data
    question: How do I pull clicks and impressions for my site from Search Console?
  phrasing_ops: 1
  slug: google-search-console-searchanalytics-api
- baseURL: https://searchconsole.googleapis.com
  baseurl_source: declared
  description: The UrlInspection API from Google Search Console — 1 operation(s) for urlinspection.
  name: Google Search Console URL Inspection API
  phrasing_intents:
  - id: searchconsole.urlInspection.index.inspect
    intent: Inspect a URL's index status
    question: Is my page indexed in Google Search?
  phrasing_ops: 1
  slug: google-search-console-urlinspection-api
- baseURL: https://searchconsole.googleapis.com
  baseurl_source: declared
  description: The UrlTestingTools API from Google Search Console — 1 operation(s) for urltestingtools.
  name: Google Search Console URL Testing Tools API
  slug: google-search-console-urltestingtools-api
artifact_total: 119
collections:
- collection_type: postman
  name: Google Search Console Search Analytics API
  slug: postman-google-search-console-search-analytics-api
- collection_type: postman
  name: Google Search Console Search Analytics Sitemaps API
  slug: postman-google-search-console-sitemaps-api
- collection_type: postman
  name: Google Search Console Search Analytics Sites API
  slug: postman-google-search-console-sites-api
- collection_type: postman
  name: Google Search Console Search Analytics URL Inspection API
  slug: postman-google-search-console-url-inspection-api
- collection_type: open
  name: Google Search Console API
  slug: open-google-search-console-api
- collection_type: open
  name: Google Web Search Indexing API
  slug: open-google-search-console-indexing-api
- collection_type: open
  name: Google Search Console Search Analytics API
  slug: open-google-search-console-search-analytics-api
- collection_type: open
  name: Google Search Console Search Analytics Sitemaps API
  slug: open-google-search-console-sitemaps-api
- collection_type: open
  name: Google Search Console Search Analytics Sites API
  slug: open-google-search-console-sites-api
- collection_type: open
  name: Google Search Console Search Analytics URL Inspection API
  slug: open-google-search-console-url-inspection-api
- collection_type: open
  name: Google Search Console URL Testing Tools API
  slug: open-google-search-console-url-testing-tools-api
common:
- group: other
  href: https://artifacts.apis.io/google-search-console/overlays/google-search-console-url-inspection-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-search-console-url-inspection-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-search-console/overlays/google-search-console-search-analytics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-search-console-search-analytics-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/google-search-console/mcp/google-search-console-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-search-console-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/rules/google-search-console-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-search-console-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/rules/google-search-console-rules.yml
  title: ''
  type: Spectral
  url: rules/google-search-console-rules.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/rules/google-search-console-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-search-console-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/vocabulary/google-search-console-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-search-console-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/google-search-console/lifecycle/google-search-console-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-search-console-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/google-search-console/hosts/google-search-console-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-search-console-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-search-console/integrations/google-search-console-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-search-console-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-search-console/capabilities/google-search-console-capability-edges.yml
  title: Google Search Console Business Capability Map
  type: CapabilityMap
  url: capabilities/google-search-console-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/google-search-console/overlays/google-search-console-url-testing-tools-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-search-console-url-testing-tools-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-search-console/overlays/google-search-console-indexing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-search-console-indexing-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/google-search-console/packages/google-search-console-packages.yml
  title: ''
  type: Packages
  url: packages/google-search-console-packages.yml
- group: build
  href: https://artifacts.apis.io/google-search-console/packages/google-search-console-packages.yml
  title: First-party client libraries with published versions and release dates
  type: SDKs
  url: packages/google-search-console-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-search-console/well-known/google-search-console-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-search-console-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-search-console/well-known/google-search-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-search-console-security.txt
- group: auth
  href: https://artifacts.apis.io/google-search-console/security/google-search-console-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/google-search-console-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/google-search-console/mcp/google-search-console-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-search-console-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-search-console/llms/google-search-console-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-search-console-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-search-console/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/conformance/google-search-console-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-search-console-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/errors/google-search-console-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-search-console-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/lifecycle/google-search-console-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-search-console-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/conventions/google-search-console-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-search-console-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/data-model/google-search-console-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-search-console-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-search-console/changelog/google-search-console-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-search-console-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/google-search-console/plans/google-search-console-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-search-console-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-search-console/rate-limits/google-search-console-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-search-console-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-search-console/finops/google-search-console-finops.yml
  title: ''
  type: FinOps
  url: finops/google-search-console-finops.yml
- group: design
  href: https://artifacts.apis.io/google-search-console/rules/google-search-console-jsonschema-spectral-rules.yml
  title: JSON Schema Spectral Rules
  type: SpectralRules
  url: rules/google-search-console-jsonschema-spectral-rules.yml
- group: operate
  title: Google Search Status Dashboard
  type: StatusPage
  url: https://status.search.google.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/webmaster-tools
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/webmaster-tools/v1/api_reference_index
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/webmaster-tools/v1/quickstart/quickstart-python
- group: commercial
  title: Usage limits (the API is free; quotas are the constraint)
  type: Pricing
  url: https://developers.google.com/webmaster-tools/limits
- group: start
  title: ''
  type: SignUp
  url: https://search.google.com/search-console/welcome
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-search-console/overview
- group: agent
  href: https://artifacts.apis.io/google-search-console/agentic-access/google-search-console-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-search-console-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-search-console/security/google-search-console-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-search-console-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-search-console/security/google-search-console-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-search-console-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-search-console/authentication/google-search-console-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-search-console-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-search-console/scopes/google-search-console-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-search-console-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: company
  title: ''
  type: Blog
  url: https://developers.googleblog.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://developers.googleblog.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: auth
  title: OAuth 2.0 Scopes
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2/scopes
- group: build
  title: API Client Libraries
  type: SDKs
  url: https://developers.google.com/api-client-library
- group: company
  title: Google Search Central Blog
  type: Blog
  url: https://developers.google.com/search/updates
- group: operate
  title: Search Console Help
  type: Support
  url: https://support.google.com/webmasters/
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-search-console/rules/google-search-console-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-search-console-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/google-search-console/terms/google-search-console-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-search-console-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-search-console/privacy/google-search-console-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-search-console-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-search-console/eligibility/google-search-console-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-search-console-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-search-console/ai-preferences/google-search-console-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-search-console-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-search-console/data-license/google-search-console-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-search-console-data-license.yml
created: '2024-01-01'
description: 'Google Search Console gives site owners programmatic access to how their site appears in Google Search. Three separately versioned Google APIs make up the surface: the Search Console API for search analytics, sitemaps, site management and URL inspection; the URL Testing Tools API for the mobile-friendly test; and the Web Search Indexing API for telling Google that a page was published, updated or removed. All three are free of charge, authenticate with Google OAuth 2.0 against accounts.google.com, are authorized per verified property rather than per Cloud project, and are described by Google Discovery documents rather than a published OpenAPI.'
examples:
- key_count: 2
  name: Google Search Console Detected Items Example
  slug: google-search-console-detected-items-example
- key_count: 3
  name: Google Search Console Dimension Filter Example
  slug: google-search-console-dimension-filter-example
- key_count: 2
  name: Google Search Console Dimension Filter Group Example
  slug: google-search-console-dimension-filter-group-example
- key_count: 1
  name: Google Search Console Error Example
  slug: google-search-console-error-example
- key_count: 11
  name: Google Search Console Index Status Inspection Result Example
  slug: google-search-console-index-status-inspection-result-example
- key_count: 3
  name: Google Search Console Inspect Url Index Request Example
  slug: google-search-console-inspect-url-index-request-example
- key_count: 0
  name: Google Search Console Inspect Url Index Response Example
  slug: google-search-console-inspect-url-index-response-example
- key_count: 2
  name: Google Search Console Item Example
  slug: google-search-console-item-example
- key_count: 2
  name: Google Search Console Mobile Usability Inspection Result Example
  slug: google-search-console-mobile-usability-inspection-result-example
- key_count: 3
  name: Google Search Console Mobile Usability Issue Example
  slug: google-search-console-mobile-usability-issue-example
- key_count: 2
  name: Google Search Console Rich Results Inspection Result Example
  slug: google-search-console-rich-results-inspection-result-example
- key_count: 3
  name: Google Search Console Rich Results Issue Example
  slug: google-search-console-rich-results-issue-example
- key_count: 9
  name: Google Search Console Search Analytics Query Request Example
  slug: google-search-console-search-analytics-query-request-example
- key_count: 2
  name: Google Search Console Search Analytics Query Response Example
  slug: google-search-console-search-analytics-query-response-example
- key_count: 5
  name: Google Search Console Search Analytics Row Example
  slug: google-search-console-search-analytics-row-example
- key_count: 1
  name: Google Search Console Sitemaps List Response Example
  slug: google-search-console-sitemaps-list-response-example
- key_count: 1
  name: Google Search Console Sites List Response Example
  slug: google-search-console-sites-list-response-example
- key_count: 1
  name: Google Search Console Url Inspection Result Example
  slug: google-search-console-url-inspection-result-example
- key_count: 2
  name: Google Search Console Wmx Site Example
  slug: google-search-console-wmx-site-example
- key_count: 3
  name: Google Search Console Wmx Sitemap Content Example
  slug: google-search-console-wmx-sitemap-content-example
- key_count: 9
  name: Google Search Console Wmx Sitemap Example
  slug: google-search-console-wmx-sitemap-example
features:
- description: Analyze search traffic data including impressions, clicks, CTR, and average position by query, page, country, device, and date.
  name: Search Analytics
- description: Submit, monitor, and manage XML sitemaps and sitemap indexes to optimize crawling and indexing.
  name: Sitemap Management
- description: Inspect individual URLs for indexing status, crawl details, mobile usability, and rich results eligibility.
  name: URL Inspection
- description: Monitor which pages are indexed, identify indexing errors, and track coverage status across your site.
  name: Index Coverage
- description: Test pages for mobile-friendliness and identify mobile usability issues.
  name: Mobile Usability Testing
- description: Validate structured data markup and check rich results eligibility for individual URLs.
  name: Rich Results Validation
- description: Manage site ownership verification and access permissions for Search Console properties.
  name: Site Verification
finops:
- has_sources: true
  method: derived
  name: Google Search Console Finops
  primary_unit: ''
  service_category: ''
  slug: google-search-console-finops
  template: true
image: https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png
integrations:
- description: Combine Search Console data with Google Analytics for comprehensive website performance analysis.
  name: Google Analytics
- description: Connect search performance data with advertising campaigns to optimize paid and organic strategy together.
  name: Google Ads
- description: Deploy Search Console API integrations on Google Cloud Platform infrastructure.
  name: Google Cloud
- description: Export Search Console data to BigQuery for advanced analytics and cross-platform reporting.
  name: BigQuery
- description: Visualize Search Console metrics in dashboards for stakeholder reporting and trend analysis.
  name: Data Studio / Looker
json_schemas:
- name: DetectedItems
  property_count: 2
  slug: google-search-console-detected-items
- name: DimensionFilterGroup
  property_count: 2
  slug: google-search-console-dimension-filter-group
- name: DimensionFilter
  property_count: 3
  slug: google-search-console-dimension-filter
- name: Error
  property_count: 1
  slug: google-search-console-error
- name: IndexStatusInspectionResult
  property_count: 11
  slug: google-search-console-index-status-inspection-result
- name: InspectUrlIndexRequest
  property_count: 3
  slug: google-search-console-inspect-url-index-request
- name: InspectUrlIndexResponse
  property_count: 0
  slug: google-search-console-inspect-url-index-response
- name: Item
  property_count: 2
  slug: google-search-console-item
- name: MobileUsabilityInspectionResult
  property_count: 2
  slug: google-search-console-mobile-usability-inspection-result
- name: MobileUsabilityIssue
  property_count: 3
  slug: google-search-console-mobile-usability-issue
- name: PublishUrlNotificationResponse
  property_count: 1
  slug: google-search-console-publish-url-notification-response
- name: Google Search Console Search Analytics Query
  property_count: 0
  slug: google-search-console-query
- name: RichResultsInspectionResult
  property_count: 2
  slug: google-search-console-rich-results-inspection-result
- name: RichResultsIssue
  property_count: 3
  slug: google-search-console-rich-results-issue
- name: RunMobileFriendlyTestRequest
  property_count: 2
  slug: google-search-console-run-mobile-friendly-test-request
- name: RunMobileFriendlyTestResponse
  property_count: 5
  slug: google-search-console-run-mobile-friendly-test-response
- name: SearchAnalyticsQueryRequest
  property_count: 9
  slug: google-search-console-search-analytics-query-request
- name: SearchAnalyticsQueryResponse
  property_count: 2
  slug: google-search-console-search-analytics-query-response
- name: SearchAnalyticsRow
  property_count: 5
  slug: google-search-console-search-analytics-row
- name: SitemapsListResponse
  property_count: 1
  slug: google-search-console-sitemaps-list-response
- name: SitesListResponse
  property_count: 1
  slug: google-search-console-sites-list-response
- name: UrlInspectionResult
  property_count: 1
  slug: google-search-console-url-inspection-result
- name: UrlNotificationMetadata
  property_count: 3
  slug: google-search-console-url-notification-metadata
- name: UrlNotification
  property_count: 3
  slug: google-search-console-url-notification
- name: WmxSite
  property_count: 2
  slug: google-search-console-wmx-site
- name: WmxSitemapContent
  property_count: 3
  slug: google-search-console-wmx-sitemap-content
- name: WmxSitemap
  property_count: 9
  slug: google-search-console-wmx-sitemap
json_structures:
- name: Google Search Console Detected Items Structure
  property_count: 2
  slug: google-search-console-detected-items-structure
- name: Google Search Console Dimension Filter Group Structure
  property_count: 2
  slug: google-search-console-dimension-filter-group-structure
- name: Google Search Console Dimension Filter Structure
  property_count: 3
  slug: google-search-console-dimension-filter-structure
- name: Google Search Console Error Structure
  property_count: 1
  slug: google-search-console-error-structure
- name: Google Search Console Index Status Inspection Result Structure
  property_count: 11
  slug: google-search-console-index-status-inspection-result-structure
- name: Google Search Console Inspect Url Index Request Structure
  property_count: 3
  slug: google-search-console-inspect-url-index-request-structure
- name: Google Search Console Inspect Url Index Response Structure
  property_count: 0
  slug: google-search-console-inspect-url-index-response-structure
- name: Google Search Console Item Structure
  property_count: 2
  slug: google-search-console-item-structure
- name: Google Search Console Mobile Usability Inspection Result Structure
  property_count: 2
  slug: google-search-console-mobile-usability-inspection-result-structure
- name: Google Search Console Mobile Usability Issue Structure
  property_count: 3
  slug: google-search-console-mobile-usability-issue-structure
- name: Google Search Console Rich Results Inspection Result Structure
  property_count: 2
  slug: google-search-console-rich-results-inspection-result-structure
- name: Google Search Console Rich Results Issue Structure
  property_count: 3
  slug: google-search-console-rich-results-issue-structure
- name: Google Search Console Search Analytics Query Request Structure
  property_count: 9
  slug: google-search-console-search-analytics-query-request-structure
- name: Google Search Console Search Analytics Query Response Structure
  property_count: 2
  slug: google-search-console-search-analytics-query-response-structure
- name: Google Search Console Search Analytics Row Structure
  property_count: 5
  slug: google-search-console-search-analytics-row-structure
- name: Google Search Console Sitemaps List Response Structure
  property_count: 1
  slug: google-search-console-sitemaps-list-response-structure
- name: Google Search Console Sites List Response Structure
  property_count: 1
  slug: google-search-console-sites-list-response-structure
- name: Google Search Console Url Inspection Result Structure
  property_count: 1
  slug: google-search-console-url-inspection-result-structure
- name: Google Search Console Wmx Site Structure
  property_count: 2
  slug: google-search-console-wmx-site-structure
- name: Google Search Console Wmx Sitemap Content Structure
  property_count: 3
  slug: google-search-console-wmx-sitemap-content-structure
- name: Google Search Console Wmx Sitemap Structure
  property_count: 9
  slug: google-search-console-wmx-sitemap-structure
jsonld:
- class_count: 0
  name: Google Search Console Context
  property_count: 0
  slug: google-search-console-context
layout: provider
mcp_servers:
- description: Remote MCP server at searchconsole.googleapis.com; 3 tools listed.
  name: Google Search Console MCP Server
  slug: google-search-console-mcp-yml
modified: '2026-08-13'
name: Google Search Console
nav: Providers
network: true
overview: 'Google Search Console publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Sitemaps API, Sites API, Search Console Searchanalytics API, and 2 more. Tagged areas include Analytics, Google, Indexing, Search, and Search Analytics.


  The Google Search Console catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Google Search Console''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, signup flow, authentication, and 55 more developer resources.'
plans:
- name: Google Search Console Plans Pricing
  plan_count: 1
  slug: google-search-console-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 11
  name: Google Search Console Rate Limits
  slug: google-search-console-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Search Console — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-search-console-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Search Console API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-search-console-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Google Search Console API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: google-search-console-spectral-rules
scopes:
- name: Google Search Console Scopes
  scope_count: 3
  slug: google-search-console-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.2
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
    base: 67.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.17
  coverage:
    artifact_dirs: 48
    catalog_earned: 80.0
    catalog_earned_first_party: 20.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 77.6
    developer_ergonomics: 70.3
    discoverability: 68.3
    operational_transparency: 78.6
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
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
screenshot: https://apis.io/screenshots/google-search-console/google-search-console-2026-06-20T182231.png
security:
- kind: authentication
  name: Google Search Console Authentication
  slug: google-search-console-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Search Console Domain Security
  slug: google-search-console-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Search Console Vulnerability Disclosure
  slug: google-search-console-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: audit-search-performance
  slug: google-search-console-audit-search-performance
  url: https://artifacts.apis.io/google-search-console/skills/google-search-console-audit-search-performance.md
- name: diagnose-url-indexing
  slug: google-search-console-diagnose-url-indexing
  url: https://artifacts.apis.io/google-search-console/skills/google-search-console-diagnose-url-indexing.md
- name: manage-sitemaps
  slug: google-search-console-manage-sitemaps
  url: https://artifacts.apis.io/google-search-console/skills/google-search-console-manage-sitemaps.md
- name: notify-google-of-url-changes
  slug: google-search-console-notify-google-of-url-changes
  url: https://artifacts.apis.io/google-search-console/skills/google-search-console-notify-google-of-url-changes.md
slug: google-search-console
tags:
- Analytics
- Google
- Indexing
- Search
- Search Analytics
- SEO
- Sitemap
- URL Inspection
- Webmaster Tools
use_cases:
- description: Track organic search performance metrics to identify trends, measure optimization impact, and report on search visibility.
  name: SEO Performance Monitoring
- description: Identify and resolve indexing issues, crawl errors, and mobile usability problems affecting search performance.
  name: Technical SEO Auditing
- description: Analyze which queries drive traffic to specific pages and optimize content to improve rankings and click-through rates.
  name: Content Optimization
- description: Programmatically submit sitemaps when content is published or updated to accelerate indexing.
  name: Automated Sitemap Submission
- description: Monitor and manage search performance across multiple websites from a single integration.
  name: Multi-Site Management
website: https://www.google.com/
---
