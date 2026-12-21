---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-20'
api_count: 8
apis:
- description: REST API for managing general ledger operations including journals, chartfields, budgets, and financial reporting.
  name: PeopleSoft General Ledger API
  slug: general-ledger
- description: REST API for vendor management, invoice processing, payments, and AP reporting.
  name: PeopleSoft Accounts Payable API
  slug: accounts-payable
- description: REST API for customer management, billing, receipts, and AR reporting.
  name: PeopleSoft Accounts Receivable API
  slug: accounts-receivable
- description: REST API for fixed asset tracking, depreciation, transfers, and asset reporting.
  name: PeopleSoft Asset Management API
  slug: asset-management
- description: REST API for purchase requisitions, purchase orders, receiving, and procurement reporting.
  name: PeopleSoft Purchasing API
  slug: purchasing
- description: REST API for expense reporting, reimbursements, and travel management.
  name: PeopleSoft Expenses API
  slug: expenses
- description: REST API for project costing, billing, resource management, and project reporting.
  name: PeopleSoft Projects API
  slug: projects
- description: REST API for executing PeopleSoft queries and retrieving data from various financial modules.
  name: PeopleSoft Query API
  slug: query
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/peoplesoft-financials/plans/peoplesoft-financials-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peoplesoft-financials-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peoplesoft-financials/rate-limits/peoplesoft-financials-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peoplesoft-financials-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peoplesoft-financials/finops/peoplesoft-financials-finops.yml
  title: ''
  type: FinOps
  url: finops/peoplesoft-financials-finops.yml
- group: auth
  href: https://artifacts.apis.io/peoplesoft-financials/security/peoplesoft-financials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplesoft-financials-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peoplesoft-inc
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/cd/E92519_02/pt856pbr3/eng/pt/tprs/index.html
- group: start
  title: ''
  type: Portal
  url: https://www.oracle.com/applications/peoplesoft/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: commercial
  href: https://artifacts.apis.io/peoplesoft-financials/terms/peoplesoft-financials-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peoplesoft-financials-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peoplesoft-financials/eligibility/peoplesoft-financials-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peoplesoft-financials-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/peoplesoft-financials/data-license/peoplesoft-financials-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peoplesoft-financials-data-license.yml
created: '2024-01-01'
description: API collection for Oracle PeopleSoft Financials suite covering General Ledger, Accounts Payable, Accounts Receivable, Asset Management, and other financial modules.
finops:
- has_sources: false
  method: generated
  name: PeopleSoft Financials Finops
  primary_unit: request
  service_category: API
  slug: peoplesoft-financials-finops
  template: true
image: https://www.oracle.com/a/ocom/img/logo-peoplesoft.svg
layout: provider
modified: '2026-04-28'
name: PeopleSoft Financials
nav: Providers
network: true
overview: 'PeopleSoft Financials is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise, ERP, Finance, Oracle, and PeopleSoft.


  PeopleSoft Financials'' developer surface includes authentication, developer portal, support, and 10 more developer resources.'
plans:
- name: PeopleSoft Financials Plans Pricing
  plan_count: 3
  slug: peoplesoft-financials-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: PeopleSoft Financials Rate Limits
  slug: peoplesoft-financials-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peoplesoft-financials/peoplesoft-financials-2026-06-20T191554.png
security:
- kind: domain-security
  name: PeopleSoft Financials Domain Security
  slug: peoplesoft-financials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peoplesoft-financials
tags:
- Enterprise
- ERP
- Finance
- Oracle
- PeopleSoft
website: https://www.oracle.com/applications/peoplesoft/
---
