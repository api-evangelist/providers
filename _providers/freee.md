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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: freee Agentic Access
  operation_count: 42
  slug: freee-agentic-access
  summary_line: 42 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Accounting account items / chart of accounts (勘定科目).
  name: freee Account Items API
  slug: freee-account-items-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Time clocks (打刻) and work records (勤怠).
  name: freee Attendance API
  slug: freee-attendance-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: freee companies (事業所) the authenticated user can access.
  name: freee Companies API
  slug: freee-companies-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Accounting deals / transactions (取引) - income and expense records.
  name: freee Deals API
  slug: freee-deals-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: HR employees (従業員).
  name: freee Employees API
  slug: freee-employees-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Authenticated HR user context.
  name: freee HR Users API
  slug: freee-hr-users-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Issued invoices and quotations (請求書・見積書).
  name: freee Invoices API
  slug: freee-invoices-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Journals (仕訳帳), manual journals, and trial-balance reports.
  name: freee Journals API
  slug: freee-journals-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Trading partners / counterparties (取引先).
  name: freee Partners API
  slug: freee-partners-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Employee payroll statements (給与明細) and bonuses.
  name: freee Payroll API
  slug: freee-payroll-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Tax codes (税区分) available to a company.
  name: freee Taxes API
  slug: freee-taxes-api
- baseURL: https://api.freee.co.jp/api/1
  baseurl_source: declared
  description: Wallet transactions / statement lines (明細) and walletables (口座).
  name: freee Wallet Transactions API
  slug: freee-wallet-transactions-api
artifact_total: 32
collections:
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items API
  slug: open-freee-account-items-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Attendance API
  slug: open-freee-attendance-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Companies API
  slug: open-freee-companies-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Deals API
  slug: open-freee-deals-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Employees API
  slug: open-freee-employees-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items HR Users API
  slug: open-freee-hr-users-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Invoices API
  slug: open-freee-invoices-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Journals API
  slug: open-freee-journals-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Partners API
  slug: open-freee-partners-api
- collection_type: open
  name: freee API (Accounting and HR/) Account Items Payroll API
  slug: open-freee-payroll-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Taxes API
  slug: open-freee-taxes-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll) Account Items Wallet Transactions API
  slug: open-freee-wallet-transactions-api
- collection_type: open
  name: freee API (Accounting and HR/Payroll)
  slug: open-freee
common:
- group: company
  title: ''
  type: Blog
  url: https://www.freee.co.jp/blog/
- group: other
  href: https://artifacts.apis.io/freee/capabilities/freee-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/freee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freee/agentic-access/freee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freee/security/freee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freee/authentication/freee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freee-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freee
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freeekk
- group: company
  title: ''
  type: Website
  url: https://www.freee.co.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.freee.co.jp/
- group: commercial
  href: https://artifacts.apis.io/freee/plans/freee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freee/rate-limits/freee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freee/finops/freee-finops.yml
  title: ''
  type: FinOps
  url: finops/freee-finops.yml
created: '2026-07-12'
description: freee K.K. (freee株式会社) is a Japanese cloud business-management SaaS company. Its core products are freee Accounting (会計freee) - cloud accounting and bookkeeping - and freee HR & Payroll (人事労務freee) - HR, attendance, and payroll - plus invoicing (freee請求書) and sales management. freee exposes well-documented public REST APIs for both accounting and HR, authenticated with OAuth 2.0 (authorization code). Accounting endpoints live under https://api.freee.co.jp/api/1 and HR / payroll endpoints under https://api.freee.co.jp/hr/api/v1, and freee publishes machine-readable OpenAPI schemas for its platform.
finops:
- has_sources: true
  method: generated
  name: freee Finops
  primary_unit: ''
  service_category: Business Applications
  slug: freee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freee.png
layout: provider
modified: '2026-10-06'
name: freee
nav: Providers
network: true
overview: 'freee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account Items API, Attendance API, Companies API, and 9 more. Tagged areas include Accounting, Bookkeeping, Human Resources, Payroll, and Invoicing.


  The freee catalog on APIs.io includes 1 Spectral governance ruleset.


  freee''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: freee Plans Pricing
  plan_count: 5
  slug: freee-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: freee Rate Limits
  slug: freee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: freee API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: freee-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freee/freee-2026-07-25T215132.png
security:
- kind: authentication
  name: freee Authentication
  slug: freee-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: freee Domain Security
  slug: freee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freee
tags:
- Accounting
- Bookkeeping
- Human Resources
- Payroll
- Invoicing
- Finance
- Software-as-a-Service
- Japan
website: https://www.freee.co.jp/
---
