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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Kintsugi Agentic Access
  operation_count: 39
  slug: kintsugi-agentic-access
  summary_line: 39 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Address search and suggestions for jurisdiction assignment.
  name: Kintsugi Address Validation API
  phrasing_intents:
  - id: searchAddress
    intent: Validate and search an address
    question: Can I check whether a street address is valid and find its tax jurisdiction?
  - id: getAddressSuggestions
    intent: Suggest matching addresses
    question: What are the best matching addresses for a partial street name?
  phrasing_ops: 2
  slug: kintsugi-address-validation-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Customer records and their transactions.
  name: Kintsugi Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to Kintsugi?
  - id: getCustomers
    intent: List customers
    question: Which customers have we onboarded?
  - id: getCustomerById
    intent: Get a customer by ID
    question: What are the details of a customer with a given ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or addresses?
  - id: getCustomerByExternalId
    intent: Get a customer by external ID
    question: Can I look up a customer using the ID from my own system?
  phrasing_ops: 5
  slug: kintsugi-customers-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Customer tax exemptions and certificates.
  name: Kintsugi Exemptions API
  phrasing_intents:
  - id: createExemption
    intent: Create an exemption record
    question: How do I add a new exemption for a customer in a state?
  - id: getExemptions
    intent: List exemption records
    question: Which exemption records exist in Kintsugi?
  - id: getExemptionById
    intent: Get an exemption record
    question: What are the details of a specific exemption?
  - id: uploadExemptionCertificate
    intent: Upload an exemption certificate
    question: How do I attach a certificate to an exemption?
  - id: getAttachmentsForExemption
    intent: List attachments on an exemption
    question: What documents are attached to an exemption?
  phrasing_ops: 5
  slug: kintsugi-exemptions-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Prepared and submitted sales tax returns.
  name: Kintsugi Filings API
  phrasing_intents:
  - id: getFilings
    intent: List tax filings
    question: What filings have I submitted?
  - id: getFilingById
    intent: Get a tax filing
    question: What is in one filing?
  - id: getTransactionsByFilingId
    intent: List transactions in a filing
    question: Which transactions are included in a filing?
  - id: getFilingsByRegistrationId
    intent: List filings for a registration
    question: What filings are on a registration?
  phrasing_ops: 4
  slug: kintsugi-filings-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Physical and economic nexus tracking.
  name: Kintsugi Nexus API
  phrasing_intents:
  - id: getNexusForOrg
    intent: Check my organization's nexus status
    question: Is my organization currently in nexus in any state?
  - id: createPhysicalNexus
    intent: Add a physical nexus for a state
    question: How do I add a physical nexus for a state?
  - id: getPhysicalNexus
    intent: List physical nexus entries
    question: Which states have we established a physical nexus in?
  - id: updatePhysicalNexus
    intent: Change a physical nexus
    question: Can I change the state or dates of an existing physical nexus?
  - id: deletePhysicalNexus
    intent: Remove a physical nexus
    question: How do I remove a physical nexus entry?
  phrasing_ops: 5
  slug: kintsugi-nexus-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Product records and taxability classification.
  name: Kintsugi Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I add a new product with a tax code?
  - id: getProducts
    intent: List products
    question: What products are available for tax compliance?
  - id: getProductById
    intent: Get a product
    question: What tax code is set on a product?
  - id: updateProduct
    intent: Update a product
    question: Can I change a product's tax code?
  - id: getProductCategories
    intent: List product categories
    question: Which product categories and subcategories exist?
  phrasing_ops: 5
  slug: kintsugi-products-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: State tax registrations.
  name: Kintsugi Registrations API
  phrasing_intents:
  - id: createRegistration
    intent: Register for sales tax in a state
    question: How do I register for sales tax in a new state?
  - id: getRegistrations
    intent: List tax registrations
    question: Which states have I registered for sales tax?
  - id: getRegistrationById
    intent: Get a tax registration
    question: What state and effective date does one registration cover?
  - id: updateRegistration
    intent: Change a tax registration
    question: Can I change the state on an existing registration?
  - id: deregisterRegistration
    intent: Deregister a tax registration
    question: How do I stop being registered for sales tax in a state?
  phrasing_ops: 5
  slug: kintsugi-registrations-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Real-time sales tax, VAT, and GST estimation.
  name: Kintsugi Tax Estimation API
  phrasing_intents:
  - id: estimateTax
    intent: Estimate tax on a transaction
    question: How much sales tax will a customer owe on a transaction?
  phrasing_ops: 1
  slug: kintsugi-tax-estimation-api
- baseURL: https://api.trykintsugi.com/v1
  baseurl_source: declared
  description: Committed sales transactions and credit notes.
  name: Kintsugi Transactions API
  phrasing_intents:
  - id: createTransaction
    intent: Record a transaction
    question: How do I record a new sale transaction?
  - id: getTransactions
    intent: List transactions
    question: Which transactions have I recorded in Kintsugi?
  - id: getTransactionById
    intent: Get a transaction by ID
    question: What are the details of a transaction with a given ID?
  - id: updateTransaction
    intent: Update a transaction
    question: Can I correct a transaction's date or status after recording it?
  - id: getTransactionByExternalId
    intent: Get a transaction by external ID
    question: Can I find a transaction using the ID my accounting system gave it?
  - id: createCreditNoteByTransactionId
    intent: Issue a credit note on a transaction
    question: How do I issue a credit note for a transaction?
  - id: updateCreditNoteByTransactionId
    intent: Update a credit note on a transaction
    question: Can I change the amount or reason on a credit note I already issued?
  phrasing_ops: 7
  slug: kintsugi-transactions-api
artifact_total: 27
collections:
- collection_type: open
  name: Kintsugi Tax Address Validation API
  slug: open-kintsugi-address-validation-api
- collection_type: open
  name: Kintsugi Tax Address Validation Customers API
  slug: open-kintsugi-customers-api
- collection_type: open
  name: Kintsugi Tax Address Validation Exemptions API
  slug: open-kintsugi-exemptions-api
- collection_type: open
  name: Kintsugi Tax Address Validation Filings API
  slug: open-kintsugi-filings-api
- collection_type: open
  name: Kintsugi Tax Address Validation Nexus API
  slug: open-kintsugi-nexus-api
- collection_type: open
  name: Kintsugi Tax Address Validation Products API
  slug: open-kintsugi-products-api
- collection_type: open
  name: Kintsugi Tax Address Validation Registrations API
  slug: open-kintsugi-registrations-api
- collection_type: open
  name: Kintsugi Tax Address Validation Tax Estimation API
  slug: open-kintsugi-tax-estimation-api
- collection_type: open
  name: Kintsugi Tax Address Validation Transactions API
  slug: open-kintsugi-transactions-api
- collection_type: open
  name: Kintsugi Tax API
  slug: open-kintsugi
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://trykintsugi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://trykintsugi.com/blog
- group: other
  href: https://artifacts.apis.io/kintsugi/capabilities/kintsugi-capability-edges.yml
  title: Kintsugi Business Capability Map
  type: CapabilityMap
  url: capabilities/kintsugi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kintsugi/agentic-access/kintsugi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kintsugi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kintsugi/security/kintsugi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kintsugi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kintsugi/authentication/kintsugi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kintsugi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kintsugi-tax
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trykintsugi
- group: company
  title: ''
  type: Website
  url: https://www.trykintsugi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trykintsugi.com
- group: commercial
  href: https://artifacts.apis.io/kintsugi/plans/kintsugi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kintsugi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kintsugi/rate-limits/kintsugi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kintsugi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kintsugi/finops/kintsugi-finops.yml
  title: ''
  type: FinOps
  url: finops/kintsugi-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kintsugi-tax/github-upload-media-to-pr
created: '2026-06-21'
description: Kintsugi is an AI-driven sales tax compliance and automation platform that calculates US sales tax, VAT, and GST in real time, monitors economic and physical nexus, manages exemptions and registrations, and auto-prepares and files returns. Its REST API exposes tax estimation, transactions, products, address validation, nexus, exemptions, registrations, and filings, authenticated with an API key plus organization ID header.
finops:
- has_sources: true
  method: generated
  name: Kintsugi Finops
  primary_unit: ''
  service_category: Tax Compliance and Automation
  slug: kintsugi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kintsugi.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trykintsugi.com over HTTP.
  name: Kintsugi MCP Server
  slug: kintsugi
modified: '2026-10-06'
name: Kintsugi
nav: Providers
network: true
overview: 'Kintsugi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Address Validation API, Customers API, Exemptions API, and 6 more. Tagged areas include Sales Tax, Tax Compliance, Tax Automation, VAT, and GST.


  The Kintsugi catalog on APIs.io includes 1 Spectral governance ruleset.


  Kintsugi''s developer surface includes pricing, engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Kintsugi Plans Pricing
  plan_count: 3
  slug: kintsugi-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Kintsugi Rate Limits
  slug: kintsugi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Kintsugi API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 3
  slug: kintsugi-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.3
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kintsugi/kintsugi-2026-07-25T223847.png
security:
- kind: authentication
  name: Kintsugi Authentication
  slug: kintsugi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kintsugi Domain Security
  slug: kintsugi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kintsugi
tags:
- Sales Tax
- Tax Compliance
- Tax Automation
- VAT
- GST
- Nexus
- Artificial Intelligence
- Tax
website: https://www.trykintsugi.com
---
