---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Vantiv Agentic Access
  operation_count: 16
  slug: vantiv-agentic-access
  summary_line: 16 operations · 13 acting
api_count: 2
apis:
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Card authorization and fund verification
  name: Vantiv Authorizations API
  slug: vantiv-authorizations-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Capture previously authorized transactions for settlement
  name: Vantiv Captures API
  slug: vantiv-captures-api
- baseURL: https://services.vantivprelive.com/services/chargebacks
  baseurl_source: contract
  description: Chargeback dispute retrieval and response management
  name: Vantiv Chargebacks API
  slug: vantiv-chargebacks-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Refunds and credits to cardholder accounts
  name: Vantiv Credits API
  slug: vantiv-credits-api
- baseURL: https://services.vantivprelive.com/services/chargebacks
  baseurl_source: contract
  description: Evidence document upload and management for chargebacks
  name: Vantiv Documents API
  slug: vantiv-documents-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: ACH and electronic check payment processing
  name: Vantiv eCheck API
  slug: vantiv-echeck-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Recurring and subscription billing
  name: Vantiv Recurring API
  slug: vantiv-recurring-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Combined authorization and capture transactions
  name: Vantiv Sales API
  slug: vantiv-sales-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Card data tokenization via Vantiv Vault
  name: Vantiv Tokenization API
  slug: vantiv-tokenization-api
- baseURL: https://payments.vantivprelive.com/vap/communicator/online
  baseurl_source: declared
  description: Cancel pending unsettled transactions
  name: Vantiv Voids API
  slug: vantiv-voids-api
artifact_total: 35
collections:
- collection_type: open
  name: Vantiv Chargeback Authorizations API
  slug: open-vantiv-authorizations-api
- collection_type: open
  name: Vantiv Chargeback Authorizations Captures API
  slug: open-vantiv-captures-api
- collection_type: open
  name: Vantiv Chargeback API
  slug: open-vantiv-chargeback
- collection_type: open
  name: Vantiv Chargeback Authorizations Chargebacks API
  slug: open-vantiv-chargebacks-api
- collection_type: open
  name: Vantiv CNP API
  slug: open-vantiv-cnp
- collection_type: open
  name: Vantiv Chargeback Authorizations Credits API
  slug: open-vantiv-credits-api
- collection_type: open
  name: Vantiv Chargeback Authorizations Documents API
  slug: open-vantiv-documents-api
- collection_type: open
  name: Vantiv Chargeback Authorizations eCheck API
  slug: open-vantiv-echeck-api
- collection_type: open
  name: Vantiv Chargeback Authorizations Recurring API
  slug: open-vantiv-recurring-api
- collection_type: open
  name: Vantiv Chargeback Authorizations Sales API
  slug: open-vantiv-sales-api
- collection_type: open
  name: Vantiv Chargeback Authorizations Tokenization API
  slug: open-vantiv-tokenization-api
- collection_type: open
  name: Vantiv Chargeback Authorizations Voids API
  slug: open-vantiv-voids-api
common:
- group: other
  href: https://artifacts.apis.io/vantiv/capabilities/vantiv-capability-edges.yml
  title: Vantiv Business Capability Map
  type: CapabilityMap
  url: capabilities/vantiv-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vantiv/plans/vantiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vantiv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vantiv/rate-limits/vantiv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vantiv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vantiv/finops/vantiv-finops.yml
  title: ''
  type: FinOps
  url: finops/vantiv-finops.yml
- group: agent
  href: https://artifacts.apis.io/vantiv/agentic-access/vantiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vantiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vantiv/security/vantiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantiv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vantiv/authentication/vantiv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vantiv-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vantiv
- group: start
  title: Developer Community
  type: Portal
  url: https://developer.vantiv.com/community/ecommerce
- group: build
  title: eCommerce SDKs
  type: SDKs
  url: https://developer.vantiv.com/community/ecommerce/pages/sdks
- group: start
  title: Sandbox Documentation
  type: Sandbox
  url: https://developer.vantiv.com/docs/DOC-1347
- group: build
  title: GitHub Organization
  type: SDKs
  url: https://github.com/Vantiv
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/Vantiv/cnp-sdk-for-java
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/Vantiv/vantiv-sdk-for-python
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/Vantiv/cnp-sdk-for-php
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/Vantiv/cnp-sdk-for-dotnet
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/Vantiv/cnp-sdk-for-ruby
- group: build
  title: Chargeback SDK Java
  type: SDKs
  url: https://github.com/Vantiv/cnp-chargeback-sdk-java
- group: docs
  title: Worldpay Developer Hub
  type: Documentation
  url: https://developer.worldpay.com
- group: company
  title: Website
  type: Website
  url: https://www.vantiv.com
created: '2026-05-03'
description: Vantiv was a leading American payment processing and technology provider that merged with Worldpay in 2018, forming Worldpay from FIS. Vantiv provided integrated payment processing solutions for merchants, financial institutions, and businesses across eCommerce, in-store, and omni-channel payment scenarios. Their cnpAPI (formerly litleAPI) supported credit card authorizations, captures, sales, refunds, voids, tokenization, chargebacks, and recurring billing.
examples:
- key_count: 2
  name: Vantiv Create Sale Example
  slug: vantiv-create-sale-example
- key_count: 2
  name: Vantiv Register Token Example
  slug: vantiv-register-token-example
finops:
- has_sources: true
  method: generated
  name: Vantiv Finops
  primary_unit: ''
  service_category: Payments
  slug: vantiv-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vantiv.png
json_schemas:
- name: Vantiv Transaction
  property_count: 11
  slug: vantiv-transaction
json_structures:
- name: Vantiv Transaction Structure
  property_count: 0
  slug: vantiv-transaction-structure
jsonld:
- class_count: 17
  name: Vantiv Context
  property_count: 13
  slug: vantiv-context
layout: provider
modified: '2026-05-19'
name: Vantiv
nav: Providers
network: true
overview: 'Vantiv publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authorizations API, Captures API, Chargebacks API, and 7 more. Tagged areas include Payments, Payment Processing, E-Commerce, Finance, and Fintech.


  The Vantiv catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vantiv''s developer surface includes authentication, developer portal, sandbox, documentation, and 16 more developer resources.'
plans:
- name: Vantiv Plans Pricing
  plan_count: 2
  slug: vantiv-plans-pricing
press:
- date: ''
  title: Investments
  url: https://www.adventinternational.com/investments/
- date: ''
  title: Vantiv News & Media
  url: https://www.atmmarketplace.com/companies/vantiv/media/
- date: ''
  title: IDEMIA/WORLDPAY | Business Wire
  url: https://via.ritzau.dk/pressemeddelelse/13061997/idemiaworldpay?publisherId=90456
- date: ''
  title: Vantiv Embraces Apple Pay on Web, Lures Its Developers
  url: https://www.americanbanker.com/payments/news/vantiv-embraces-apple-pay-on-web-lures-its-developers
- date: ''
  title: Vantiv and Worldpay Complete Combination to Form ...
  url: https://www.prnewswire.com/news-releases/vantiv-and-worldpay-complete-combination-to-form-worldpay-inc-300583008.html
random_paper: 24
rate_limits:
- limit_count: 1
  name: Vantiv Rate Limits
  slug: vantiv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vantiv — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vantiv-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Vantiv API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: vantiv-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 67.1
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vantiv Authentication
  slug: vantiv-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vantiv Domain Security
  slug: vantiv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vantiv
tags:
- Payments
- Payment Processing
- E-Commerce
- Finance
- Fintech
- Fortune 1000
website: https://www.vantiv.com
---
