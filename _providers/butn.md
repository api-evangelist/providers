---
access_model:
  confidence: high
  label: Partner-provisioned · No public self-serve API
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Butn Agentic Access
  operation_count: 29
  slug: butn-agentic-access
  summary_line: 29 operations · 22 acting
api_count: 1
apis:
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Authentication API from Butn, for authentication.
  name: Butn Authentication API
  slug: butn-authentication-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Bank Feed API from Butn, for bank feed.
  name: Butn Bank Feed API
  slug: butn-bank-feed-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Debtor History Summary API from Butn, for debtor history summary.
  name: Butn Debtor History Summary API
  slug: butn-debtor-history-summary-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The End User Status - Callback/Webhook API from Butn, for end user status - callback/webhook.
  name: Butn End User Status - Callback/Webhook API
  slug: butn-end-user-status-callback-webhook-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The End User Status (GET) API from Butn, for end user status (get).
  name: Butn End User Status (GET) API
  slug: butn-end-user-status-get-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The End User Status (POST) API from Butn, for end user status (post).
  name: Butn End User Status (POST) API
  slug: butn-end-user-status-post-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Payment Schedule API from Butn, for payment schedule.
  name: Butn Payment Schedule API
  slug: butn-payment-schedule-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Register and Transact API from Butn, for register and transact.
  name: Butn Register and Transact API
  slug: butn-register-and-transact-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Register API from Butn, for register.
  name: Butn Register API
  slug: butn-register-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Transaction API from Butn, for transaction.
  name: Butn Transaction API
  slug: butn-transaction-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Transaction Reconciled API from Butn, for transaction reconciled.
  name: Butn Transaction Reconciled API
  slug: butn-transaction-reconciled-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Transaction Status API from Butn, for transaction status.
  name: Butn Transaction Status API
  slug: butn-transaction-status-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The Transaction Status - Callback/Webhook API from Butn, for transaction status - callback/webhook.
  name: Butn Transaction Status - Callback/Webhook API
  slug: butn-transaction-status-callback-webhook-api
- baseURL: https://butn--staging.my.salesforce.com
  baseurl_source: spec
  description: The User Inactive API from Butn, for user inactive.
  name: Butn User Inactive API
  slug: butn-user-inactive-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/butn/agentic-access/butn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/butn-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/butn/rules/butn-rules.yml
  title: ''
  type: Spectral
  url: rules/butn-rules.yml
- group: design
  href: https://artifacts.apis.io/butn/json-ld/butn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/butn-context.jsonld
- group: design
  href: https://artifacts.apis.io/butn/vocabulary/butn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/butn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/butn/data-model/butn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/butn-data-model.yml
- group: design
  href: https://artifacts.apis.io/butn/errors/butn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/butn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/butn/conformance/butn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/butn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/butn/llms/butn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/butn-llms.txt
- group: agent
  href: https://artifacts.apis.io/butn/well-known/butn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/butn-well-known.yml
- group: other
  href: https://artifacts.apis.io/butn/hosts/butn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/butn-hosts.yml
- group: other
  href: https://artifacts.apis.io/butn/vendors/butn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/butn-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.butn.co/team
- group: auth
  href: https://artifacts.apis.io/butn/authentication/butn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/butn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/butn/security/butn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/butn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.butn.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.butn.co/funding-solutions
- group: company
  title: ''
  type: Blog
  url: https://www.butn.co/news
- group: operate
  title: ''
  type: Support
  url: https://www.butn.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.butn.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.butn.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/butn
- group: start
  title: ''
  type: Login
  url: https://app.butn.co/s/
- group: commercial
  href: https://artifacts.apis.io/butn/terms/butn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/butn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/butn/privacy/butn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/butn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/butn/eligibility/butn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/butn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/butn/data-license/butn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/butn-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: Partner‑provisioned APIs require authentication and no public documentation is available.
  evidence:
  - status: 200
    url: https://www.butn.co
  reason: auth-required
  state: gated
created: '2026-07-24'
description: 'Butn is an Australian embedded-finance company that funds business cashflow at the point of transaction, plugging invoice finance, outsourced credit terms, and supplier "pay now, settle later" directly into the platforms its business customers already use. Its funding products — Butn X (invoice finance to draw cash early against receivables), Butn Terms (outsourced buyer credit where Butn carries the risk), and Butn Pay (paying suppliers upfront in exchange for extended repayment) — are designed to be embedded into partner marketplaces, accounting tools, and B2B platforms such as MYOB, Salesforce, and FoodByUs rather than sold as a standalone destination. Butn sits in the spend / accounts payable and accounts receivable financing layer of Australia''s payments market, where money movement rides the New Payments Platform and the banks opened by the Consumer Data Right. Its integration and embedding are delivered through private, partner-provisioned APIs: Butn markets "plug and
  play" embedding for partners but does not operate a public self-serve developer portal, publish downloadable OpenAPI/Swagger definitions, or expose openly documented API reference material as of this profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
jsonld:
- class_count: 14
  name: Butn Context
  property_count: 67
  slug: butn-context
layout: provider
modified: '2026-07-24'
name: Butn
nav: Providers
network: true
overview: 'Butn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Bank Feed API, Debtor History Summary API, and 11 more. Tagged areas include Payments, Australia, Embedded Finance, Invoice Finance, and Accounts Receivable.


  The Butn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Butn''s developer surface includes authentication, documentation, engineering blog, support, and 22 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Butn API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 8
  slug: butn-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.68
  coverage:
    artifact_dirs: 27
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 21.3
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 17.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/butn/butn-2026-07-25T204119.png
security:
- kind: authentication
  name: Butn Authentication
  slug: butn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Butn Domain Security
  slug: butn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: butn
tags:
- Payments
- Australia
- Embedded Finance
- Invoice Finance
- Accounts Receivable
- Accounts Payable
- B2B BNPL
- Business Lending
- Cash Flow
- Working Capital
website: https://www.butn.co/
---
