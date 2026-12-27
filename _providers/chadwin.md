---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Financial data API for US-listed companies, KPIs, reports, and more.
  name: Chadwin API
  slug: chadwin-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Search US-listed companies by name, ticker, or CIK, and retrieve company details.
  name: Chadwin Companies API
  phrasing_intents:
  - id: searchCompanies
    intent: Search stored companies
    question: Which companies match a ticker, name or CIK?
  - id: getCompany
    intent: Get a company by ticker or CIK
    question: What does Chadwin know about a company with a given ticker?
  phrasing_ops: 2
  slug: chadwin-companies-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Issuer-specific operating KPIs with annual, half-year and quarterly values from original SEC filing documents. Free subscriber beta.
  name: Chadwin Company KPIs API
  phrasing_intents:
  - id: getCompanyKpis
    intent: Get a company's KPIs with SEC citations
    question: What revenue and profit did a company report, with the SEC filings cited?
  phrasing_ops: 1
  slug: chadwin-company-kpis-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Retrieve annual and quarterly company reports as cleaned HTML, and follow updates for Forms 10-K, 10-Q, 20-F, and 40-F and their amendments.
  name: Chadwin Company reports API
  phrasing_intents:
  - id: listCompanyReports
    intent: List a company's annual and quarterly reports
    question: How do I get a company's 10-K and 10-Q filings for a fiscal year?
  - id: getCompanyReportByAccession
    intent: Get metadata for an annual or quarterly report
    question: How do I get the metadata for an annual or quarterly filing by SEC accession number?
  - id: getCompanyReportHtml
    intent: Get a report's full HTML content
    question: How do I fetch the full HTML text of an annual report?
  - id: listCompanyReportFeed
    intent: List new company report publications
    question: Which new 10-K, 10-Q, 20-F or 40-F reports have been published?
  phrasing_ops: 4
  slug: chadwin-company-reports-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Retrieve 8-K and 6-K reports with readable exhibits in one HTML response, and follow new reports and amendments through the update feed.
  name: Chadwin Current reports API
  phrasing_intents:
  - id: listCurrentReports
    intent: List 8-K and 6-K current reports
    question: What 8-K and 6-K reports were filed from a given date?
  - id: getCurrentReport
    intent: Get one current report
    question: What is the event or report date of a single current report?
  - id: getCurrentReportHtml
    intent: Get the HTML of a current report
    question: Can I get the cleaned HTML of a current report with exhibits?
  - id: listCurrentReportFeed
    intent: List new current report updates
    question: What's the latest 8-K or 6-K filing or amendment?
  phrasing_ops: 4
  slug: chadwin-current-reports-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Find transactions on Forms 4 and 5, retrieve Form 3, 4, and 5 filings, and find proposed sales on Form 144. Use the insider activity feed for new Forms 3, 4, 5, and 144, or the insider transaction fee
  name: Chadwin Insider activity API
  phrasing_intents:
  - id: listInsiderTransactions
    intent: List insider transactions
    question: Which insider transactions were filed between two dates?
  - id: getInsiderFiling
    intent: Get one insider filing
    question: What does a single Form 4 or Form 5 filing contain?
  - id: listProposedSales
    intent: List proposed sales
    question: Which proposed sales were filed between two dates?
  - id: getProposedSaleFiling
    intent: Get one proposed sale filing
    question: What does a Form 144 proposed sale filing include?
  - id: listInsiderActivityFeed
    intent: Read insider activity events
    question: Can I get Form 3, Form 4 and Form 144 insider events together in one stream?
  - id: listInsiderTransactionFeed
    intent: Read Form 4 and Form 5 transactions
    question: How do I get only Form 4 and Form 5 transaction rows?
  phrasing_ops: 6
  slug: chadwin-insider-activity-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Find institutional managers and reporting periods, retrieve Form 13F filings and holdings, and view a manager's holdings and consolidated positions. Follow new Forms 13F-HR and 13F-NT and their amendm
  name: Chadwin Institutional holdings API
  phrasing_intents:
  - id: listInstitutionalManagers
    intent: List institutional managers
    question: Which institutional managers file Form 13F?
  - id: searchInstitutionalManagers
    intent: Search institutional managers
    question: How do I find an institutional manager by name or CIK?
  - id: getInstitutionalManager
    intent: Get an institutional manager
    question: What is the latest effective holdings period for a manager?
  - id: listInstitutionalManagerPeriods
    intent: List a manager's report periods
    question: Which report periods has a manager filed?
  - id: listInstitutionalManagerHoldings
    intent: List a manager's holdings for a period
    question: What securities did a manager hold in a given quarter?
  - id: listInstitutionalManagerPositions
    intent: List a manager's consolidated positions
    question: What are a manager's consolidated economic positions for a period?
  - id: getInstitutionalFiling
    intent: Get an institutional filing
    question: What metadata is stored for one 13F filing?
  - id: listInstitutionalFilingHoldings
    intent: List a filing's as-filed holdings
    question: What did a manager report in a filing before restatements?
  phrasing_ops: 9
  slug: chadwin-institutional-holdings-api
- baseURL: https://api.chadwin.co
  baseurl_source: declared
  description: Annual financial statements and financial metrics.
  name: Chadwin Normalized financial statements API
  phrasing_intents:
  - id: getCompanyFinancialStatements
    intent: Get a company's annual financial statements
    question: Can I pull a company's annual financial statements from its SEC filings?
  phrasing_ops: 1
  slug: chadwin-normalized-financial-statements-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/chadwin/capabilities/chadwin-capability-edges.yml
  title: Chadwin Business Capability Map
  type: CapabilityMap
  url: capabilities/chadwin-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/chadwin/rules/chadwin-rules.yml
  title: ''
  type: Spectral
  url: rules/chadwin-rules.yml
- group: design
  href: https://artifacts.apis.io/chadwin/json-ld/chadwin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chadwin-context.jsonld
- group: design
  href: https://artifacts.apis.io/chadwin/vocabulary/chadwin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chadwin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chadwin/conformance/chadwin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chadwin-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/chadwin/plans/chadwin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chadwin-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chadwin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chadwin/data-model/chadwin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chadwin-data-model.yml
- group: auth
  href: https://artifacts.apis.io/chadwin/security/chadwin-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chadwin-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/chadwin/errors/chadwin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chadwin-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/chadwin/llms/chadwin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chadwin-llms.txt
- group: auth
  href: https://artifacts.apis.io/chadwin/well-known/chadwin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chadwin-security.txt
- group: auth
  href: https://artifacts.apis.io/chadwin/well-known/chadwin-chadwin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chadwin-chadwin-security.txt
- group: auth
  href: https://artifacts.apis.io/chadwin/well-known/chadwin-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chadwin-api-security.txt
- group: agent
  href: https://artifacts.apis.io/chadwin/well-known/chadwin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chadwin-well-known.yml
- group: other
  href: https://artifacts.apis.io/chadwin/hosts/chadwin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chadwin-hosts.yml
- group: other
  href: https://artifacts.apis.io/chadwin/vendors/chadwin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chadwin-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chadwinco
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.chadwin.co</span
- group: auth
  href: https://artifacts.apis.io/chadwin/security/chadwin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chadwin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chadwin/security/chadwin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chadwin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chadwin.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chadwin.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.chadwin.co/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chadwin.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.chadwin.co/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.chadwin.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chadwin.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chadwin.co/privacy
- group: commercial
  href: https://artifacts.apis.io/chadwin/terms/chadwin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chadwin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chadwin/privacy/chadwin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chadwin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chadwin/eligibility/chadwin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chadwin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chadwin/ai-preferences/chadwin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chadwin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chadwin/data-license/chadwin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chadwin-data-license.yml
created: '2026-10-16'
description: Chadwin is a technology company specializing in advanced data analytics and integration solutions for enterprises. Founded in 2020, Chadwin provides a suite of APIs that enable seamless data ingestion, transformation, and real-time analytics across multiple platforms. Their platform supports robust security features, scalable architecture, and comprehensive documentation to help developers integrate their services quickly and efficiently. The company focuses on delivering high-performance, reliable APIs that empower businesses to unlock insights from their data and drive informed decision-making.
finops:
- has_sources: true
  method: derived
  name: Chadwin Finops
  primary_unit: ''
  service_category: ''
  slug: chadwin-finops
  template: true
image: https://www.chadwin.co/open-graph.png
json_schemas:
- name: CompanyFinancialStatementsResponse
  property_count: 2
  slug: chadwin-company-financial-statements-response
- name: CompanyKpisResponse
  property_count: 2
  slug: chadwin-company-kpis-response
- name: CompanyReferenceResponse
  property_count: 1
  slug: chadwin-company-reference-response
- name: CompanyReportPage
  property_count: 3
  slug: chadwin-company-report-page
- name: CompanyReportResponse
  property_count: 9
  slug: chadwin-company-report-response
- name: CompanySearchResponse
  property_count: 1
  slug: chadwin-company-search-response
- name: CurrentReportFeedPage
  property_count: 3
  slug: chadwin-current-report-feed-page
- name: CurrentReportPage
  property_count: 3
  slug: chadwin-current-report-page
- name: CurrentReport
  property_count: 12
  slug: chadwin-current-report
- name: InsiderFilingDocument
  property_count: 17
  slug: chadwin-insider-filing-document
- name: InstitutionalFilingDetailResponse
  property_count: 13
  slug: chadwin-institutional-filing-detail-response
- name: ProposedSaleFilingDetail
  property_count: 13
  slug: chadwin-proposed-sale-filing-detail
- name: ProposedSalesResponse
  property_count: 3
  slug: chadwin-proposed-sales-response
jsonld:
- class_count: 91
  name: Chadwin Context
  property_count: 299
  slug: chadwin-context
layout: provider
modified: '2026-10-16'
name: Chadwin
nav: Providers
network: true
overview: 'Chadwin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Companies API, Company KPIs API, Company reports API, and 5 more. Tagged areas include Company, Data Analytics, Integration, and Enterprise.


  The Chadwin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chadwin''s developer surface includes documentation, API reference, pricing, signup flow, engineering blog, and 29 more developer resources.'
plans:
- name: Chadwin Plans Pricing
  plan_count: 2
  slug: chadwin-plans-pricing
- name: Chadwin Price Estimates
  plan_count: 0
  slug: chadwin-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Chadwin API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: chadwin-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 38.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 10.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 38.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chadwin/chadwin-2026-11-03T123753.png
security:
- kind: domain-security
  name: Chadwin Domain Security
  slug: chadwin-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Chadwin Vulnerability Disclosure
  slug: chadwin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chadwin
tags:
- Company
- Data Analytics
- Integration
- Enterprise
website: https://chadwin.co/
---
