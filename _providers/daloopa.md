---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Auth API from Daloopa — 10 operation(s) for auth.
  name: Daloopa Auth API
  phrasing_intents:
  - id: register_client_register_post
    intent: Register an OAuth client
    question: How do I register a new OAuth client for my app?
  - id: authorize_authorize_get
    intent: Start the OAuth authorization flow
    question: How do I send a user to the authorization page to grant access?
  - id: login_login_post
    intent: Log in a user with email and password
    question: How do I log a user in with their email and password?
  - id: sso_login_sso_login_post
    intent: Start a single sign-on login
    question: How do users sign in through my SSO provider?
  - id: sso_validation_mcp_sso_validation_get
    intent: Validate an SSO authorization code
    question: How do I exchange an SSO authorization code for a token?
  - id: token_token_post
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into access and refresh tokens?
  - id: api_key_token_auth_token_post
    intent: Get a token from an API key
    question: How do I get an access token using just my API key?
  - id: protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: Get protected resource metadata
    question: Where can I find the protected resource metadata for MCP authorization discovery?
  phrasing_ops: 10
  slug: daloopa-auth-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: Company Data and Metadata
  name: Daloopa Companies API
  phrasing_intents:
  - id: companies_list_v3
    intent: Search companies by keyword
    question: Which companies have a ticker symbol matching a keyword?
  - id: check_company_status
    intent: Check data freshness for companies
    question: When was the latest data update for a company?
  phrasing_ops: 2
  slug: daloopa-companies-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Consumption API from Daloopa — 6 operation(s) for consumption.
  name: Daloopa Consumption API
  phrasing_intents:
  - id: get_datapoint_consumption
    intent: Get datapoint consumption for a date range
    question: How many datapoints has my account used this month?
  - id: list_datapoint_access_events
    intent: List datapoint access events for a date range
    question: Which datapoints did I access last month?
  - id: list_accessed_companies
    intent: List companies I have accessed
    question: Which companies have I pulled data from?
  - id: get_series_consumption
    intent: Get series consumption for a company
    question: How many unique series have I accessed for a company?
  - id: get_consumption_consumption_get
    intent: Get datapoint consumption over a time range
    question: How many datapoints have I used over a date range?
  - id: list_consumption_events_consumption_events_get
    intent: Browse individual data access log entries
    question: Where can I see a paginated log of every data lookup my account made in a time range?
  phrasing_ops: 6
  slug: daloopa-consumption-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Daloopa MCP Service API from Daloopa — 1 operation(s) for daloopa mcp service.
  name: Daloopa MCP Service API
  phrasing_intents:
  - id: root__get
    intent: Get service information
    question: What does the MCP service do?
  phrasing_ops: 1
  slug: daloopa-daloopa-mcp-service-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Data Warehouse API from Daloopa — 1 operation(s) for data warehouse.
  name: Daloopa Data Warehouse API
  phrasing_intents:
  - id: bulk_add_data_warehouse_company_subscription
    intent: Subscribe several companies to the data warehouse
    question: How do I give multiple companies access to the data warehouse at once?
  phrasing_ops: 1
  slug: daloopa-data-warehouse-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Databricks API from Daloopa — 1 operation(s) for databricks.
  name: Daloopa Databricks API
  phrasing_intents:
  - id: add_databricks_company_subscription
    intent: Subscribe a company to Databricks
    question: How do I give a company access to Databricks through the API?
  phrasing_ops: 1
  slug: daloopa-databricks-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Documents API from Daloopa — 5 operation(s) for documents.
  name: Daloopa Documents API
  phrasing_intents:
  - id: company_document_lookup_v3
    intent: List a company's filings for a quarter
    question: Which 10-K and 10-Q filings did a company submit in a given quarter?
  - id: opensearch_lightweight_search_v3
    intent: Search documents by keyword
    question: How do I find documents that mention a keyword without getting position data?
  - id: retrieve_document
    intent: Get a signed URL for a document
    question: How do I get a temporary link to download a document?
  - id: retrieve_document_metadata
    intent: Get a document's structural metadata
    question: What sections and character counts does a document contain?
  - id: retrieve_document_content
    intent: Get a document's processed text
    question: How do I get the flat text of a 10-K or 10-Q filing?
  phrasing_ops: 5
  slug: daloopa-documents-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Download API from Daloopa — 2 operation(s) for download.
  name: Daloopa Download API
  phrasing_intents:
  - id: download_company_model
    intent: Get a company model download link
    question: How do I download the Excel model file for a company?
  - id: download_industry_model
    intent: Get an industry model download link
    question: How do I download an industry model Excel file?
  phrasing_ops: 2
  slug: daloopa-download-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Export API from Daloopa — 1 operation(s) for export.
  name: Daloopa Export API
  phrasing_intents:
  - id: export_company_model_v3
    intent: Export a company's fundamentals as CSV or Parquet
    question: Can I export a company's fundamentals as CSV instead of Parquet?
  phrasing_ops: 1
  slug: daloopa-export-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: Financial Fundamentals Data
  name: Daloopa Fundamentals API
  phrasing_intents:
  - id: get_company_fundamentals_v3
    intent: Get a company's fundamental financial data
    question: How do I pull a company's income statement and balance sheet fundamentals for a period?
  - id: get_fundamentals_series
    intent: Look up fundamental series by ID
    question: What series and company context go with a fundamental ID?
  - id: get_fundamental_updates
    intent: Get fundamental data changes since a timestamp
    question: How do I see what changed in a company's fundamentals since my last sync?
  phrasing_ops: 3
  slug: daloopa-fundamentals-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Health API from Daloopa — 1 operation(s) for health.
  name: Daloopa Health API
  phrasing_intents:
  - id: health_check_health__get
    intent: Check the service health
    question: Is the Daloopa service up and responding?
  phrasing_ops: 1
  slug: daloopa-health-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Industry Models API from Daloopa — 1 operation(s) for industry models.
  name: Daloopa Industry Models API
  phrasing_intents:
  - id: get_company_industry_models
    intent: Map companies to industry models
    question: Which industry model is assigned to a given company?
  phrasing_ops: 1
  slug: daloopa-industry-models-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Investing Skills API from Daloopa — 2 operation(s) for investing skills.
  name: Daloopa Investing Skills API
  phrasing_intents:
  - id: list_investing_skills
    intent: List investing skills
    question: What investing skills are available for model-initiated analysis?
  - id: retrieve_investing_skill
    intent: Get an investing skill
    question: What inputs and tools does a particular investing skill need?
  phrasing_ops: 2
  slug: daloopa-investing-skills-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Market Data API from Daloopa — 2 operation(s) for market data.
  name: Daloopa Market Data API
  phrasing_intents:
  - id: get_company_market_data
    intent: Get a company's daily stock prices
    question: What were the daily OHLCV prices for a company last year?
  - id: get_company_adjustment_factors
    intent: Get a company's stock price adjustment factors
    question: What split and dividend factors adjusted a company's historical stock price?
  phrasing_ops: 2
  slug: daloopa-market-data-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Partnership API from Daloopa — 1 operation(s) for partnership.
  name: Daloopa Partnership API
  phrasing_intents:
  - id: create_partnership_user
    intent: Create a partnership pre-account
    question: How do I create a pre-account for a partner under my API key?
  phrasing_ops: 1
  slug: daloopa-partnership-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Series API from Daloopa — 1 operation(s) for series.
  name: Daloopa Series API
  phrasing_intents:
  - id: company_series_list
    intent: Get a company's financial series data
    question: What revenue and expense series are available for a company?
  phrasing_ops: 1
  slug: daloopa-series-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Snowflake API from Daloopa — 1 operation(s) for snowflake.
  name: Daloopa Snowflake API
  phrasing_intents:
  - id: add_snowflake_company_subscription
    intent: Subscribe a company to Snowflake
    question: How do I give a company access to Snowflake?
  phrasing_ops: 1
  slug: daloopa-snowflake-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Taxonomy API from Daloopa — 5 operation(s) for taxonomy.
  name: Daloopa Taxonomy API
  phrasing_intents:
  - id: list_taxonomy_metrics_v3
    intent: List taxonomy metrics
    question: Which taxonomy metrics are available for a company?
  - id: retrieve_taxonomy_metric_v3
    intent: Get a taxonomy metric
    question: What are the details of one taxonomy metric?
  - id: retrieve_taxonomy_industry_template_v3
    intent: Get an industry taxonomy template
    question: What sectors and metrics are in an industry template?
  - id: list_taxonomy_industries
    intent: List taxonomy industries
    question: Which industries belong to a sector?
  - id: list_taxonomy_sectors
    intent: List taxonomy sectors
    question: What sectors and industries does the taxonomy cover?
  phrasing_ops: 5
  slug: daloopa-taxonomy-api
- baseURL: https://app.daloopa.com/api/v3
  baseurl_source: declared
  description: The Webhooks API from Daloopa — 6 operation(s) for webhooks.
  name: Daloopa Webhooks API
  phrasing_intents:
  - id: list_webhooks
    intent: List my webhooks
    question: Which webhooks have I registered for my API key?
  - id: create_webhook
    intent: Register a webhook
    question: How do I send a webhook when a client view is updated?
  - id: retrieve_webhook
    intent: Get a webhook
    question: What URL and event type does a particular webhook use?
  - id: update_webhook
    intent: Update a webhook
    question: Can I deactivate a webhook without deleting it?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I remove a webhook from my Daloopa account?
  - id: list_webhook_types
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: get_webhook_sample_payload
    intent: Get a sample payload for a webhook
    question: What does a sample payload look like for a webhook?
  - id: test_webhook_delivery
    intent: Send a test delivery to a webhook
    question: How do I test that my webhook URL is receiving events?
  phrasing_ops: 9
  slug: daloopa-webhooks-api
artifact_total: 51
asyncapis:
- description: ''
  name: Daloopa Webhooks
  slug: daloopa-webhooks
collections:
- collection_type: open
  name: Daloopa API
  slug: open-daloopa-api
- collection_type: open
  name: Daloopa MCP Service
  slug: open-daloopa-mcp-service
common:
- group: other
  href: https://artifacts.apis.io/daloopa/capabilities/daloopa-capability-edges.yml
  title: Daloopa Business Capability Map
  type: CapabilityMap
  url: capabilities/daloopa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/daloopa/overlays/daloopa-api-security-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/daloopa-api-security-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/daloopa/mcp/daloopa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/daloopa-mcp.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.daloopa.com/server/mcp
- group: company
  title: ''
  type: Website
  url: https://daloopa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.daloopa.com/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.daloopa.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.daloopa.com/reference/companies_list_v3
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.daloopa.com/docs/api-authentication
- group: operate
  title: ''
  type: Support
  url: https://docs.daloopa.com/docs/contact-us
- group: company
  title: ''
  type: Blog
  url: https://daloopa.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://daloopa.com/blog/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daloopa
- group: start
  title: ''
  type: SignUp
  url: https://daloopa.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daloopa.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daloopa.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.daloopa.com/
- group: operate
  href: https://artifacts.apis.io/daloopa/lifecycle/daloopa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/daloopa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daloopa/lifecycle/daloopa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daloopa-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/daloopa/llms/daloopa-llms.txt
  title: ''
  type: LLMSTxt
  url: llms/daloopa-llms.txt
- group: agent
  title: ''
  type: LLMSTxt
  url: https://docs.daloopa.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/daloopa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/daloopa/packages/daloopa-packages.yml
  title: ''
  type: Packages
  url: packages/daloopa-packages.yml
- group: design
  href: https://artifacts.apis.io/daloopa/conformance/daloopa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daloopa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/daloopa/security/daloopa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daloopa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/daloopa/security/daloopa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/daloopa-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.daloopa.com/
- group: commercial
  href: https://artifacts.apis.io/daloopa/plans/daloopa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/daloopa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/daloopa/rate-limits/daloopa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daloopa-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/daloopa/components/daloopa-components.yml
  title: ''
  type: Components
  url: components/daloopa-components.yml
- group: commercial
  href: https://artifacts.apis.io/daloopa/terms/daloopa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daloopa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daloopa/privacy/daloopa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daloopa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daloopa/compliance/daloopa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/daloopa-compliance.yml
- group: other
  href: https://artifacts.apis.io/daloopa/eligibility/daloopa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daloopa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daloopa/ai-preferences/daloopa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daloopa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/daloopa/data-license/daloopa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daloopa-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/daloopa/daloopa-plugin-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/daloopa/daloopa-plugin-codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/daloopa/investing2
created: '2026-08-11'
description: Daloopa is an AI-powered fundamental financial data platform for institutional investors, providing analyst-verified, source-linked financial data extracted from SEC filings, earnings transcripts, investor presentations and press releases. Coverage spans 6,000+ global public companies with roughly 14 years of history, and every datapoint is hyperlinked back to the exact location in the original source document for auditability. The company sells to hedge funds, mutual funds, investment banks, equity research and private equity teams, and delivers the same dataset across a REST API, a hosted remote MCP server, an Excel add-in, prebuilt Data Sheets, the Scout AI modeling agent, and native cloud-warehouse shares via Snowflake, Databricks and AWS S3.
finops:
- has_sources: true
  method: derived
  name: Daloopa Finops
  primary_unit: ''
  service_category: ''
  slug: daloopa-finops
  template: true
image: https://avatars.githubusercontent.com/u/42851514?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.daloopa.com over HTTP; 9 tools listed.
  name: Daloopa MCP Server
  slug: daloopa
modified: '2026-09-16'
name: Daloopa
nav: Providers
network: true
overview: 'Daloopa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Auth API, Companies API, Consumption API, and 16 more. Tagged areas include Financial Data, Fundamental Data, Market Data, Investment Research, and Equity Research.


  The Daloopa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Daloopa''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 33 more developer resources.'
plans:
- name: Daloopa Plans Pricing
  plan_count: 0
  slug: daloopa-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Daloopa Rate Limits
  slug: daloopa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Daloopa API Rules
  rule_count: 60
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 14
  slug: daloopa-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.03
  coverage:
    artifact_dirs: 42
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 66.9
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 57.0
  provenance:
    conformance: derived
    contracts:
      callable: 84.2
      derived: 0
      marker_coverage: 94.7
      total: 19
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/daloopa/daloopa-2026-08-17T080848.png
security:
- kind: authentication
  name: Daloopa Authentication
  slug: daloopa-authentication
  summary_line: http/oauth2/apiKey · 4 schemes
- kind: domain-security
  name: Daloopa Domain Security
  slug: daloopa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Daloopa Trust Center
  slug: daloopa-trust-center
  summary_line: trust center published
skill_count: 21
skills:
- name: build-model
  slug: daloopa-build-model
  url: https://artifacts.apis.io/daloopa/skills/daloopa-build-model.md
- name: bull-bear
  slug: daloopa-bull-bear
  url: https://artifacts.apis.io/daloopa/skills/daloopa-bull-bear.md
- name: capital-allocation
  slug: daloopa-capital-allocation
  url: https://artifacts.apis.io/daloopa/skills/daloopa-capital-allocation.md
- name: comp-sheet
  slug: daloopa-comp-sheet
  url: https://artifacts.apis.io/daloopa/skills/daloopa-comp-sheet.md
- name: comps
  slug: daloopa-comps
  url: https://artifacts.apis.io/daloopa/skills/daloopa-comps.md
- name: dcf
  slug: daloopa-dcf
  url: https://artifacts.apis.io/daloopa/skills/daloopa-dcf.md
- name: earnings-flash
  slug: daloopa-earnings-flash
  url: https://artifacts.apis.io/daloopa/skills/daloopa-earnings-flash.md
- name: earnings-prep
  slug: daloopa-earnings-prep
  url: https://artifacts.apis.io/daloopa/skills/daloopa-earnings-prep.md
- name: earnings-review
  slug: daloopa-earnings-review
  url: https://artifacts.apis.io/daloopa/skills/daloopa-earnings-review.md
- name: guidance-tracker
  slug: daloopa-guidance-tracker
  url: https://artifacts.apis.io/daloopa/skills/daloopa-guidance-tracker.md
- name: ib-deck
  slug: daloopa-ib-deck
  url: https://artifacts.apis.io/daloopa/skills/daloopa-ib-deck.md
- name: industry
  slug: daloopa-industry
  url: https://artifacts.apis.io/daloopa/skills/daloopa-industry.md
- name: inflection
  slug: daloopa-inflection
  url: https://artifacts.apis.io/daloopa/skills/daloopa-inflection.md
- name: initiate
  slug: daloopa-initiate
  url: https://artifacts.apis.io/daloopa/skills/daloopa-initiate.md
- name: precedent-transactions
  slug: daloopa-precedent-transactions
  url: https://artifacts.apis.io/daloopa/skills/daloopa-precedent-transactions.md
- name: research-note
  slug: daloopa-research-note
  url: https://artifacts.apis.io/daloopa/skills/daloopa-research-note.md
- name: setup
  slug: daloopa-setup
  url: https://artifacts.apis.io/daloopa/skills/daloopa-setup.md
- name: supply-chain
  slug: daloopa-supply-chain
  url: https://artifacts.apis.io/daloopa/skills/daloopa-supply-chain.md
- name: tearsheet
  slug: daloopa-tearsheet
  url: https://artifacts.apis.io/daloopa/skills/daloopa-tearsheet.md
- name: unit-economics
  slug: daloopa-unit-economics
  url: https://artifacts.apis.io/daloopa/skills/daloopa-unit-economics.md
- name: working-capital
  slug: daloopa-working-capital
  url: https://artifacts.apis.io/daloopa/skills/daloopa-working-capital.md
slug: daloopa
tags:
- Financial Data
- Fundamental Data
- Market Data
- Investment Research
- Equity Research
- SEC Filings
- Earnings
- Fintech
- MCP
- Agent-Native
- Agent Skills
- Webhook
- Data Warehouse
website: https://daloopa.com/
---
