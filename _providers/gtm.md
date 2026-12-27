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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: ZoomInfo Agentic Access
  operation_count: 120
  slug: gtm-agentic-access
  summary_line: 120 operations · 63 acting
api_count: 8
apis:
- baseURL: https://api.gtm.ai/agent
  baseurl_source: declared
  description: Agent API V1
  name: Agent API
  phrasing_intents:
  - id: AgentsController_listAgents
    intent: List agents available to my tenant
    question: Which agents are available to my tenant, including ZoomInfo managed agents?
  - id: AgentsController_getAgent
    intent: Get an agent's required inputs
    question: What inputs does a specific agent need before I can run it?
  - id: AgentsController_startAgentRun
    intent: Start an agent run asynchronously
    question: How do I kick off an agent run and get its run id right away?
  - id: AgentsController_listAgentRuns
    intent: List an agent's run history
    question: What have been the previous runs of a particular agent?
  - id: AgentsController_streamAgentRun
    intent: Start an agent run and stream its output
    question: Can I stream an agent's progress and output as it runs?
  - id: AgentsController_getAgentRun
    intent: Get an agent run's status and results
    question: Has my agent run finished yet, and what did it return?
  - id: AgentsController_resumeAgentRunStream
    intent: Resume a streamed agent run
    question: How do I reconnect to an agent run stream after my connection dropped?
  - id: PulsesController_listPulses
    intent: List my active pulses
    question: What active pulses does the agent platform have for me right now?
  phrasing_ops: 8
  slug: agent-api
- baseURL: https://api.gtm.ai/copilot
  baseurl_source: declared
  description: Copilot API V1
  name: Copilot API
  phrasing_intents:
  - id: InsightsInterface_getCompanyInsightsByType
    intent: Get sales intelligence signals for companies
    question: How do I get funding events and leadership changes for a list of companies?
  - id: CompanyLookalikesInterface_companyLookalikes
    intent: Find companies similar to a reference company
    question: Can I find companies that look like a successful account?
  - id: AccountSummaryInterface_getAccountSummary
    intent: Get an account summary for a company
    question: What does the account summary show for a company?
  - id: AccountSummaryInterface_askAccountSummaryQuestion
    intent: Ask a question about an account summary
    question: Can I ask the account summary a question about a company?
  - id: ContactLookalikesInterface_getContactLookalikes
    intent: Find people similar to a reference contact
    question: Can I find people who look like a key contact at a company?
  - id: ContactRecommendationsInterface_getContactRecommendations
    intent: Get recommended contacts for a use case
    question: Who should I contact at a company for prospecting or renewal?
  - id: CustomerBuyerPersonaInterface_listCustomerBuyerPersonas
    intent: List customer buyer personas
    question: What buyer personas have I configured?
  - id: CustomerBuyerPersonaInterface_upsertCustomerBuyerPersona
    intent: Create or update a customer buyer persona
    question: How do I create a buyer persona for a key decision-maker?
  phrasing_ops: 33
  slug: copilot-api
- baseURL: https://api.gtm.ai/data
  baseurl_source: declared
  description: Data API V1
  name: Data API
  phrasing_intents:
  - id: EnrichInterface_enrichCorporateHierarchy
    intent: Enrich a company's corporate hierarchy
    question: How do I get the full family tree of subsidiaries and acquisitions for a company?
  - id: EnrichInterface_enrichCompany
    intent: Enrich company records
    question: How do I get detailed information about a company from its name or website?
  - id: EnrichInterface_enrichHashtag
    intent: Get hashtags for a company
    question: Which predefined hashtags classify a company's business characteristics?
  - id: EnrichInterface_enrichOrgChart
    intent: Enrich a company's org chart
    question: How do I get ZoomInfo contacts for a specific department of a company?
  - id: SearchInterface_searchCompany
    intent: Search companies
    question: Which companies match a name or website in the database?
  - id: EnrichInterface_enrichTechnology
    intent: Get technologies a company uses
    question: What technologies has a company been identified as using?
  - id: EnrichInterface_enrichContact
    intent: Enrich contact records
    question: How do I get detailed information about a person from their name or email?
  - id: SearchInterface_searchContact
    intent: Search contacts
    question: Which people match a name or title in the database?
  phrasing_ops: 18
  slug: data-api
- baseURL: https://api.gtm.ai/data-quality
  baseurl_source: declared
  description: Data Quality API V1
  name: Data Quality API
  phrasing_intents:
  - id: PrepareController_prepare
    intent: Prepare data values through data quality
    question: How do I clean up a batch of phone numbers or emails with data quality?
  - id: NormalizeConfigs_listNormalizeConfigs
    intent: List data quality normalization configs
    question: What normalization rulesets are stored for data quality?
  - id: NormalizeConfigs_createNormalizeConfig
    intent: Create a data quality normalization config
    question: How do I save a custom normalization rule for phone numbers?
  - id: NormalizeConfigs_getNormalizeConfig
    intent: Get a data quality normalization config
    question: What rules does one normalization config contain?
  - id: NormalizeConfigs_updateNormalizeConfig
    intent: Update a data quality normalization config
    question: Can I rename or deactivate a normalization config?
  - id: NormalizeConfigs_deleteNormalizeConfig
    intent: Delete a data quality normalization config
    question: How do I permanently remove a normalization config?
  - id: Score_runScore
    intent: Score records against a data quality model
    question: How do I score a batch of records against a data quality model?
  - id: Score_listScoreConfigs
    intent: List data quality scoring models
    question: What scoring models are available for data quality?
  phrasing_ops: 18
  slug: data-quality-api
- baseURL: https://api.gtm.ai/studio
  baseurl_source: declared
  description: GTM Studio API V1
  name: Studio API
  phrasing_intents:
  - id: Audiences_createAudience
    intent: Create a contact or company audience
    question: How do I create a new audience of people to target in a campaign?
  - id: Audiences_listAudiences
    intent: List GTM Studio audiences
    question: Which audiences exist in GTM Studio, and how many records does each hold?
  - id: Audiences_getAudience
    intent: Get an audience's full state
    question: What columns and record count does a given audience have?
  - id: Audiences_deleteAudience
    intent: Permanently delete an audience
    question: How do I delete an audience and all its data for good?
  - id: Audiences_patchAudience
    intent: Rename or move an audience
    question: Can I rename an existing audience or move it to another folder?
  - id: Audiences_enrichAudience
    intent: Enrich an audience with ZoomInfo data
    question: How do I enrich all the people in an audience with ZoomInfo intelligence?
  - id: Audiences_upsertMatchCriteria
    intent: Set the match column for an audience
    question: How do I tell GTM Studio which column to match on when enriching an audience?
  - id: Columns_addColumns
    intent: Add columns to an audience
    question: How do I add a new column to an audience before loading rows?
  phrasing_ops: 23
  slug: studio-api
- baseURL: https://api.gtm.ai/marketing
  baseurl_source: declared
  description: Marketing API V1
  name: Marketing API
  phrasing_intents:
  - id: AudienceInterface_createAudience
    intent: Create a marketing audience
    question: How do I create a new audience for a campaign?
  - id: AudienceInterface_getAudiences
    intent: List marketing audiences
    question: What audiences exist for marketing?
  - id: AudienceInterface_getAudience
    intent: Get a marketing audience
    question: What are the details of one audience?
  - id: AudienceInterface_updateAudience
    intent: Update a marketing audience
    question: Can I change an existing audience's settings?
  - id: AudienceInterface_deleteAudience
    intent: Delete a marketing audience
    question: How do I delete an audience I no longer use?
  - id: AudienceInterface_uploadAudience
    intent: Upload a segment into an audience
    question: How do I add a segment of companies to an audience?
  - id: AudienceInterface_getAudienceUpload
    intent: Check an audience segment upload
    question: Has my audience segment upload finished?
  phrasing_ops: 7
  slug: marketing-api
- baseURL: https://api.gtm.ai/platform
  baseurl_source: declared
  description: Platform API V1
  name: Platform API
  phrasing_intents:
  - id: EngagementsController_upsertContentInteractions
    intent: Create or update content interactions
    question: How do I record a user's interaction with content?
  - id: EngagementsController_getContentInteractionEngagement
    intent: Get a content interaction
    question: What did a user interact with in a content engagement?
  - id: EngagementsController_deleteContentInteractionEngagement
    intent: Delete a content interaction
    question: How do I remove a content interaction record?
  - id: ExportsController_listExports
    intent: List available exports
    question: Which exports can I run, like company or person exports?
  - id: ExportsController_getExecutionStatus
    intent: Check an export run's status
    question: Has my export run finished yet?
  - id: ExportsController_getExport
    intent: Get an export's details
    question: What fields does a given export include?
  - id: ExportsController_executeExport
    intent: Run an export against IDs
    question: How do I export company or person records by ID?
  phrasing_ops: 7
  slug: platform-api
- baseURL: https://api.gtm.ai/vertical-datasets
  baseurl_source: declared
  description: Vertical Datasets API V1
  name: Vertical Datasets API
  phrasing_intents:
  - id: EarningsCallsInterface_searchEarningsCall
    intent: Search earnings call records
    question: Can I find the actual earnings calls a company held, not just the release?
  - id: FinancialFilingsInterface_searchFinancialFiling
    intent: Search financial filings
    question: What 10-Ks and 10-Qs has a company filed?
  - id: JobPostsInterface_searchJobPost
    intent: Search job posts
    question: Can I find job postings for a specific company or role?
  - id: LoanStatementsInterface_searchLoanStatement
    intent: Search loan statements
    question: Can I find a borrower's loan statements by filing number?
  - id: ManagedServiceProvidersInterface_searchManagedServiceProvider
    intent: Search managed service providers
    question: Can I find managed service providers that offer a particular service?
  - id: ProductReviewsInterface_searchProductReview
    intent: Search product reviews
    question: Can I find customer reviews for a specific product?
  phrasing_ops: 6
  slug: vertical-datasets-api
artifact_total: 70
common:
- group: other
  href: https://artifacts.apis.io/gtm/capabilities/gtm-capability-edges.yml
  title: ZoomInfo Business Capability Map
  type: CapabilityMap
  url: capabilities/gtm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gtm/agentic-access/gtm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gtm-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gtm/rate-limits/gtm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gtm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gtm/plans/gtm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gtm/rules/gtm-rules.yml
  title: ''
  type: Spectral
  url: rules/gtm-rules.yml
- group: design
  href: https://artifacts.apis.io/gtm/json-ld/gtm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gtm-context.jsonld
- group: design
  href: https://artifacts.apis.io/gtm/vocabulary/gtm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gtm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gtm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gtm/data-model/gtm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gtm-data-model.yml
- group: build
  href: https://artifacts.apis.io/gtm/cli/gtm-cli.yml
  title: ''
  type: CLI
  url: cli/gtm-cli.yml
- group: design
  href: https://artifacts.apis.io/gtm/conventions/gtm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gtm-conventions.yml
- group: design
  href: https://artifacts.apis.io/gtm/errors/gtm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gtm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gtm/conformance/gtm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gtm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gtm/llms/gtm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtm-llms.txt
- group: other
  href: https://artifacts.apis.io/gtm/a2a/gtm-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gtm-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gtm/mcp/gtm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gtm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gtm/well-known/gtm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtm-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtm/hosts/gtm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtm-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtm/vendors/gtm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gtm/scopes/gtm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gtm-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gtm/authentication/gtm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gtm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gtm/security/gtm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtm.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://gtm.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gtm.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://gtm.ai/docs/mcp/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://gtm.ai/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://gtm.ai/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://gtm.ai/releases
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gtm.ai/.well-known/agent-skills/index.json
created: '2026-10-20'
description: ZoomInfo provides a comprehensive suite of B2B data APIs that deliver company, contact, and intent information to power sales, marketing, and recruiting workflows. The platform aggregates millions of firmographic and technographic records, enabling users to enrich CRM data, build lead lists, and automate outreach. With robust search, enrichment, and intent signals, ZoomInfo helps businesses accelerate revenue generation and improve data quality across the customer lifecycle.
finops:
- has_sources: true
  method: derived
  name: ZoomInfo Finops
  primary_unit: ''
  service_category: ''
  slug: gtm-finops
  template: true
image: https://gtm.ai/opengraph-image
json_schemas:
- name: AccountSummaryQuestionRequest
  property_count: 1
  slug: gtm-account-summary-question-request
- name: AgentDetailResponse
  property_count: 1
  slug: gtm-agent-detail-response
- name: AgentRunsListResponse
  property_count: 3
  slug: gtm-agent-runs-list-response
- name: AgentStreamEvent
  property_count: 4
  slug: gtm-agent-stream-event
- name: AgentsListResponse
  property_count: 3
  slug: gtm-agents-list-response
- name: AudienceModelCreate
  property_count: 1
  slug: gtm-audience-model-create
- name: AudienceModel
  property_count: 1
  slug: gtm-audience-model
- name: AudienceModelUpdate
  property_count: 1
  slug: gtm-audience-model-update
- name: AudienceUploadModelCreate
  property_count: 1
  slug: gtm-audience-upload-model-create
- name: AudienceUploadModel
  property_count: 1
  slug: gtm-audience-upload-model
- name: AudiencesJsonApiList
  property_count: 3
  slug: gtm-audiences-json-api-list
- name: BulkRowUpsertListApiModel
  property_count: 1
  slug: gtm-bulk-row-upsert-list-api-model
- name: CompanyInsightsByTypeResponse
  property_count: 1
  slug: gtm-company-insights-by-type-response
- name: CompanySearchResponse
  property_count: 3
  slug: gtm-company-search-response
- name: ContentInteractionResponse
  property_count: 1
  slug: gtm-content-interaction-response
- name: ContentInteractionUpsertRequest
  property_count: 1
  slug: gtm-content-interaction-upsert-request
- name: ContentInteractionUpsertResponse
  property_count: 2
  slug: gtm-content-interaction-upsert-response
- name: CustomerBuyerPersonaUpsert
  property_count: 1
  slug: gtm-customer-buyer-persona-upsert
- name: CustomerCompetitorUpsert
  property_count: 1
  slug: gtm-customer-competitor-upsert
- name: DataQualityRequest
  property_count: 1
  slug: gtm-data-quality-request
- name: DataQualityResponse
  property_count: 1
  slug: gtm-data-quality-response
- name: EarningsCallSearchResponse
  property_count: 3
  slug: gtm-earnings-call-search-response
- name: ExecuteExportRequestBody
  property_count: 1
  slug: gtm-execute-export-request-body
- name: ExecutionResponse
  property_count: 1
  slug: gtm-execution-response
- name: ExportsListResponse
  property_count: 3
  slug: gtm-exports-list-response
- name: FinancialFilingSearchResponse
  property_count: 3
  slug: gtm-financial-filing-search-response
- name: FolderJsonApiList
  property_count: 3
  slug: gtm-folder-json-api-list
- name: GetAudiencesResponse
  property_count: 3
  slug: gtm-get-audiences-response
- name: GetRowsJsonApiModel
  property_count: 3
  slug: gtm-get-rows-json-api-model
- name: IdealCompanySegmentUpsert
  property_count: 1
  slug: gtm-ideal-company-segment-upsert
- name: IntentEnrichResponse
  property_count: 3
  slug: gtm-intent-enrich-response
- name: IntentSearchResponse
  property_count: 3
  slug: gtm-intent-search-response
- name: JobPostSearchResponse
  property_count: 3
  slug: gtm-job-post-search-response
- name: LoanStatementSearchResponse
  property_count: 3
  slug: gtm-loan-statement-search-response
- name: ManagedServiceProviderSearchResponse
  property_count: 3
  slug: gtm-managed-service-provider-search-response
- name: NewsEnrichResponse
  property_count: 3
  slug: gtm-news-enrich-response
- name: NormalizeConfigJsonApiModelCreate
  property_count: 1
  slug: gtm-normalize-config-json-api-model-create
- name: NormalizeConfigListJsonApiModel
  property_count: 3
  slug: gtm-normalize-config-list-json-api-model
- name: OrgChartEnrichResponse
  property_count: 3
  slug: gtm-org-chart-enrich-response
- name: OrganizationOfferingUpsert
  property_count: 1
  slug: gtm-organization-offering-upsert
- name: ProductReviewSearchResponse
  property_count: 3
  slug: gtm-product-review-search-response
- name: PulsesListResponse
  property_count: 3
  slug: gtm-pulses-list-response
- name: RowUpsertListApiModel
  property_count: 1
  slug: gtm-row-upsert-list-api-model
- name: ScoopEnrichResponse
  property_count: 3
  slug: gtm-scoop-enrich-response
- name: ScoreConfigListJsonApiModel
  property_count: 3
  slug: gtm-score-config-list-json-api-model
- name: SegmentConfigListJsonApiModel
  property_count: 3
  slug: gtm-segment-config-list-json-api-model
- name: StartAgentRunRequestBody
  property_count: 1
  slug: gtm-start-agent-run-request-body
- name: UpsertRowsJsonApiModel
  property_count: 1
  slug: gtm-upsert-rows-json-api-model
jsonld:
- class_count: 120
  name: Gtm Context
  property_count: 155
  slug: gtm-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.gtm.ai.
  name: ZoomInfo MCP Server
  slug: gtm-mcp-yml
modified: '2026-10-20'
name: ZoomInfo
nav: Providers
network: true
overview: 'ZoomInfo publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Agent API, Copilot API, Data API, and 5 more. Tagged areas include Company, B2B, Data, and Sales.


  The ZoomInfo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ZoomInfo''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, sandbox, and 23 more developer resources.'
plans:
- name: ZoomInfo Plans Pricing
  plan_count: 1
  slug: gtm-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 9
  name: ZoomInfo Rate Limits
  slug: gtm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: ZoomInfo API Rules
  rule_count: 19
  severity_counts:
    error: 16
    hint: 0
    info: 2
    warn: 1
  slug: gtm-rules
scopes:
- name: ZoomInfo Scopes
  scope_count: 28
  slug: gtm-scopes
  summary_line: 28 scopes · authorizationCode
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 33
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 54.1
    discoverability: 81.7
    operational_transparency: 42.9
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/gtm/gtm-2026-11-03T133125.png
security:
- kind: authentication
  name: ZoomInfo Authentication
  slug: gtm-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ZoomInfo Domain Security
  slug: gtm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: gtm-account-summary-query
  slug: gtm-account-summary-query
  url: https://artifacts.apis.io/gtm/skills/gtm-account-summary-query.md
- name: gtm-data-exports-execute-and-retrieve
  slug: gtm-data-exports-execute-and-retrieve
  url: https://artifacts.apis.io/gtm/skills/gtm-data-exports-execute-and-retrieve.md
- name: gtm-manage-customer-settings
  slug: gtm-manage-customer-settings
  url: https://artifacts.apis.io/gtm/skills/gtm-manage-customer-settings.md
- name: gtm-manage-product
  slug: gtm-manage-product
  url: https://artifacts.apis.io/gtm/skills/gtm-manage-product.md
slug: gtm
tags:
- Company
- B2B
- Data
- Sales
website: https://gtm.ai/
---
