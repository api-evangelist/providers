---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Standard Metrics Agentic Access
  operation_count: 34
  slug: standard-metrics-agentic-access
  summary_line: 34 operations · 14 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The budgets API from Standard Metrics — 1 operation(s) for budgets.
  name: Standard Metrics Budgets API
  phrasing_intents:
  - id: budgets_list
    intent: List a company's budgets
    question: What budgets exist for a company?
  phrasing_ops: 1
  slug: standard-metrics-budgets-api
- baseURL: https://app.standardmetrics.io
  baseurl_source: contract
  description: The cap_table API from Standard Metrics — 10 operation(s) for cap_table.
  name: Standard Metrics Cap Table API
  phrasing_intents:
  - id: get_financing_events
    intent: Get a portfolio company's financing rounds
    question: What stage and pre-money valuation did a portfolio company raise at?
  - id: get_share_classes
    intent: Get a company's share classes
    question: What share classes exist on a portfolio company's cap table?
  - id: get_transactions
    intent: Get a company's transactions
    question: What sales, conversions and exercises have happened on a company's cap table?
  - id: get_securities
    intent: Get a company's securities
    question: Which securities are held in a portfolio company's cap table?
  - id: add_share_classes
    intent: Add share classes to a cap table
    question: How do I add new share classes to a portfolio company?
  - id: add_financing_rounds
    intent: Add financing rounds to cap tables
    question: How do I add a new financing round to several portfolio companies?
  - id: upsert_overrides
    intent: Set ownership, valuation and fair value overrides
    question: How do I override a portfolio company's ownership percentage?
  - id: add_transactions
    intent: Add sales, conversions and exercises to a cap table
    question: How do I record a sale of securities on a company's cap table?
  phrasing_ops: 10
  slug: standard-metrics-cap-table-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The companies API from Standard Metrics — 3 operation(s) for companies.
  name: Standard Metrics Companies API
  phrasing_intents:
  - id: companies_list
    intent: List companies
    question: Which companies are in my firm's portfolio?
  - id: companies_create
    intent: Create a company
    question: How do I add a new company to the portfolio?
  - id: companies_partial_update
    intent: Update a company
    question: Can I change the investment lead on a company?
  - id: companies_logo_create
    intent: Upload a company logo
    question: How do I upload a logo for a company?
  phrasing_ops: 4
  slug: standard-metrics-companies-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The custom-columns API from Standard Metrics — 3 operation(s) for custom-columns.
  name: Standard Metrics Custom Columns API
  phrasing_intents:
  - id: custom-columns_list
    intent: Get custom column values for a company
    question: How do I see the custom column values set on a company?
  - id: custom-columns_options_list
    intent: List custom column options
    question: What options are available for a select custom column?
  - id: custom-columns_values_update
    intent: Update custom column values for a company
    question: How do I change the values of custom columns on a company?
  phrasing_ops: 3
  slug: standard-metrics-custom-columns-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The documents API from Standard Metrics — 2 operation(s) for documents.
  name: Standard Metrics Documents API
  phrasing_intents:
  - id: documents_list
    intent: List a company's documents
    question: Which documents have been uploaded to a company's library?
  - id: documents_create
    intent: Upload a document to a company
    question: How do I add a PDF or spreadsheet to a company's document library?
  - id: documents_download_list
    intent: Download a document
    question: How do I download a document from the library?
  phrasing_ops: 3
  slug: standard-metrics-documents-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The firm-details API from Standard Metrics — 1 operation(s) for firm-details.
  name: Standard Metrics Firm Details API
  phrasing_intents:
  - id: firm-details_read
    intent: Get the current user's information
    question: Which user is my API token authenticated as?
  phrasing_ops: 1
  slug: standard-metrics-firm-details-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The funds API from Standard Metrics — 1 operation(s) for funds.
  name: Standard Metrics Funds API
  phrasing_intents:
  - id: funds_list
    intent: List funds
    question: Which funds does my firm manage?
  phrasing_ops: 1
  slug: standard-metrics-funds-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The information-reports API from Standard Metrics — 1 operation(s) for information-reports.
  name: Standard Metrics Information Reports API
  phrasing_intents:
  - id: information-reports_list
    intent: List information reports
    question: Which documents, metrics and outstanding requirements are in my information reports?
  phrasing_ops: 1
  slug: standard-metrics-information-reports-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The information-requests API from Standard Metrics — 1 operation(s) for information-requests.
  name: Standard Metrics Information Requests API
  phrasing_intents:
  - id: information-requests_list
    intent: List information requests
    question: Which information requests have been sent to my firm?
  phrasing_ops: 1
  slug: standard-metrics-information-requests-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The metrics API from Standard Metrics — 3 operation(s) for metrics.
  name: Standard Metrics API
  phrasing_intents:
  - id: metrics_list
    intent: List a company's metrics
    question: How do I pull a company's revenue and expense metrics for a date range?
  - id: metrics_create
    intent: Upload metrics data for a company
    question: How do I upload new standard or custom metrics for a company?
  - id: metrics_options_list
    intent: List available metrics and categories
    question: What metric categories and types are available for a firm?
  - id: metrics_delete
    intent: Delete a metric
    question: How do I delete a single metric datum?
  phrasing_ops: 4
  slug: standard-metrics-metrics-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The notes API from Standard Metrics — 1 operation(s) for notes.
  name: Standard Metrics Notes API
  phrasing_intents:
  - id: notes_list
    intent: List notes for a company
    question: What notes have been written about a company?
  - id: notes_create
    intent: Write notes for a company
    question: Can I write notes for a company?
  phrasing_ops: 2
  slug: standard-metrics-notes-api
- baseURL: https://api.standardmetrics.io
  baseurl_source: contract
  description: The O API from Standard Metrics — 1 operation(s) for o.
  name: Standard Metrics O API
  phrasing_intents:
  - id: postOToken
    intent: Get an API access token
    question: How do I get an access token for the Standard Metrics API?
  phrasing_ops: 1
  slug: standard-metrics-o-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The users API from Standard Metrics — 1 operation(s) for users.
  name: Standard Metrics Users API
  phrasing_intents:
  - id: users_list
    intent: List users in the firm
    question: Which users are in my firm?
  phrasing_ops: 1
  slug: standard-metrics-users-api
- baseURL: https://api.standardmetrics.io/v1
  baseurl_source: declared
  description: The whoami API from Standard Metrics — 1 operation(s) for whoami.
  name: Standard Metrics Whoami API
  phrasing_intents:
  - id: whoami_read
    intent: Get the authenticated user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: standard-metrics-whoami-api
artifact_total: 39
collections:
- collection_type: open
  name: OAuth Token budgets API
  slug: open-standard-metrics-budgets-api
- collection_type: open
  name: OAuth Token budgets cap_table API
  slug: open-standard-metrics-cap-table-api
- collection_type: open
  name: OAuth Token budgets companies API
  slug: open-standard-metrics-companies-api
- collection_type: open
  name: OAuth Token budgets custom-columns API
  slug: open-standard-metrics-custom-columns-api
- collection_type: open
  name: OAuth Token budgets documents API
  slug: open-standard-metrics-documents-api
- collection_type: open
  name: OAuth Token budgets firm-details API
  slug: open-standard-metrics-firm-details-api
- collection_type: open
  name: OAuth Token budgets funds API
  slug: open-standard-metrics-funds-api
- collection_type: open
  name: OAuth Token budgets information-reports API
  slug: open-standard-metrics-information-reports-api
- collection_type: open
  name: OAuth Token budgets information-requests API
  slug: open-standard-metrics-information-requests-api
- collection_type: open
  name: OAuth Token budgets metrics API
  slug: open-standard-metrics-metrics-api
- collection_type: open
  name: OAuth Token budgets notes API
  slug: open-standard-metrics-notes-api
- collection_type: open
  name: OAuth Token budgets O API
  slug: open-standard-metrics-o-api
- collection_type: open
  name: OAuth Token budgets users API
  slug: open-standard-metrics-users-api
- collection_type: open
  name: OAuth Token budgets whoami API
  slug: open-standard-metrics-whoami-api
common:
- group: other
  href: https://artifacts.apis.io/standard-metrics/capabilities/standard-metrics-capability-edges.yml
  title: Standard Metrics Business Capability Map
  type: CapabilityMap
  url: capabilities/standard-metrics-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://standardmetrics.io/feed/
- group: other
  href: https://artifacts.apis.io/standard-metrics/overlays/standard-metrics-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/standard-metrics-auth-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://standardmetrics.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.standardmetrics.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.standardmetrics.io/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.standardmetrics.io/api-reference/setting-up
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.standardmetrics.io/guides/initialsetup
- group: company
  title: ''
  type: Blog
  url: https://standardmetrics.io/blog-posts/
- group: operate
  title: ''
  type: Support
  url: https://standardmetrics.io/faq/
- group: start
  title: ''
  type: SignUp
  url: https://standardmetrics.io/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://standardmetrics.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standardmetrics.io/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.standardmetrics.io/changelog
- group: auth
  href: https://artifacts.apis.io/standard-metrics/authentication/standard-metrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/standard-metrics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/standard-metrics/scopes/standard-metrics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/standard-metrics-scopes.yml
- group: agent
  href: https://artifacts.apis.io/standard-metrics/mcp/standard-metrics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/standard-metrics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/standard-metrics/llms/standard-metrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standard-metrics-llms.txt
- group: agent
  href: https://artifacts.apis.io/standard-metrics/well-known/standard-metrics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/standard-metrics-well-known.yml
- group: design
  href: https://artifacts.apis.io/standard-metrics/errors/standard-metrics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/standard-metrics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/standard-metrics/lifecycle/standard-metrics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/standard-metrics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/standard-metrics/lifecycle/standard-metrics-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/standard-metrics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/standard-metrics/conventions/standard-metrics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/standard-metrics-conventions.yml
- group: operate
  href: https://artifacts.apis.io/standard-metrics/rate-limits/standard-metrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/standard-metrics-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/standard-metrics/changelog/standard-metrics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/standard-metrics-changelog.yml
- group: design
  href: https://artifacts.apis.io/standard-metrics/conformance/standard-metrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/standard-metrics-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://standardmetrics.io/security/
- group: design
  href: https://artifacts.apis.io/standard-metrics/data-model/standard-metrics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/standard-metrics-data-model.yml
- group: agent
  href: https://artifacts.apis.io/standard-metrics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/standard-metrics/agentic-access/standard-metrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/standard-metrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/standard-metrics/security/standard-metrics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/standard-metrics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/standard-metrics/security/standard-metrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standard-metrics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/standard-metrics/terms/standard-metrics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/standard-metrics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/standard-metrics/privacy/standard-metrics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/standard-metrics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/standard-metrics/compliance/standard-metrics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/standard-metrics-compliance.yml
- group: other
  href: https://artifacts.apis.io/standard-metrics/eligibility/standard-metrics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/standard-metrics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/standard-metrics/ai-preferences/standard-metrics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/standard-metrics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/standard-metrics/data-license/standard-metrics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/standard-metrics-data-license.yml
created: '2026-07-17'
description: Standard Metrics is an AI-driven portfolio management platform for venture capital and private equity firms. It centralizes portfolio company performance data, financial metrics, documents, cap-table and investment data, and notes so investors can streamline portfolio reviews, audits, and LP reporting while reducing the reporting burden on portfolio companies. Standard Metrics exposes a REST API (OAuth2 client-credentials, Bearer tokens) covering companies, metrics, budgets, documents, funds, information requests, notes, users, and a beta Investment Data API for cap-table financing events, securities, share classes, and transactions. It also publishes two official remote MCP servers that connect Claude, ChatGPT, and other LLM clients directly to firm data.
image: https://standardmetrics.io/wp-content/uploads/2024/07/Standard-Metrics-Thumbnail.jpg
layout: provider
mcp_servers:
- description: Standard Metrics publishes two official remote MCP servers. The primary data server connects MCP-compatible clients (Claude, ChatGPT) directly to a firm's portfolio data via Streamable HTTP; the API-d
  name: Standard Metrics MCP Server
  slug: standard-metrics-mcp-yml
modified: '2026-10-06'
name: Standard Metrics
nav: Providers
network: true
overview: 'Standard Metrics publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Budgets API, Cap Table API, Companies API, and 11 more. Tagged areas include Company, Venture Capital, Private Equity, Portfolio Management, and Financial Data.


  The Standard Metrics catalog on APIs.io includes 1 Spectral governance ruleset.


  Standard Metrics'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, changelog, and 31 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 2
  name: Standard Metrics Rate Limits
  slug: standard-metrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Standard Metrics API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 8
  slug: standard-metrics-rules
scopes:
- name: Standard Metrics Scopes
  scope_count: 3
  slug: standard-metrics-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 53.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.21
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/standard-metrics/standard-metrics-2026-08-17T082103.png
security:
- kind: authentication
  name: Standard Metrics Authentication
  slug: standard-metrics-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Standard Metrics Domain Security
  slug: standard-metrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Standard Metrics Trust Center
  slug: standard-metrics-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Pull portfolio company metrics
  slug: standard-metrics-pull-portfolio-metrics
  url: https://artifacts.apis.io/standard-metrics/skills/standard-metrics-pull-portfolio-metrics.md
- name: Read a company cap table
  slug: standard-metrics-read-cap-table
  url: https://artifacts.apis.io/standard-metrics/skills/standard-metrics-read-cap-table.md
- name: Write metrics for a company
  slug: standard-metrics-write-metrics
  url: https://artifacts.apis.io/standard-metrics/skills/standard-metrics-write-metrics.md
slug: standard-metrics
tags:
- Company
- Venture Capital
- Private Equity
- Portfolio Management
- Financial Data
- Investment Data
- Cap Table
- Metrics
- Reporting
- MCP
website: https://standardmetrics.io
---
