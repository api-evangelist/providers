---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Zamp Agentic Access
  operation_count: 9
  slug: zamp-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 7
apis:
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Addresses API from Zamp — 1 operation(s) for addresses.
  name: Zamp Addresses API
  phrasing_intents:
  - id: post_addresses
    intent: Add a new address
    question: How do I add a new address to a customer's profile?
  phrasing_ops: 1
  slug: zamp-addresses-api
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Calculations API from Zamp — 1 operation(s) for calculations.
  name: Zamp Calculations API
  phrasing_intents:
  - id: post_calculations
    intent: Calculate tax and totals for an order
    question: How do I calculate tax and totals for an order from a shopping cart?
  phrasing_ops: 1
  slug: zamp-calculations-api
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Companies API from Zamp — 1 operation(s) for companies.
  name: Zamp Companies API
  phrasing_intents:
  - id: get_companies
    intent: List companies
    question: Which companies are in my Zamp account?
  phrasing_ops: 1
  slug: zamp-companies-api
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Filings API from Zamp — 1 operation(s) for filings.
  name: Zamp Filings API
  phrasing_intents:
  - id: get_filings
    intent: List my filings
    question: What filings have I submitted?
  phrasing_ops: 1
  slug: zamp-filings-api
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Registrations API from Zamp — 1 operation(s) for registrations.
  name: Zamp Registrations API
  phrasing_intents:
  - id: get_registrations
    intent: List registration records
    question: What registration records exist in Zamp?
  phrasing_ops: 1
  slug: zamp-registrations-api
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Tax Codes API from Zamp — 1 operation(s) for tax codes.
  name: Zamp Tax Codes API
  phrasing_intents:
  - id: get_tax_codes
    intent: List tax codes
    question: What tax codes are available for my account?
  phrasing_ops: 1
  slug: zamp-tax-codes-api
- baseURL: https://api.zamp.com
  baseurl_source: declared
  description: The Transactions API from Zamp — 1 operation(s) for transactions.
  name: Zamp Transactions API
  phrasing_intents:
  - id: delete_transactions
    intent: Delete a transaction
    question: How do I delete a transaction I recorded by mistake?
  - id: get_transactions
    intent: List transactions
    question: What transactions have I recorded?
  - id: post_transactions
    intent: Record a transaction
    question: How do I record a sale as a transaction?
  phrasing_ops: 3
  slug: zamp-transactions-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/zamp/agentic-access/zamp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zamp-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zamp/finops/zamp-finops.yml
  title: ''
  type: FinOps
  url: finops/zamp-finops.yml
- group: auth
  href: https://artifacts.apis.io/zamp/well-known/zamp-zamp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zamp-zamp-security.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zamp.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/zamp/plans/zamp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zamp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zamp/rules/zamp-rules.yml
  title: ''
  type: Spectral
  url: rules/zamp-rules.yml
- group: design
  href: https://artifacts.apis.io/zamp/json-ld/zamp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zamp-context.jsonld
- group: design
  href: https://artifacts.apis.io/zamp/vocabulary/zamp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zamp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zamp/data-model/zamp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zamp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zamp/changelog/zamp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zamp-changelog.yml
- group: design
  href: https://artifacts.apis.io/zamp/conventions/zamp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zamp-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zamp.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/zamp/authentication/zamp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zamp-authentication.yml
- group: design
  href: https://artifacts.apis.io/zamp/conformance/zamp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zamp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zamp/llms/zamp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zamp-llms.txt
- group: other
  href: https://artifacts.apis.io/zamp/a2a/zamp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zamp-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zamp/mcp/zamp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zamp-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zamp/well-known/zamp-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zamp-support-security.txt
- group: agent
  href: https://artifacts.apis.io/zamp/well-known/zamp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zamp-well-known.yml
- group: other
  href: https://artifacts.apis.io/zamp/hosts/zamp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zamp-hosts.yml
- group: other
  href: https://artifacts.apis.io/zamp/vendors/zamp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zamp-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://zamp.statuspage.io/
- group: company
  title: ''
  type: Newsroom
  url: https://zamp.com/press
- group: auth
  href: https://artifacts.apis.io/zamp/security/zamp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zamp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zamp/security/zamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zamp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zamp.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zamp.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://developer.zamp.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zamp.com/guides/quickstart
- group: operate
  title: ''
  type: Support
  url: https://developer.zamp.com/guides/common-faqs
- group: company
  title: ''
  type: Blog
  url: https://zamp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zamp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://developer.zamp.com/guides/trial
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/zamp/workspace
- group: commercial
  href: https://artifacts.apis.io/zamp/terms/zamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zamp/compliance/zamp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zamp-compliance.yml
- group: other
  href: https://artifacts.apis.io/zamp/eligibility/zamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zamp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zamp/data-license/zamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zamp-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://developer.zamp.com/mcp
  - status: 200
    url: https://zamp.com
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Zamp provides a fully managed sales tax compliance platform with a robust API that enables businesses to automate sales tax calculations, filing, and remittance across the United States and Canada. Their solution includes features such as nexus tracking, exemption certificate management, and integration with major e‑commerce and accounting platforms. Zamp’s API trial is publicly available, allowing developers to test and integrate sales tax functionality quickly and securely.
finops:
- has_sources: true
  method: derived
  name: Zamp Finops
  primary_unit: ''
  service_category: ''
  slug: zamp-finops
  template: true
image: https://cdn.prod.website-files.com/69f3731843be4ce24ae7dea2/6a038f9f6176eacfdaa7dbe4_last-sales-n-scaled.jpg
json_schemas:
- name: GetCompaniesResponse
  property_count: 3
  slug: zamp-get-companies-response
- name: GetFilingsResponse
  property_count: 3
  slug: zamp-get-filings-response
- name: GetRegistrationsResponse
  property_count: 4
  slug: zamp-get-registrations-response
- name: GetTaxCodesResponse
  property_count: 3
  slug: zamp-get-tax-codes-response
- name: PostAddressesRequest
  property_count: 5
  slug: zamp-post-addresses-request
- name: PostAddressesResponse
  property_count: 2
  slug: zamp-post-addresses-response
- name: PostCalculationsRequest
  property_count: 10
  slug: zamp-post-calculations-request
- name: PostCalculationsResponse
  property_count: 4
  slug: zamp-post-calculations-response
- name: PostTransactionsRequest
  property_count: 13
  slug: zamp-post-transactions-request
- name: PostTransactionsResponse
  property_count: 4
  slug: zamp-post-transactions-response
jsonld:
- class_count: 10
  name: Zamp Context
  property_count: 32
  slug: zamp-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.zamp.com.
  name: Zamp MCP Server
  slug: zamp-mcp-yml
modified: '2026-10-14'
name: Zamp
nav: Providers
network: true
overview: 'Zamp is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Addresses API, Calculations API, Companies API, and 4 more. Tagged areas include Company, Sales Tax, Automation, and Compliance.


  The Zamp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zamp''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 32 more developer resources.'
plans:
- name: Zamp Plans Pricing
  plan_count: 3
  slug: zamp-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Zamp API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: zamp-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 58.1
    discoverability: 83.3
    operational_transparency: 38.1
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zamp/zamp-2026-11-03T150416.png
security:
- kind: authentication
  name: Zamp Authentication
  slug: zamp-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zamp Domain Security
  slug: zamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zamp Trust Center
  slug: zamp-trust-center
  summary_line: SOC 2, GDPR
slug: zamp
tags:
- Company
- Sales Tax
- Automation
- Compliance
website: https://zamp.com
---
