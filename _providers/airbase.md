---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.4
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: 'Programmatically create, list, retrieve, and update bills and vendor invoices flowing through Airbase''s AP automation - including bill line items, approval state, payment status, and payment method - '
  name: Airbase Bills & AP Automation API
  slug: airbase-bills-ap-api
- description: Create and track guided purchase requests and purchase orders, including intake details, line items, vendor and GL coding, budget checks, and the approval milestones a request transitions through. Air
  name: Airbase Purchase Requests & Orders API
  slug: airbase-purchase-orders-api
- description: Manage the vendor/supplier master record - create, list, retrieve, and update vendors, their payment details, tax and onboarding information, and the relationships that bills, purchase orders, and pay
  name: Airbase Vendors API
  slug: airbase-vendors-api
- description: Access Airbase corporate and virtual card programs - list cards, card holders, spend limits and controls, and their associated policies - to reconcile card spend against budgets and the general ledger
  name: Airbase Corporate Cards API
  slug: airbase-cards-api
- description: Pull unified transaction and spend data across cards, bills, and reimbursements - amounts, merchants, dates, GL coding, and reconciliation status - for reporting, analytics, and closing the books. End
  name: Airbase Transactions API
  slug: airbase-transactions-api
- description: Create and track employee expense reimbursements and out-of-pocket claims - receipts, line items, approval state, and payout status - as part of Airbase's expense management workflows. Endpoints model
  name: Airbase Expense Reimbursements API
  slug: airbase-reimbursements-api
- description: Inspect and act on the multi-step approval workflows that gate purchase requests, bills, cards, and reimbursements - approvers, policy rules, current state, and milestone transitions. Approval milesto
  name: Airbase Approvals API
  slug: airbase-approvals-api
- description: Read and push general-ledger coding and accounting records so spend stays in sync with the ERP/GL. Airbase promotes a REST API specifically for building custom ERP/GL connections for systems not on it
  name: Airbase GL & Accounting Sync API
  slug: airbase-gl-accounting-sync-api
- description: 'Register and manage webhook subscriptions so external systems receive Airbase events - for example a purchase request being approved or a workflow transitioning through a milestone - as JSON payloads '
  name: Airbase Webhooks Management API
  slug: airbase-webhooks-api
- baseURL: https://dc1demogwext.paylocity.com
  baseurl_source: declared
  description: Airbase API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Airbase API
  slug: airbase-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/airbase/capabilities/airbase-capability-edges.yml
  title: Airbase Business Capability Map
  type: CapabilityMap
  url: capabilities/airbase-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/airbase/rules/airbase-rules.yml
  title: ''
  type: Spectral
  url: rules/airbase-rules.yml
- group: design
  href: https://artifacts.apis.io/airbase/json-ld/airbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/airbase/vocabulary/airbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airbase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/airbase/data-model/airbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airbase-data-model.yml
- group: operate
  href: https://artifacts.apis.io/airbase/changelog/airbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airbase-changelog.yml
- group: auth
  href: https://artifacts.apis.io/airbase/authentication/airbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airbase-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.paylocity.com/integrations/reference/deprecation-list
- group: design
  href: https://artifacts.apis.io/airbase/lifecycle/airbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airbase-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airbase/conformance/airbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airbase-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.paylocity.com/integrations/reference/partner-onboarding-api/llms.txt
- group: other
  href: https://artifacts.apis.io/airbase/hosts/airbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/airbase/vendors/airbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airbase-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airbase.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.airbase.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Airbase
- group: auth
  href: https://artifacts.apis.io/airbase/security/airbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.airbase.io/
- group: commercial
  href: https://artifacts.apis.io/airbase/plans/airbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airbase/rate-limits/airbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airbase-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paylocity.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paylocity.com/company/protecting-our-clients/privacy-center/
- group: commercial
  href: https://artifacts.apis.io/airbase/finops/airbase-finops.yml
  title: ''
  type: FinOps
  url: finops/airbase-finops.yml
coverage:
  checked: '2026-12-06'
  detail: API access is account‑gated – credentials are generated inside the customer's Airbase/Paylocity tenant and no public spec is available.
  evidence:
  - status: 200
    url: https://developer.airbase.io/
  reason: auth-required
  state: gated
created: '2026-07-03'
description: Airbase is a modern spend management platform for finance teams that combines accounts-payable (AP) automation and bill pay, guided procurement and purchase orders, corporate cards, and expense reimbursements on a single system with real-time general-ledger sync. Airbase Inc. was acquired by Paylocity in a ~$325M deal announced September 4, 2024 and completed October 1, 2024, and now operates as "Airbase by Paylocity," extending Paylocity's HCM suite into the office of the CFO. Airbase exposes a developer platform at developer.airbase.io (REST API reference, OpenAPI/Swagger, Postman and Insomnia collections, a webhooks management API, an OAuth playground, and a sandbox) used to build custom connections for systems not covered by the pre-built integrations. API access is account-gated - credentials are generated inside the customer's Airbase/Paylocity tenant rather than through open self-serve signup - so the logical APIs below are honestly modeled from the documented product
  surface and developer portal, and the exact endpoint paths and base URL are not publicly reproduced here (endpointsModeled).
finops:
- has_sources: true
  method: generated
  name: Airbase Finops
  primary_unit: ''
  service_category: Financial Management and Spend Management
  slug: airbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airbase.png
json_schemas:
- name: GetApihubWebhooksV1EventsIdResponse
  property_count: 16
  slug: airbase-get-apihub-webhooks-v1-events-id-response
- name: PatchComplianceV2CompaniesCompanyidClientonboardingBillingco
  property_count: 2
  slug: airbase-patch-compliance-v2-companies-companyid-clientonboarding-billingco
- name: PostCompaniesCompanyidEmployeesEmployeeidSkilldocumentsReque
  property_count: 3
  slug: airbase-post-companies-companyid-employees-employeeid-skilldocuments-reque
- name: PostComplianceV1CompaniesCompanyidClientonboardingBillingReq
  property_count: 4
  slug: airbase-post-compliance-v1-companies-companyid-clientonboarding-billing-req
- name: PutApihubPerformancemanagementV1CompaniesB6001Assessmentorde
  property_count: 2
  slug: airbase-put-apihub-performancemanagement-v1-companies-b6001-assessmentorde
- name: PutPerformancemanagementV1CompaniesB6001AssessmentordersCall
  property_count: 6
  slug: airbase-put-performancemanagement-v1-companies-b6001-assessmentorders-call
jsonld:
- class_count: 15
  name: Airbase Context
  property_count: 41
  slug: airbase-context
layout: provider
modified: '2026-07-03'
name: Airbase
nav: Providers
network: true
overview: 'Airbase is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Spend Management, Accounts Payable, Bill Pay, Procurement, and Corporate Cards.


  The Airbase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Airbase''s developer surface includes changelog, authentication, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Airbase Plans Pricing
  plan_count: 2
  slug: airbase-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Airbase Rate Limits
  slug: airbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Airbase API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: airbase-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 34.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 62.5
    operational_transparency: 45.2
  previous_composite: 34.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airbase/airbase-2026-07-25T195412.png
security:
- kind: authentication
  name: Airbase Authentication
  slug: airbase-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Airbase Domain Security
  slug: airbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airbase
tags:
- Spend Management
- Accounts Payable
- Bill Pay
- Procurement
- Corporate Cards
- Expense Management
- Fintech
- Paylocity
- Gated API
website: https://www.airbase.com/
---
