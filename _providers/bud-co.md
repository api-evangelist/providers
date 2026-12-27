---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 1
  name: Bud Financial Agentic Access
  operation_count: 154
  slug: bud-co-agentic-access
  summary_line: 154 operations · 61 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manage virtual "buckets" for grouping and aggregating transactions by their underlying categories. Use this for retrieving financial data for customers of the Assess Dashboard (where the `bucket_id` i
  name: Bud Financial Aggregation Buckets API
  slug: bud-co-aggregation-buckets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manipulate Transactions held on the Bud platform by finding similar transactions and submitting corrections.
  name: Bud Financial Correct Financial Data API
  slug: bud-co-correct-financial-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: 'Create a new connection to an Open Banking provider by using either: (i) Bud''s configurable frontend UI (__Bud Connect__), built to maximise conversion; or (ii) Bud''s individual API endpoints to help '
  name: Bud Financial Create a Connection API
  slug: bud-co-create-a-connection-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Understand and target messaging to your customers more effectively by defining your own custom insights.
  name: Bud Financial Custom Insights API
  slug: bud-co-custom-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create a link for a customer to follow, which will allow them to connect their bank accounts and submit their financial data for the application.
  name: Bud Financial Customer Application Links API
  slug: bud-co-customer-application-links-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Create, retrieve and manage financial applications for customers using the Assess product. Applications created on this platform can be viewed using the Assess Dashboard to observe application statuse
  name: Bud Financial Customer Applications API
  slug: bud-co-customer-applications-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's debts.
  name: Bud Financial Debt Collection Finder API
  slug: bud-co-debt-collection-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Obtain greater context to Bud's enrichment services.
  name: Bud Financial Enrichment Resources API
  slug: bud-co-enrichment-resources-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Breakdown your customer's income and expenditure based on Bud's enrichments to help orientate their financial world.
  name: Bud Financial Enrichment Totals API
  slug: bud-co-enrichment-totals-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: A collection of frontend widgets representing customer financial data.
  name: Bud Financial Frontend Widgets API
  slug: bud-co-frontend-widgets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's income.
  name: Bud Financial Income Finder API
  slug: bud-co-income-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Initiate the asynchronous process of pushing a customer's account information (i.e. first party data) onto the Bud platform. These asynchronous requests create a task to store the given accounts or tr
  name: Bud Financial Ingest First Party Data API
  slug: bud-co-ingest-first-party-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Authenticates and securely creates a new payment from a customer’s chosen account(s) using Bud's regulatory licence as a [Third Party Provider (TPP)](https://www.openbanking.org.uk/providers/third-par
  name: Bud Financial Initiate Payment - Bud license API
  slug: bud-co-initiate-payment-bud-license-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Authenticates and securely creates a new payment from a customer’s chosen account(s) using your organisation's regulatory permission as a Payment Initiation Service Provider (PISP).
  name: Bud Financial Initiate Payment - Client license API
  slug: bud-co-initiate-payment-client-license-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's loans.
  name: Bud Financial Loan Finder API
  slug: bud-co-loan-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: 'Different endpoints that allow to to manage an existing customer connection. This includes the ability to: (i) Refresh the data associated with a given connection, pulling in the latest account inform'
  name: Bud Financial Manage a Connection API
  slug: bud-co-manage-a-connection-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manage the number of customers registered onto the Bud platform.
  name: Bud Financial Manage Customers API
  slug: bud-co-manage-customers-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manipulate Transactions held on the Bud platform by removing data, submitting corrections, or adding tags through different rulesets.
  name: Bud Financial Manage Financial Data API
  slug: bud-co-manage-financial-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Manage payments to initiated through Bud's Payments API
  name: Bud Financial Manage Payments API
  slug: bud-co-manage-payments-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's financial products.
  name: Bud Financial Product Finder API
  slug: bud-co-product-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information relating to any regularity found across certain groups of transactions within your customer's accounts.
  name: Bud Financial Regular Payments Finder API
  slug: bud-co-regular-payments-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve a customer's actionable insights generated from their financial data.
  name: Bud Financial Retrieve Actionable Insights API
  slug: bud-co-retrieve-actionable-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Breakdown your customer's transactions by fixed/flexible spend and discretionary vs non discretionary high-level totals.
  name: Bud Financial Retrieve Affordability Report API
  slug: bud-co-retrieve-affordability-report-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: 'Breakdown your customer''s transactions by fixed/flexible spend and discretionary vs non discretionary high-level totals. Retrieve Affordability Report V2 endpoints are designed to closely reflect the '
  name: Bud Financial Retrieve Affordability Report V2 API
  slug: bud-co-retrieve-affordability-report-v2-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve a customer's report insights generated from their financial data. In contrast to the alert style actionable insights, these insights should be used more as a summary.
  name: Bud Financial Retrieve Affordability Risk Insights API
  slug: bud-co-retrieve-affordability-risk-insights-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve Characteristics associated with an individual Customer based on their financial data.
  name: Bud Financial Retrieve Customer Characteristics API
  slug: bud-co-retrieve-customer-characteristics-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve a customer's financial data from a range of sources.
  name: Bud Financial Retrieve Financial Data API
  slug: bud-co-retrieve-financial-data-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Savings goals management API V2.
  name: Bud Financial Savings Goals V2 API
  slug: bud-co-savings-goals-v2-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Spending budgets management API.
  name: Bud Financial Spending Budgets API
  slug: bud-co-spending-budgets-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Find information regarding your customer's subscriptions.
  name: Bud Financial Subscription Finder API
  slug: bud-co-subscription-finder-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Allows customers to search & ask questions about their financial transactions.
  name: Bud Financial Transaction Search API
  slug: bud-co-transaction-search-api
- baseURL: https://api-sandbox.thisisbud.com
  baseurl_source: declared
  description: Retrieve and manage access and refresh tokens to authenticate to the Bud platform via OAuth2 protocol.
  name: Bud Financial O Auth2 API
  slug: bud-co-oauth2-api
artifact_total: 79
collections:
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets API'
  slug: open-bud-co-aggregation-buckets-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Correct Financial Data API'
  slug: open-bud-co-correct-financial-data-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Create a Connection API'
  slug: open-bud-co-create-a-connection-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Custom Insights API'
  slug: open-bud-co-custom-insights-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Customer Application Links API'
  slug: open-bud-co-customer-application-links-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Customer Applications API'
  slug: open-bud-co-customer-applications-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Debt Collection Finder API'
  slug: open-bud-co-debt-collection-finder-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Enrichment Resources API'
  slug: open-bud-co-enrichment-resources-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Enrichment Totals API'
  slug: open-bud-co-enrichment-totals-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Frontend Widgets API'
  slug: open-bud-co-frontend-widgets-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Income Finder API'
  slug: open-bud-co-income-finder-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Ingest First Party Data API'
  slug: open-bud-co-ingest-first-party-data-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Initiate Payment - Bud license API'
  slug: open-bud-co-initiate-payment-bud-license-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Initiate Payment - Client license API'
  slug: open-bud-co-initiate-payment-client-license-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Loan Finder API'
  slug: open-bud-co-loan-finder-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Manage a Connection API'
  slug: open-bud-co-manage-a-connection-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Manage Customers API'
  slug: open-bud-co-manage-customers-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Manage Financial Data API'
  slug: open-bud-co-manage-financial-data-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Manage Payments API'
  slug: open-bud-co-manage-payments-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets OAuth2 API'
  slug: open-bud-co-oauth2-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Product Finder API'
  slug: open-bud-co-product-finder-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Regular Payments Finder API'
  slug: open-bud-co-regular-payments-finder-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Retrieve Actionable Insights API'
  slug: open-bud-co-retrieve-actionable-insights-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Retrieve Affordability Report API'
  slug: open-bud-co-retrieve-affordability-report-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Retrieve Affordability Report V2 API'
  slug: open-bud-co-retrieve-affordability-report-v2-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Retrieve Affordability Risk Insights API'
  slug: open-bud-co-retrieve-affordability-risk-insights-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Retrieve Customer Characteristics API'
  slug: open-bud-co-retrieve-customer-characteristics-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Retrieve Financial Data API'
  slug: open-bud-co-retrieve-financial-data-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Savings Goals V2 API'
  slug: open-bud-co-savings-goals-v2-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Spending Budgets API'
  slug: open-bud-co-spending-budgets-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Subscription Finder API'
  slug: open-bud-co-subscription-finder-api
- collection_type: open
  name: 'Bud API Services: Documentation Aggregation Buckets Transaction Search API'
  slug: open-bud-co-transaction-search-api
- collection_type: open
  name: 'Bud API Services: Documentation'
  slug: open-bud-platform
common:
- group: commercial
  href: https://artifacts.apis.io/bud-co/plans/bud-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bud-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bud-co/rate-limits/bud-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bud-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bud-co/finops/bud-co-finops.yml
  title: ''
  type: FinOps
  url: finops/bud-co-finops.yml
- group: other
  href: https://artifacts.apis.io/bud-co/capabilities/bud-co-capability-edges.yml
  title: Bud Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/bud-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bud-co/agentic-access/bud-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bud-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bud-co/security/bud-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bud-co-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bud-co/authentication/bud-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bud-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bud-co/scopes/bud-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bud-co-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://bud.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thisisbud.com
- group: start
  title: ''
  type: Console
  url: https://console.thisisbud.com
- group: operate
  title: ''
  type: Support
  url: https://support.thisisbud.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bud-financial/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/thisisbud/bud-public-developer-resources
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.thisisbud.com/llms.txt
created: '2026-05-25'
description: Bud Financial (formerly Bud, thisisbud.com) is a UK-based fintech infrastructure company providing AI-driven Open Banking aggregation, transaction enrichment, categorization, affordability assessment, and payment initiation APIs. The Bud platform unifies Open Banking connections to UK and EU ASPSPs behind a single REST API and layers AI/ML-powered enrichment, categorization, merchant identification, affordability scoring, income/expenditure analysis, and actionable financial insights on top of raw transaction data. Banks, lenders, and consumer fintechs use Bud for KYC/AML checks, lending decisions, money management, and embedded payments.
examples:
- key_count: 7
  name: Bud Affordability Report Example
  slug: bud-affordability-report-example
- key_count: 16
  name: Bud Transaction Example
  slug: bud-transaction-example
finops:
- has_sources: true
  method: generated
  name: Bud Financial Finops
  primary_unit: call
  service_category: Financial Services - Open Banking and Enrichment
  slug: bud-co-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bud-co.png
json_schemas:
- name: Bud Account
  property_count: 17
  slug: bud-account
- name: Bud Enriched Transaction
  property_count: 16
  slug: bud-transaction
jsonld:
- class_count: 0
  name: Bud Co Context
  property_count: 8
  slug: bud-co-context
layout: provider
modified: '2026-05-25'
name: Bud Financial
nav: Providers
network: true
overview: 'Bud Financial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Aggregation Buckets API, Correct Financial Data API, Create a Connection API, and 29 more. Tagged areas include Open Banking, Transaction Enrichment, Categorization, Affordability, and Payments.


  The Bud Financial catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Bud Financial''s developer surface includes authentication, documentation, developer console, support, GitHub presence, and 10 more developer resources.'
plans:
- name: Bud Financial Plans Pricing
  plan_count: 5
  slug: bud-co-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Bud Financial Rate Limits
  slug: bud-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bud Financial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bud-co-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Bud Financial API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 4
  slug: bud-co-rules
scopes:
- name: Bud Financial Scopes
  scope_count: 0
  slug: bud-co-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.4
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 67.9
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bud-co/bud-co-2026-06-20T173739.png
security:
- kind: authentication
  name: Bud Financial Authentication
  slug: bud-co-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Bud Financial Domain Security
  slug: bud-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bud-co
tags:
- Open Banking
- Transaction Enrichment
- Categorization
- Affordability
- Payments
- AISP
- PISP
- Financial Data
- Fintech
- United Kingdom
- Artificial Intelligence
- Machine Learning
- Data Enrichment
website: https://bud.co
---
