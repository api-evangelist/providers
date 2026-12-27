---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Truework Agentic Access
  operation_count: 16
  slug: truework-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 3
apis:
- description: Truework.js is the client-side JavaScript library that powers Truework Direct, the borrower-driven (consumer-permissioned) verification flow. The host page loads `https://js.truework.com/v1` and initi
  name: Truework.js (Truework Direct)
  slug: truework-js
- baseURL: https://api.truework.com
  baseurl_source: declared
  description: The subpackage_orders API from Truework — 8 operation(s) for subpackage_orders.
  name: Truework Subpackage Orders API
  phrasing_intents:
  - id: create-new-target-employer-verification
    intent: Submit a verification against a known employer
    question: How do I verify a borrower's income and employment at a specific employer?
  - id: create-new-order-employer-search-verification
    intent: Search an employer and return the result immediately
    question: Can I look up a borrower's employer and get the income report back right away?
  - id: create-new-truework-direct-order
    intent: Create a Truework Direct session for the borrower
    question: How do I start a borrower-driven verification with Truework.js?
  - id: get-one-order
    intent: Get a verification order
    question: What verifications are included in a given order?
  - id: get-all-orders
    intent: List verification orders
    question: Which verification orders have I placed?
  - id: cancel-an-order
    intent: Cancel a verification order
    question: How do I cancel a verification order that hasn't finished yet?
  - id: get-order-events
    intent: List events on a verification order
    question: What happened to a verification order over time?
  - id: reverify-a-verification
    intent: Reverify a completed report
    question: Can I reverify a report that was completed within the last 90 days?
  phrasing_ops: 8
  slug: truework-subpackage-orders-api
- baseURL: https://api.truework.com
  baseurl_source: declared
  description: The subpackage_qualificationChecks API from Truework — 3 operation(s) for subpackage_qualificationchecks.
  name: Truework Subpackage Qualification Checks API
  phrasing_intents:
  - id: create-new-qualification-check
    intent: Run an income or employment knockout check
    question: Can I check whether a tenant applicant qualifies for a rental based on their income?
  - id: get-one-qualification-check
    intent: Get a qualification check result
    question: Did a qualification check pass or fail?
  - id: get-all-qualification-check-sets
    intent: List qualification check sets
    question: What qualification check sets are available for income evaluation?
  phrasing_ops: 3
  slug: truework-subpackage-qualificationchecks-api
- baseURL: https://api.truework.com
  baseurl_source: declared
  description: The subpackage_reports API from Truework — 1 operation(s) for subpackage_reports.
  name: Truework Subpackage Reports API
  phrasing_intents:
  - id: get-report-details
    intent: Get a verification report
    question: How do I download a completed verification report?
  phrasing_ops: 1
  slug: truework-subpackage-reports-api
- baseURL: https://api.truework.com
  baseurl_source: declared
  description: The subpackage_tenantProperties API from Truework — 2 operation(s) for subpackage_tenantproperties.
  name: Truework Subpackage Tenant Properties API
  phrasing_intents:
  - id: create-new-tenant-property
    intent: Create a tenant property
    question: How do I add a new property to the verification configuration?
  - id: get-all-tenant-properties
    intent: List tenant properties
    question: Which tenant properties are configured for verification?
  - id: get-one-tenant-property
    intent: Get a tenant property
    question: What address and name does one tenant property have?
  - id: update-one-tenant-property
    intent: Update a tenant property
    question: How do I change the name of an existing tenant property?
  phrasing_ops: 4
  slug: truework-subpackage-tenantproperties-api
- baseURL: https://js.truework.com/v1
  baseurl_source: declared
  description: The Truework Webhooks API from Truework — 0 operation(s) for truework webhooks.
  name: Truework Webhooks API
  slug: truework-truework-webhooks-api
artifact_total: 45
collections:
- collection_type: postman
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders API
  slug: postman-truework-subpackage-orders-api
- collection_type: postman
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders subpackage_qualificationChecks API
  slug: postman-truework-subpackage-qualificationchecks-api
- collection_type: postman
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders subpackage_reports API
  slug: postman-truework-subpackage-reports-api
- collection_type: postman
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders subpackage_tenantProperties API
  slug: postman-truework-subpackage-tenantproperties-api
- collection_type: open
  name: Truework Qualifications & Tenant Properties API (Beta)
  slug: open-truework-beta
- collection_type: open
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders API
  slug: open-truework-subpackage-orders-api
- collection_type: open
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders subpackage_qualificationChecks API
  slug: open-truework-subpackage-qualificationchecks-api
- collection_type: open
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders subpackage_reports API
  slug: open-truework-subpackage-reports-api
- collection_type: open
  name: Truework Qualifications & Tenant Properties API (Beta) subpackage_orders subpackage_tenantProperties API
  slug: open-truework-subpackage-tenantproperties-api
- collection_type: open
  name: Truework Verifications API
  slug: open-truework-verifications-orders
- collection_type: open
  name: Truework Webhooks
  slug: open-truework-webhooks
common:
- group: other
  href: https://artifacts.apis.io/truework/capabilities/truework-capability-edges.yml
  title: Truework Business Capability Map
  type: CapabilityMap
  url: capabilities/truework-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.truework.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/truework/overview
- group: agent
  href: https://artifacts.apis.io/truework/agentic-access/truework-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truework-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truework/security/truework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truework-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truework/authentication/truework-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truework-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.truework.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.truework.com/docs
- group: docs
  title: API Reference
  type: Documentation
  url: https://www.truework.com/docs/api-reference
- group: docs
  title: API Version 2023-10-30
  type: Documentation
  url: https://www.truework.com/docs/api-reference/versions/2023-10-30
- group: docs
  title: Versioning
  type: Documentation
  url: https://www.truework.com/docs/api-reference/versions
- group: design
  title: ''
  type: Versioning
  url: https://www.truework.com/docs/api-reference/versions
- group: auth
  title: ''
  type: Authentication
  url: https://www.truework.com/docs/api-reference/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://www.truework.com/docs/api-reference/limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://www.truework.com/docs/api-reference/versions/2023-10-30
- group: start
  title: Sandbox Environment
  type: Sandbox
  url: https://www.truework.com/docs/api-reference/sandbox
- group: docs
  title: Sandbox Test Cases
  type: Documentation
  url: https://www.truework.com/docs/api-reference/sandbox/test-cases
- group: docs
  title: Monitoring
  type: Documentation
  url: https://www.truework.com/docs/api-reference/monitoring
- group: design
  title: ''
  type: Webhooks
  url: https://www.truework.com/docs/api-reference/webhooks
- group: docs
  title: Webhook Security
  type: Documentation
  url: https://www.truework.com/docs/api-reference/webhooks/security
- group: docs
  title: Guides
  type: Documentation
  url: https://www.truework.com/docs/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.truework.com/docs/guides/api/getting-started
- group: docs
  title: Verification Methods
  type: Documentation
  url: https://www.truework.com/docs/guides/methods
- group: docs
  title: API Workflows
  type: Documentation
  url: https://www.truework.com/docs/guides/workflows
- group: docs
  title: Truework Direct
  type: Documentation
  url: https://www.truework.com/docs/guides/truework-direct/getting-started
- group: docs
  title: Truework.js Reference
  type: Documentation
  url: https://www.truework.com/docs/guides/truework-direct/truework-js-reference
- group: docs
  title: Mortgage Solutions
  type: Documentation
  url: https://www.truework.com/docs/guides/mortgage/mortgage-intro
- group: docs
  title: LOS Integrations
  type: Documentation
  url: https://www.truework.com/docs/guides/mortgage/mortgage-los
- group: docs
  title: POS Integrations
  type: Documentation
  url: https://www.truework.com/docs/guides/mortgage/mortgage-pos
- group: start
  title: Truework API Product Page
  type: Portal
  url: https://www.truework.com/products/api
- group: start
  title: Products
  type: Portal
  url: https://www.truework.com/products
- group: start
  title: ''
  type: Signup
  url: https://app.truework.com/requester/signup
- group: start
  title: ''
  type: Login
  url: https://app.truework.com/requester/login
- group: start
  title: Sandbox API
  type: Sandbox
  url: https://api.truework-sandbox.com
- group: operate
  title: ''
  type: StatusPage
  url: https://truework.statuspage.io
- group: operate
  title: Help Center
  type: Support
  url: https://help.truework.com
- group: docs
  title: Terms of Service
  type: Documentation
  url: https://www.truework.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truework.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truework
- group: build
  title: Truework.js Examples
  type: SDKs
  url: https://github.com/truework/truework.js-examples
- group: build
  title: gretchen
  type: Tools
  url: https://github.com/truework/gretchen
- group: build
  title: mounty
  type: Tools
  url: https://github.com/truework/mounty
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truework
- group: company
  title: ''
  type: Blog
  url: https://www.truework.com/resource-center/blog
- group: commercial
  href: https://artifacts.apis.io/truework/plans/truework-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truework-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truework/rate-limits/truework-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truework-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truework/finops/truework-finops.yml
  title: ''
  type: FinOps
  url: finops/truework-finops.yml
created: '2026-05-24T00:00:00.000Z'
description: Truework operates a unified income and employment verification platform for mortgage lenders, credit unions, and fintechs. The Truework API orchestrates six verification methods — Instant Data, Payroll Credentials, Bank Credentials, Tax Credentials, Smart Outreach, and Document Upload — behind a single REST surface (api.truework.com), asynchronous webhooks, and the Truework.js / Truework Direct widget for consumer-permissioned verifications. The platform claims coverage of more than 97% of U.S. workers and 75% completion rates versus a ~48% industry average. Core resources are Orders, Verification Requests, Reports, and Order Events, with beta surfaces for Qualification Checks and Tenant Properties.
features:
- Six verification methods orchestrated automatically — Instant Data, Payroll Credentials, Bank Credentials, Tax Credentials, Smart Outreach, Document Upload
- Coverage of over 97% of U.S. workers from a single platform
- Truework Direct (Truework.js) borrower-driven verification widget loaded from https://js.truework.com/v1
- Dated API versioning (current 2023-10-30) with per-key version pinning via the Accept header
- Bearer-token API keys, prefixed tw_sk_ (production) and tw_sk_test_ (sandbox)
- Publishable keys (tw_pk_, tw_pk_test_) for client-side Truework.js
- Sandbox environment at https://api.truework-sandbox.com with deterministic test SSN fixtures
- Webhook delivery with 48-hour retry and X-Truework-Token header authentication
- Up to 10 webhook destinations per account
- 10 req/s per source IP and 10 req/s per account rate envelope, with 429 on overage
- Order lifecycle states pending-approval, processing, action-required, completed, canceled, invalid
- Asynchronous target-employer orders plus synchronous employer-search orders
- Reverification endpoint POST /orders/reverification for refreshing prior reports
- Beta Qualification Checks for low-latency knockout decisioning on verified income/employment
- Beta Tenant Properties for tenant-scoped verification configuration
- GSE-ready unified reporting (Day 1 Certainty, AIM, GUS) for mortgage lenders
- LOS integrations (Encompass, Empower) and POS integrations (Blend, nCino)
- Public OpenAPI specs published from truework.docs.buildwithfern.com
finops:
- has_sources: true
  method: generated
  name: Truework Finops
  primary_unit: verification
  service_category: Identity and Verification
  slug: truework-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truework.png
json_schemas:
- name: Truework Order
  property_count: 0
  slug: truework-order
- name: Truework Verification Report
  property_count: 0
  slug: truework-report
jsonld:
- class_count: 0
  name: Truework Context
  property_count: 8
  slug: truework-context
layout: provider
modified: '2026-09-16'
name: Truework
nav: Providers
network: true
overview: 'Truework publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Subpackage Orders API, Subpackage Qualification Checks API, Subpackage Reports API, and 3 more. Tagged areas include Verification, Income Verification, Employment Verification, VOIE, and Mortgage.


  The Truework catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Truework''s developer surface includes authentication, developer portal, documentation, sandbox, getting-started guide, signup flow, support, and 40 more developer resources.'
plans:
- name: Truework Plans Pricing
  plan_count: 3
  slug: truework-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Truework Rate Limits
  slug: truework-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Truework — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: truework-jsonschema-spectral-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.15
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.3
    catalog_earned_first_party: 0.0
    catalog_gap: 48.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 66.2
    developer_ergonomics: 64.0
    discoverability: 71.4
    operational_transparency: 47.6
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truework/truework-2026-06-20T195901.png
security:
- kind: authentication
  name: Truework Authentication
  slug: truework-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Truework Domain Security
  slug: truework-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truework
tags:
- Verification
- Income Verification
- Employment Verification
- VOIE
- Mortgage
- Lending
- Credit Union
- Identity
- KYC
- Fintech
website: https://www.truework.com/
---
