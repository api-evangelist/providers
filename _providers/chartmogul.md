---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ChartMogul Agentic Access
  operation_count: 28
  slug: chartmogul-agentic-access
  summary_line: 28 operations · 9 acting
api_count: 1
apis:
- description: REST API for ChartMogul providing endpoints for importing customers, subscriptions, plans, invoices, and transactions, plus reading SaaS metrics (MRR, ARR, ARPA, churn, LTV), customer attributes, segm
  name: ChartMogul REST API
  slug: rest-api
- description: Outbound webhook destination for ChartMogul. ChartMogul POSTs JSON event bodies to a subscriber-configured HTTPS endpoint whenever a customer-level MRR movement is recorded. Only the `mrr_movement` ev
  name: ChartMogul Webhooks
  slug: webhooks
- baseURL: https://api.chartmogul.com
  baseurl_source: declared
  description: The Account API from ChartMogul — 1 operation(s) for account.
  name: ChartMogul Account API
  phrasing_intents:
  - id: retrieveAccount
    intent: Get my account details
    question: Which account is my API key authenticated against?
  phrasing_ops: 1
  slug: chartmogul-account-api
- baseURL: https://api.chartmogul.com
  baseurl_source: declared
  description: The Customers API from ChartMogul — 5 operation(s) for customers.
  name: ChartMogul Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: How do I get the list of customers in my ChartMogul account?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to ChartMogul?
  - id: retrieveCustomer
    intent: Get a customer
    question: What details are stored for one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or company?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from ChartMogul?
  - id: listCustomersByEmail
    intent: Find customers by email
    question: Which customer record matches an email address?
  - id: listCustomerActivities
    intent: List a customer's activities
    question: What has happened to a customer over time?
  - id: listCustomerInvoices
    intent: List a customer's invoices
    question: Which invoices have been sent to a customer?
  phrasing_ops: 8
  slug: chartmogul-customers-api
- baseURL: https://api.chartmogul.com
  baseurl_source: declared
  description: The Invoices API from ChartMogul — 2 operation(s) for invoices.
  name: ChartMogul Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List imported invoices
    question: Which invoices have I imported into ChartMogul?
  - id: importInvoices
    intent: Import invoices
    question: How do I import invoices from my billing system?
  - id: retrieveInvoice
    intent: Get an imported invoice
    question: What are the details of one imported invoice?
  - id: updateInvoice
    intent: Update an imported invoice
    question: Can I change the due date on an imported invoice?
  - id: deleteInvoice
    intent: Delete an imported invoice
    question: Can I remove an invoice I imported by mistake?
  phrasing_ops: 5
  slug: chartmogul-invoices-api
- baseURL: https://api.chartmogul.com
  baseurl_source: declared
  description: The Metrics API from ChartMogul — 8 operation(s) for metrics.
  name: ChartMogul Metrics API
  phrasing_intents:
  - id: getAllMetrics
    intent: Get all subscription metrics over a period
    question: How has my MRR, ARR and churn changed over the last quarter?
  - id: getMrr
    intent: Get monthly recurring revenue
    question: What is my monthly recurring revenue right now?
  - id: getArr
    intent: Get annual recurring revenue
    question: What is my annual recurring revenue?
  - id: getArpa
    intent: Get average revenue per account
    question: What is my average revenue per customer?
  - id: getCustomerCount
    intent: Get the number of customers
    question: How many customers do I have?
  - id: getChurnRate
    intent: Get customer churn rate
    question: What percentage of my customers are leaving each month?
  - id: getMrrChurnRate
    intent: Get MRR churn rate
    question: How much of my MRR is being lost to churn?
  - id: getLtv
    intent: Get lifetime value
    question: What is the lifetime value of my customers?
  phrasing_ops: 8
  slug: chartmogul-metrics-api
- baseURL: https://api.chartmogul.com
  baseurl_source: declared
  description: The Plans API from ChartMogul — 2 operation(s) for plans.
  name: ChartMogul Plans API
  phrasing_intents:
  - id: listPlans
    intent: List subscription plans
    question: What plans are set up in ChartMogul?
  - id: createPlan
    intent: Create a subscription plan
    question: How do I add a new monthly or annual plan?
  - id: retrievePlan
    intent: Get a subscription plan
    question: How do I look up one plan by its UUID?
  - id: updatePlan
    intent: Update a subscription plan
    question: Can I change the interval of an existing plan?
  - id: deletePlan
    intent: Delete a subscription plan
    question: How do I remove a plan I no longer offer?
  phrasing_ops: 5
  slug: chartmogul-plans-api
- baseURL: https://api.chartmogul.com
  baseurl_source: declared
  description: The Subscriptions API from ChartMogul — 1 operation(s) for subscriptions.
  name: ChartMogul Subscriptions API
  phrasing_intents:
  - id: listCustomerSubscriptions
    intent: List a customer's subscriptions
    question: Which subscriptions does a particular customer have?
  phrasing_ops: 1
  slug: chartmogul-subscriptions-api
artifact_total: 24
collections:
- collection_type: open
  name: ChartMogul REST Account API
  slug: open-chartmogul-account-api
- collection_type: open
  name: ChartMogul Webhooks AsyncAPI
  slug: open-chartmogul-asyncapi
- collection_type: open
  name: ChartMogul REST Account Customers API
  slug: open-chartmogul-customers-api
- collection_type: open
  name: ChartMogul REST Account Invoices API
  slug: open-chartmogul-invoices-api
- collection_type: open
  name: ChartMogul REST Account Metrics API
  slug: open-chartmogul-metrics-api
- collection_type: open
  name: ChartMogul REST Account Plans API
  slug: open-chartmogul-plans-api
- collection_type: open
  name: ChartMogul REST Account Subscriptions API
  slug: open-chartmogul-subscriptions-api
- collection_type: open
  name: ChartMogul REST API
  slug: open-chartmogul
common:
- group: other
  href: https://artifacts.apis.io/chartmogul/capabilities/chartmogul-capability-edges.yml
  title: ChartMogul Business Capability Map
  type: CapabilityMap
  url: capabilities/chartmogul-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chartmogul/agentic-access/chartmogul-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chartmogul-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chartmogul/security/chartmogul-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chartmogul-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chartmogul/security/chartmogul-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chartmogul-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chartmogul/security/chartmogul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chartmogul-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chartmogul/authentication/chartmogul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chartmogul-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chartmogul
- group: company
  title: ''
  type: Website
  url: https://chartmogul.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.chartmogul.com/docs/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://chartmogul.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.chartmogul.com/sign_up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chartmogul
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/chartmogul/chartmogul-mcp-server
- group: company
  title: ''
  type: Blog
  url: https://chartmogul.com/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/chartmogul/compliance/chartmogul-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chartmogul-compliance.yml
created: '2026-05-11'
description: ChartMogul is a subscription analytics platform for SaaS companies that unifies billing data, customer information, and revenue analytics into one real-time view of MRR, churn, LTV, cohorts, and growth trends. The ChartMogul REST API provides programmatic access to import customers, subscriptions, invoices, transactions, and plans, and to read metrics, customer segments, and forecasts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chartmogul.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.chartmogul.com over HTTP.
  name: ChartMogul MCP Server
  slug: chartmogul
modified: '2026-05-30'
name: ChartMogul
nav: Providers
network: true
overview: 'ChartMogul publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Webhooks, Account API, Customers API, and 5 more. Tagged areas include Subscription Analytics, SaaS Metrics, Revenue Analytics, MRR, and Churn.


  The ChartMogul catalog on APIs.io includes 1 Spectral governance ruleset.


  ChartMogul''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 10 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ChartMogul API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 2
  slug: chartmogul-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.11
  coverage:
    artifact_dirs: 21
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 57.8
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chartmogul/chartmogul-2026-06-20T174231.png
security:
- kind: authentication
  name: ChartMogul Authentication
  slug: chartmogul-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ChartMogul Domain Security
  slug: chartmogul-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChartMogul Vulnerability Disclosure
  slug: chartmogul-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ChartMogul Trust Center
  slug: chartmogul-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: chartmogul
tags:
- Subscription Analytics
- SaaS Metrics
- Revenue Analytics
- MRR
- Churn
- Cohorts
- Billing
website: https://chartmogul.com
---
