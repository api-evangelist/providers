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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: WordLift Agentic Access
  operation_count: 42
  slug: wordlift-io-agentic-access
  summary_line: 42 operations · 27 acting
api_count: 2
apis:
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Generation completions.
  name: WordLift Content Generation Completion API
  slug: wordlift-io-content-generation-completion-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: List fields from graphql query.
  name: WordLift Content Generation Fields API
  slug: wordlift-io-content-generation-fields-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: List the available linguistic models.
  name: WordLift Content Generation Models API
  slug: wordlift-io-content-generation-models-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Presets
  name: WordLift Content Generation Presets API
  slug: wordlift-io-content-generation-presets-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage content generation records.
  name: WordLift Content Generation Records API
  slug: wordlift-io-content-generation-records-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Export Content Generation Records in text/csv format.
  name: WordLift Content Generation Records Export API
  slug: wordlift-io-content-generation-records-export-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Render the given prompt template.
  name: WordLift Content Generation Renders API
  slug: wordlift-io-content-generation-renders-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage content generation stats.
  name: WordLift Content Generation Stats API
  slug: wordlift-io-content-generation-stats-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage content generation syncs.
  name: WordLift Content Generation Syncs API
  slug: wordlift-io-content-generation-syncs-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Word biases connected to prompts.
  name: WordLift Content Generation Word biases API
  slug: wordlift-io-content-generation-word-biases-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Content Generation projects.
  name: WordLift Content Generations API
  slug: wordlift-io-content-generations-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Q&A Sets Smart Content generations.
  name: WordLift Question and Answer Sets API
  slug: wordlift-io-question-and-answer-sets-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Q&A resources.
  name: WordLift Questions and Answers API
  slug: wordlift-io-questions-and-answers-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage validation rules for Generative AI projects.
  name: WordLift Rules API
  slug: wordlift-io-rules-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Smart Content projects.
  name: WordLift Smart Contents API
  slug: wordlift-io-smartcontents-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Get Account Information
  name: WordLift Account API
  slug: wordlift-io-account-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage account chunksets
  name: WordLift Account Chunksets API
  slug: wordlift-io-account-chunksets-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: The account-connector-field-controller API from WordLift, for account-connector-field-controller.
  name: WordLift Account Connector Field Controller API
  slug: wordlift-io-account-connector-field-controller-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Account-scoped graph KPI snapshots calculated by graph-sync.
  name: WordLift Account Graph KPIs API
  slug: wordlift-io-account-graph-kpis-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: The account-o-auth-2-connector-controller API from WordLift, for account-o-auth-2-connector-controller.
  name: WordLift Account O Auth 2 Connector Controller API
  slug: wordlift-io-account-o-auth-2-connector-controller-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Account Statistics
  name: WordLift Account Stats API
  slug: wordlift-io-account-stats-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Accounts
  name: WordLift Accounts API
  slug: wordlift-io-accounts-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Import Analytics data to the KG using different sources, e.g. Google Search Console.
  name: WordLift Analytics Imports API
  slug: wordlift-io-analytics-imports-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Data about performed search analytics synchronizations to the KG
  name: WordLift Analytics syncs API
  slug: wordlift-io-analytics-syncs-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Several named, revocable keys per account. Bearer token of the account's owner or of an administrator; keys get 403.
  name: WordLift API keys API
  slug: wordlift-io-api-keys-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Create structured data for authors.
  name: WordLift Authors API
  slug: wordlift-io-authors-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Import Botify Crawl data to KG
  name: WordLift Botify Crawl Imports API
  slug: wordlift-io-botify-crawl-imports-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Custom Domains
  name: WordLift Custom Domains API
  slug: wordlift-io-custom-domains-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Data URI for a Web page URL.
  name: WordLift Data URI API
  slug: wordlift-io-data-uri-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Add embeddings to a Knowledge Graphs.
  name: WordLift Embedding API
  slug: wordlift-io-embedding-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Google Merchants
  name: WordLift Google Merchants API
  slug: wordlift-io-google-merchants-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Access Google Search Console data
  name: WordLift Google Search Console API
  slug: wordlift-io-google-search-console-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Retrieve analytics data from Google Search Console
  name: WordLift Google Search Console Searches API
  slug: wordlift-io-google-search-console-searches-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: The graph-sync-controller API from WordLift, for graph-sync-controller.
  name: WordLift Graph Sync Controller API
  slug: wordlift-io-graph-sync-controller-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: The list of included or excluded URLs
  name: WordLift Include Excludes API
  slug: wordlift-io-include-excludes-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Create Internal Links.
  name: WordLift Internal Links API
  slug: wordlift-io-internal-links-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Link Groups
  name: WordLift Link Groups API
  slug: wordlift-io-link-groups-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Synchronize Products from the Merchant Feed
  name: WordLift Merchant Syncs API
  slug: wordlift-io-merchant-syncs-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Merchants
  name: WordLift Merchants API
  slug: wordlift-io-merchants-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: The o-auth-2-connector-controller API from WordLift, for o-auth-2-connector-controller.
  name: WordLift O Auth 2 Connector Controller API
  slug: wordlift-io-o-auth-2-connector-controller-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage OAuth2 Authorized Clients
  name: WordLift OAuth2 Authorized Clients API
  slug: wordlift-io-oauth2-authorized-clients-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Platform Consumptions
  name: WordLift Platform Consumptions API
  slug: wordlift-io-platform-consumptions-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Platform Limits
  name: WordLift Platform Limits API
  slug: wordlift-io-platform-limits-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Update Plugin Diagnostics data for WordPress clients.
  name: WordLift Plugin Diagnostics API
  slug: wordlift-io-plugin-diagnostics-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage redeem codes.
  name: WordLift Redeem Codes API
  slug: wordlift-io-redeem-codes-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Import sitemaps to the KG
  name: WordLift Sitemap Imports API
  slug: wordlift-io-sitemap-imports-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: The Subscriptions API from WordLift, for subscriptions.
  name: WordLift Subscriptions API
  slug: wordlift-io-subscriptions-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Exchanges a GitHub Actions OIDC token of a graph-sync job for a short-lived key.
  name: WordLift Token exchange API
  slug: wordlift-io-token-exchange-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Read tokens connected to Graphs.
  name: WordLift Tokens API
  slug: wordlift-io-tokens-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage vector search nodes embeddings.
  name: WordLift Vector Search Nodes API
  slug: wordlift-io-vector-search-nodes-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Create vector search queries.
  name: WordLift Vector Search Queries API
  slug: wordlift-io-vector-search-queries-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Web Page Scrape API
  name: WordLift Web Page Scrape API
  slug: wordlift-io-web-page-scrape-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Extract web page content
  name: WordLift Web pages API
  slug: wordlift-io-web-pages-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Import Web Pages to the Graph
  name: WordLift Web Pages Imports API
  slug: wordlift-io-web-pages-imports-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Lets the jobs of an account's graph-sync GitHub repository exchange their OIDC token for short-lived keys of the account. Bearer token of the account's owner or of an administrator; keys get 403.
  name: WordLift Workload identity API
  slug: wordlift-io-workload-identity-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Retrieve Add-ons data
  name: WordLift Add Ons API
  slug: wordlift-io-add-ons-api
artifact_total: 153
asyncapis:
- description: ''
  name: Wordlift Io Webhooks
  slug: wordlift-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/wordlift-io/conventions/wordlift-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wordlift-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/conventions/wordlift-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wordlift-io-conventions.yml
- group: build
  href: https://artifacts.apis.io/wordlift-io/integrations/wordlift-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wordlift-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wordlift-io/capabilities/wordlift-io-capability-edges.yml
  title: WordLift Business Capability Map
  type: CapabilityMap
  url: capabilities/wordlift-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wordlift-io/agentic-access/wordlift-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wordlift-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wordlift-io/plans/wordlift-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordlift-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/rules/wordlift-io-rules.yml
  title: ''
  type: Spectral
  url: rules/wordlift-io-rules.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/json-ld/wordlift-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wordlift-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/wordlift-io/vocabulary/wordlift-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordlift-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wordlift-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/asyncapi/wordlift-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wordlift-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/data-model/wordlift-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wordlift-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/errors/wordlift-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wordlift-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/conformance/wordlift-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordlift-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wordlift-io/llms/wordlift-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordlift-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wordlift-io/well-known/wordlift-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wordlift-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wordlift-io/hosts/wordlift-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordlift-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordlift-io/vendors/wordlift-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordlift-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wordlift.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.wordlift.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wordlift.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://wordlift.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://wordlift.io/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wordlift
- group: company
  title: ''
  type: Blog
  url: https://wordlift.io/blog/en
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wordlift.io/agent-wordlift/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wordlift.io/
- group: auth
  href: https://artifacts.apis.io/wordlift-io/scopes/wordlift-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wordlift-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wordlift-io/authentication/wordlift-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordlift-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wordlift-io/security/wordlift-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordlift-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordlift.io/
coverage:
  checked: '2026-12-13'
  detail: API host returned no OpenAPI spec and only documentation pages are present.
  evidence:
  - status: 404
    url: https://api.wordlift.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WordLift provides AI‑powered SEO solutions that help businesses improve visibility, engage customers, and transform data into actionable insights. Their platform offers tools for semantic knowledge graphs, entity resolution, content optimization, and AI readiness monitoring, serving sectors such as e‑commerce, travel, legal services, and media. WordLift’s services include visibility solutions, product performance, AI agents, intelligence services, and a suite of free AI SEO tools, all aimed at enhancing digital presence across search platforms.
image: https://wordlift.io/wp-content/uploads/2024/09/feat-image-gen-01-fig.png
json_schemas:
- name: AccountInfo
  property_count: 23
  slug: wordlift-io-account-info
- name: Account
  property_count: 26
  slug: wordlift-io-account
- name: AccountStats
  property_count: 5
  slug: wordlift-io-account-stats
- name: AnalyticsImportRequest
  property_count: 1
  slug: wordlift-io-analytics-import-request
- name: AnalyticsSyncRequest
  property_count: 1
  slug: wordlift-io-analytics-sync-request
- name: AnalyticsSync
  property_count: 10
  slug: wordlift-io-analytics-sync
- name: AuthorRequest
  property_count: 1
  slug: wordlift-io-author-request
- name: BotifyCrawlImportRequest
  property_count: 8
  slug: wordlift-io-botify-crawl-import-request
- name: ChunksetListResponse
  property_count: 1
  slug: wordlift-io-chunkset-list-response
- name: ChunksetRequest
  property_count: 6
  slug: wordlift-io-chunkset-request
- name: ChunksetResponse
  property_count: 8
  slug: wordlift-io-chunkset-response
- name: CompletionRequest
  property_count: 10
  slug: wordlift-io-completion-request
- name: ContentGenerationRequest
  property_count: 12
  slug: wordlift-io-content-generation-request
- name: ContentGeneration
  property_count: 16
  slug: wordlift-io-content-generation
- name: ContentGenerationStats
  property_count: 5
  slug: wordlift-io-content-generation-stats
- name: CreateUrlInspectionRequest
  property_count: 1
  slug: wordlift-io-create-url-inspection-request
- name: DiagnosticPluginRequest
  property_count: 3
  slug: wordlift-io-diagnostic-plugin-request
- name: DomainValidationRequest
  property_count: 2
  slug: wordlift-io-domain-validation-request
- name: Field
  property_count: 2
  slug: wordlift-io-field
- name: FieldValueRequest
  property_count: 1
  slug: wordlift-io-field-value-request
- name: GraphKpiSnapshotPage
  property_count: 1
  slug: wordlift-io-graph-kpi-snapshot-page
- name: GraphKpiSnapshotRequest
  property_count: 3
  slug: wordlift-io-graph-kpi-snapshot-request
- name: GraphKpiSnapshot
  property_count: 5
  slug: wordlift-io-graph-kpi-snapshot
- name: GraphSyncRequest
  property_count: 9
  slug: wordlift-io-graph-sync-request
- name: GraphSyncResponse
  property_count: 3
  slug: wordlift-io-graph-sync-response
- name: IncludeExcludeRequest
  property_count: 2
  slug: wordlift-io-include-exclude-request
- name: IncludeExclude
  property_count: 4
  slug: wordlift-io-include-exclude
- name: InternalLinkRequest
  property_count: 3
  slug: wordlift-io-internal-link-request
- name: InternalLink
  property_count: 2
  slug: wordlift-io-internal-link
- name: JsonPatch
  property_count: 0
  slug: wordlift-io-json-patch
- name: Key
  property_count: 13
  slug: wordlift-io-key
- name: KgEmbeddingRequest
  property_count: 2
  slug: wordlift-io-kg-embedding-request
- name: KgEmbeddingResponse
  property_count: 2
  slug: wordlift-io-kg-embedding-response
- name: LinkGroupResponse
  property_count: 1
  slug: wordlift-io-link-group-response
- name: MerchantRequest
  property_count: 12
  slug: wordlift-io-merchant-request
- name: Merchant
  property_count: 19
  slug: wordlift-io-merchant
- name: MerchantSync
  property_count: 18
  slug: wordlift-io-merchant-sync
- name: NodeRequest
  property_count: 5
  slug: wordlift-io-node-request
- name: OAuth2AuthorizedClientRequest
  property_count: 9
  slug: wordlift-io-oauth2-authorized-client-request
- name: OAuth2AuthorizedClient
  property_count: 10
  slug: wordlift-io-oauth2-authorized-client
- name: OAuth2ConnectorAuthorizationCompletion
  property_count: 1
  slug: wordlift-io-oauth2-connector-authorization-completion
- name: OAuth2ConnectorAuthorizationRequestResponse
  property_count: 1
  slug: wordlift-io-oauth2-connector-authorization-request-response
- name: OAuth2ConnectorAuthorizationRequest
  property_count: 2
  slug: wordlift-io-oauth2-connector-authorization-request
- name: OAuth2ConnectorAuthorizationResponse
  property_count: 5
  slug: wordlift-io-oauth2-connector-authorization-response
- name: OAuth2ConnectorResponse
  property_count: 4
  slug: wordlift-io-oauth2-connector-response
- name: PageActiveAccount
  property_count: 6
  slug: wordlift-io-page-active-account
- name: PageAddOnConfiguration
  property_count: 6
  slug: wordlift-io-page-add-on-configuration
- name: PageField
  property_count: 6
  slug: wordlift-io-page-field
- name: PageMerchantEntry
  property_count: 6
  slug: wordlift-io-page-merchant-entry
- name: PageModel
  property_count: 6
  slug: wordlift-io-page-model
- name: PageOAuth2AuthorizedClient
  property_count: 6
  slug: wordlift-io-page-oauth2-authorized-client
- name: PagePlatformLimit
  property_count: 6
  slug: wordlift-io-page-platform-limit
- name: PagePreset
  property_count: 6
  slug: wordlift-io-page-preset
- name: PageVectorSearchQueryResponseItem
  property_count: 6
  slug: wordlift-io-page-vector-search-query-response-item
- name: PageWebsite
  property_count: 6
  slug: wordlift-io-page-website
- name: PageWebsiteSearch
  property_count: 6
  slug: wordlift-io-page-website-search
- name: PageWithLimits
  property_count: 6
  slug: wordlift-io-page-with-limits
- name: PageWord
  property_count: 6
  slug: wordlift-io-page-word
- name: PlatformLimitRequest
  property_count: 6
  slug: wordlift-io-platform-limit-request
- name: PlatformLimit
  property_count: 9
  slug: wordlift-io-platform-limit
- name: ProvisionSubscriptionRequest
  property_count: 4
  slug: wordlift-io-provision-subscription-request
- name: ProvisionedSubscription
  property_count: 6
  slug: wordlift-io-provisioned-subscription
- name: QuestionAndAnswer
  property_count: 6
  slug: wordlift-io-question-and-answer
- name: QuestionAndAnswerSet
  property_count: 8
  slug: wordlift-io-question-and-answer-set
- name: Record
  property_count: 14
  slug: wordlift-io-record
- name: RenderRequest
  property_count: 2
  slug: wordlift-io-render-request
- name: Request
  property_count: 1
  slug: wordlift-io-request
- name: Response
  property_count: 1
  slug: wordlift-io-response
- name: RuleRequest
  property_count: 15
  slug: wordlift-io-rule-request
- name: Rule
  property_count: 18
  slug: wordlift-io-rule
- name: SitemapImportRequest
  property_count: 7
  slug: wordlift-io-sitemap-import-request
- name: SmartContentProject
  property_count: 6
  slug: wordlift-io-smart-content-project
- name: TokenExchangeResponse
  property_count: 6
  slug: wordlift-io-token-exchange-response
- name: TokenResponse
  property_count: 3
  slug: wordlift-io-token-response
- name: UpdateAccountRequest
  property_count: 3
  slug: wordlift-io-update-account-request
- name: UpdateQuestionAndAnswerRequest
  property_count: 2
  slug: wordlift-io-update-question-and-answer-request
- name: VectorSearchQueryRequest
  property_count: 7
  slug: wordlift-io-vector-search-query-request
- name: WebPageImportRequest
  property_count: 7
  slug: wordlift-io-web-page-import-request
- name: WebPageImportResponse
  property_count: 3
  slug: wordlift-io-web-page-import-response
- name: WebPage
  property_count: 10
  slug: wordlift-io-web-page
- name: WebPageScrapeRequest
  property_count: 2
  slug: wordlift-io-web-page-scrape-request
- name: WebPageScrapeResponse
  property_count: 1
  slug: wordlift-io-web-page-scrape-response
- name: WordRequest
  property_count: 2
  slug: wordlift-io-word-request
- name: Word
  property_count: 8
  slug: wordlift-io-word
- name: WorkloadIdentityBindingRequest
  property_count: 4
  slug: wordlift-io-workload-identity-binding-request
- name: WorkloadIdentityBinding
  property_count: 11
  slug: wordlift-io-workload-identity-binding
jsonld:
- class_count: 40
  name: Wordlift Io Context
  property_count: 84
  slug: wordlift-io-context
layout: provider
modified: '2026-11-28'
name: WordLift
nav: Providers
network: true
overview: 'WordLift publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Content Generation Completion API, Content Generation Fields API, Content Generation Models API, and 53 more. Tagged areas include Artificial Intelligence, SEO, Semantic Web, Knowledge Graph, and Content Optimization.


  The WordLift catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WordLift''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, authentication, and 25 more developer resources.'
plans:
- name: WordLift Plans Pricing
  plan_count: 3
  slug: wordlift-io-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: WordLift API Rules
  rule_count: 75
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 18
  slug: wordlift-io-rules
scopes:
- name: WordLift Scopes
  scope_count: 1
  slug: wordlift-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 41.3
    discoverability: 85.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 73.2
      total: 56
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: WordLift Authentication
  slug: wordlift-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: WordLift Domain Security
  slug: wordlift-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: wordlift-io-list-content-fields
  slug: wordlift-io-list-content-fields
- name: wordlift-io-manage-question-and-answer-sets
  slug: wordlift-io-manage-question-and-answer-sets
- name: wordlift-io-manage-questions-and-answers
  slug: wordlift-io-manage-questions-and-answers
slug: wordlift-io
tags:
- Artificial Intelligence
- SEO
- Semantic Web
- Knowledge Graph
- Content Optimization
- Company
website: https://wordlift.io/
---
