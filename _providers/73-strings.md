---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: 73 Strings Agentic Access
  operation_count: 23
  slug: 73-strings-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 6
apis:
- baseURL: https://api-accord-eut-73strings.azure-api.net/assetinfo
  baseurl_source: declared
  description: The **Asset Info APIs**, a RESTful service on 73 Strings, provides detailed company insights, enabling efficient portfolio management, investment analysis, and seamless data retrieval across an organi
  name: 73 Strings Asset Info API
  phrasing_intents:
  - id: getAttributeIDs
    intent: List an org's attribute IDs for data elements
    question: Which attribute IDs, names and categorical tags are defined for the entity attributes in my org?
  - id: getEntityBusinessUnits
    intent: List business units of a company
    question: Which business units belong to a company?
  - id: getEntityList
    intent: List funds and companies a user can access
    question: Which funds and companies does a user have access to?
  - id: getEntitySecuritiesList
    intent: List securities of a company
    question: What securities does a company hold?
  - id: getVersionList
    intent: List funds and companies a user can access
    question: Which funds and companies does this user have access to?
  phrasing_ops: 5
  slug: 73-strings-asset-info-api
- baseURL: https://api-accord-eut-73strings.azure-api.net/documents
  baseurl_source: contract
  description: The **Documents APIs**, a RESTful service on 73 Strings, provides a comprehensive information of the uploaded documents affiliated with the company in the funds across an organization in the 73 String
  name: 73 Strings Documents API
  phrasing_intents:
  - id: getDocumentDetailsByDocumentIDAndCompanyID
    intent: Download a document uploaded to an entity
    question: How do I download the content of a document uploaded to a company?
  - id: getDocumentIdForCompanyID
    intent: List documents uploaded to an entity
    question: Which documents have been uploaded to a company?
  phrasing_ops: 2
  slug: 73-strings-documents-api
- baseURL: https://api-accord-eut-73strings.azure-api.net/financial-data
  baseurl_source: contract
  description: 'The **Financial Data APIs**, a RESTful service on 73 Strings, allows to retrieve comprehensive information of attributes and their values on various cash flow dates in several tags of the Financials, '
  name: 73 Strings Financial Data API
  phrasing_intents:
  - id: getAllFinancialTexts
    intent: Get textual financial data across dates
    question: How do I pull text values of financial attributes like KPIs over a date range?
  - id: entityBuFinancialData
    intent: Get business unit financial data
    question: How do I get the financial data for a business unit within a company?
  - id: entityFinancialData
    intent: Get aggregated financial data for entities
    question: How do I get the aggregated financial data for several companies?
  - id: streamEntityFinancialData
    intent: Stream financial data for entities
    question: Can financial data be streamed in real time for many entities?
  - id: entitySecurityFinancialData
    intent: Get financial data for a company's securities
    question: How do I get the financial data for a specific security of a company?
  - id: companyFinancialData
    intent: Save financial data for a company
    question: How do I save financial statement metrics for a company?
  phrasing_ops: 6
  slug: 73-strings-financial-data-api
- baseURL: https://api-accord-eut-73strings.azure-api.net/qualitative-data
  baseurl_source: contract
  description: The **Qualitative Data APIs**, a RESTful service on the 73 Strings platform, provide structured access to narrative-driven company insights, enabling retrieval of qualitative analysis data such as str
  name: 73 Strings Qualitative Data API
  phrasing_intents:
  - id: getCustomAttributeDetails
    intent: Get custom attributes for entities
    question: How do I pull custom attribute values for several companies at once?
  - id: getGeneralDetails
    intent: Get general details for companies
    question: What is the name, industry and HQ of a company in my funds?
  - id: getQualitativeAnalysisData
    intent: Get qualitative commentary on a company
    question: What qualitative commentary has been added about a company in a fund?
  phrasing_ops: 3
  slug: 73-strings-qualitative-data-api
- baseURL: https://api-accord-eut-73strings.azure-api.net/transactions
  baseurl_source: contract
  description: The <b>Transaction APIs</b> enable external enterprise customers to <b>ingest and retrieve transaction ledger records</b> within the <b>73 Strings platform</b>.<br><br>These APIs are intended for <b>c
  name: 73 Strings Transaction API
  phrasing_intents:
  - id: unifiedTransaction-v2
    intent: Create or update transactions in bulk (V2)
    question: How do I bulk load transaction records into the 73 Strings platform with the v2 endpoint?
  - id: unifiedTransaction
    intent: Create or update transactions in bulk
    question: Can I upload several investment, realization and valuation transactions in one request?
  - id: getTransactionData
    intent: Get transaction ledger data
    question: How do I pull transaction ledger records for a reporting date?
  - id: getTransactionTypes
    intent: List transaction types
    question: What transaction types are configured for my organization?
  - id: getTransactionVersions
    intent: List transaction versions
    question: Which reporting versions exist for my organization?
  - id: GTN_FUND_TRANSACTION
    intent: Process fund-level GTN transactions
    question: How do I upload fund-level transactions for Gross to Net reporting?
  phrasing_ops: 6
  slug: 73-strings-transaction-api-api
- baseURL: https://api-accord-eut-73strings.azure-api.net/captable
  baseurl_source: contract
  description: The **Captable APIs**, a RESTful service on 73 Strings, provides comprehensive capital table data including securities, equity, cash positions, and key financial metrics for entities within an organiz
  name: 73 Strings cap table API
  phrasing_intents:
  - id: getCaptableData
    intent: Get a capital structure snapshot for an entity
    question: What does the cap table look like for a company entity on a given date?
  phrasing_ops: 1
  slug: 73-strings-cap-table-api
artifact_total: 22
collections:
- collection_type: open
  name: Asset Info API
  slug: open-73-strings-asset-info-api
- collection_type: open
  name: Captable API
  slug: open-73-strings-captable-api
- collection_type: open
  name: Documents API
  slug: open-73-strings-documents-api
- collection_type: open
  name: Financial Data API
  slug: open-73-strings-financial-data-api
- collection_type: open
  name: Qualitative Data API
  slug: open-73-strings-qualitative-data-api
- collection_type: open
  name: Transaction Transaction API API
  slug: open-73-strings-transaction-api-api
common:
- group: auth
  href: https://artifacts.apis.io/73-strings/security/73-strings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/73-strings-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/73-strings/agentic-access/73-strings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/73-strings-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/73-strings/authentication/73-strings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/73-strings-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.73strings.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-accord-eut-73strings.developer.azure-api.net/
- group: docs
  title: ''
  type: Documentation
  url: https://api-accord-eut-73strings.developer.azure-api.net/apis
- group: docs
  title: ''
  type: APIReference
  url: https://api-accord-eut-73strings.developer.azure-api.net/apis
- group: start
  title: ''
  type: SignUp
  url: https://api-accord-eut-73strings.developer.azure-api.net/signup
- group: start
  title: ''
  type: Login
  url: https://api-accord-eut-73strings.developer.azure-api.net/signin
- group: operate
  title: ''
  type: Support
  url: mailto:support@73strings.com
- group: company
  title: ''
  type: Blog
  url: https://www.73strings.com/insights/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/73Strings
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.73strings.com/terms-and-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.73strings.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.73strings.com/resources/about/
- group: design
  href: https://artifacts.apis.io/73-strings/conventions/73-strings-conventions.yml
  title: ''
  type: Conventions
  url: conventions/73-strings-conventions.yml
- group: design
  href: https://artifacts.apis.io/73-strings/errors/73-strings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/73-strings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/73-strings/lifecycle/73-strings-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/73-strings-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/73-strings/conformance/73-strings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/73-strings-conformance.yml
- group: design
  href: https://artifacts.apis.io/73-strings/data-model/73-strings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/73-strings-data-model.yml
- group: operate
  href: https://artifacts.apis.io/73-strings/rate-limits/73-strings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/73-strings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/73-strings/plans/73-strings-plans.yml
  title: ''
  type: Plans
  url: plans/73-strings-plans.yml
- group: agent
  href: https://artifacts.apis.io/73-strings/mcp/73-strings-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/73-strings-mcp.yml
- group: build
  href: https://artifacts.apis.io/73-strings/mcp/73-strings-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/73-strings-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/73-strings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/73-strings/llms/73-strings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/73-strings-llms.txt
- group: other
  href: https://artifacts.apis.io/73-strings/overlays/73-strings-asset-info-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/73-strings-asset-info-overlay.yaml
- group: other
  href: https://artifacts.apis.io/73-strings/overlays/73-strings-captable-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/73-strings-captable-overlay.yaml
- group: other
  href: https://artifacts.apis.io/73-strings/overlays/73-strings-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/73-strings-documents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/73-strings/overlays/73-strings-financial-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/73-strings-financial-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/73-strings/overlays/73-strings-qualitative-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/73-strings-qualitative-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/73-strings/overlays/73-strings-transaction-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/73-strings-transaction-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/73-strings/terms/73-strings-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/73-strings-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/73-strings/privacy/73-strings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/73-strings-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/73-strings/compliance/73-strings-compliance.yml
  title: ''
  type: Attestations
  url: compliance/73-strings-compliance.yml
- group: other
  href: https://artifacts.apis.io/73-strings/eligibility/73-strings-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/73-strings-eligibility.yml
created: '2026-08-05'
description: 73 Strings is an AI-powered financial technology company serving alternative asset managers in private equity, private credit, venture capital, infrastructure and multi-strategy funds. Its platform digitises the valuation and portfolio-monitoring lifecycle for illiquid assets through three products — 73 Value (audit-ready equity and credit valuations), 73 Monitor (portfolio monitoring and analytics) and 73 Extract (AI extraction of unstructured private-market documents into structured data). 73 Strings exposes a REST API surface through Microsoft Azure API Management developer portals, covering asset information, cap tables, documents, financial data, qualitative data and transaction-ledger ingestion, all authenticated with a subscription key and scoped by organization and user identifiers. The company is headquartered in Paris with offices in London, New York, San Francisco, Singapore, Riyadh, Abu Dhabi, Bengaluru and Hyderabad, and is backed by Blackstone, Goldman Sachs, Hamilton
  Lane, Golub Capital and Broadhaven.
finops:
- has_sources: true
  method: derived
  name: 73 Strings Finops
  primary_unit: ''
  service_category: ''
  slug: 73-strings-finops
  template: true
image: https://backend.73strings.com/wp-content/uploads/73-Intelligence_image-1.png
layout: provider
modified: '2026-09-16'
name: 73 Strings
nav: Providers
network: true
overview: '73 Strings publishes 6 API contracts indexed on the [APIs.io](https://apis.io/) network, including Asset Info API, Documents API, Financial Data API, and 3 more. Tagged areas include Private Markets, Valuation, Portfolio Monitoring, Private Equity, and Private Credit.


  The 73 Strings catalog on APIs.io includes 1 Spectral governance ruleset.


  73 Strings'' developer surface includes authentication, documentation, API reference, signup flow, support, engineering blog, and 30 more developer resources.'
plans:
- name: 73 Strings Plans
  plan_count: 4
  slug: 73-strings-plans
random_paper: 9
rate_limits:
- limit_count: 5
  name: 73 Strings Rate Limits
  slug: 73-strings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: 73 Strings API Rules
  rule_count: 71
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 13
  slug: 73-strings-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.03
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/73-strings/73-strings-2026-08-07T160710.png
security:
- kind: authentication
  name: 73 Strings Authentication
  slug: 73-strings-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: 73 Strings Domain Security
  slug: 73-strings-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Assemble a cap table and diligence pack for a portfolio company
  slug: 73-strings-captable-and-diligence-pack
  url: https://artifacts.apis.io/73-strings/skills/73-strings-captable-and-diligence-pack.md
- name: Ingest a transaction ledger in bulk
  slug: 73-strings-ingest-transaction-ledger
  url: https://artifacts.apis.io/73-strings/skills/73-strings-ingest-transaction-ledger.md
- name: Pull financials for a portfolio company
  slug: 73-strings-pull-portfolio-financials
  url: https://artifacts.apis.io/73-strings/skills/73-strings-pull-portfolio-financials.md
slug: 73-strings
tags:
- Private Markets
- Valuation
- Portfolio Monitoring
- Private Equity
- Private Credit
- Venture Capital
- Alternative Assets
- Financial Data
- Data Extraction
- Fintech
- Asset Management
- Azure API Management
website: https://www.73strings.com/
---
