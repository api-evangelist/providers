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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: LumaBill Agentic Access
  operation_count: 77
  slug: lumabill-ch-agentic-access
  summary_line: 77 operations · 44 acting
api_count: 1
apis:
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Read-only access to the account (billing, plan, modules, AI quota)
  name: LumaBill Account API
  slug: lumabill-ch-account-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Bank accounts linked to your profile
  name: LumaBill Bank Accounts API
  slug: lumabill-ch-bank-accounts-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Import bank statement files (CAMT.053 XML or CSV)
  name: LumaBill Bank Imports API
  slug: lumabill-ch-bank-imports-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Reusable products and services for invoice line items
  name: LumaBill Catalog API
  slug: lumabill-ch-catalog-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Swiss chart of accounts (Kontenplan KMU) lookup
  name: LumaBill Chart of Accounts API
  slug: lumabill-ch-chart-of-accounts-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Manage your client (customer) address book
  name: LumaBill Clients API
  slug: lumabill-ch-clients-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Track business expenses and receipts
  name: LumaBill Expenses API
  slug: lumabill-ch-expenses-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Fiscal years and the year-end revaluation of foreign-currency positions
  name: LumaBill Fiscal Years API
  slug: lumabill-ch-fiscal-years-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Create and manage outgoing invoices
  name: LumaBill Invoices API
  slug: lumabill-ch-invoices-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Double-entry bookkeeping journal entries
  name: LumaBill Journal Entries API
  slug: lumabill-ch-journal-entries-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Create and track quotes / offers sent to clients
  name: LumaBill Offers API
  slug: lumabill-ch-offers-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Record payments against invoices
  name: LumaBill Payments API
  slug: lumabill-ch-payments-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Read-only access to company profiles associated with your account
  name: LumaBill Profiles API
  slug: lumabill-ch-profiles-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Scheduled invoices generated automatically at a set interval
  name: LumaBill Recurring Invoices API
  slug: lumabill-ch-recurring-invoices-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Financial reports (P&L, Balance Sheet, VAT, Trial Balance)
  name: LumaBill Reports API
  slug: lumabill-ch-reports-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Read-only view of received revenue records
  name: LumaBill Revenue API
  slug: lumabill-ch-revenue-api
- baseURL: https://api.lumabill.ch/v1
  baseurl_source: declared
  description: Manage your supplier / vendor address book
  name: LumaBill Vendors API
  slug: lumabill-ch-vendors-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/lumabill-ch/capabilities/lumabill-ch-capability-edges.yml
  title: LumaBill Business Capability Map
  type: CapabilityMap
  url: capabilities/lumabill-ch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumabill-ch/agentic-access/lumabill-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumabill-ch-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lumabill-ch/plans/lumabill-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumabill-ch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumabill-ch/rules/lumabill-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/lumabill-ch-rules.yml
- group: design
  href: https://artifacts.apis.io/lumabill-ch/json-ld/lumabill-ch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumabill-ch-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumabill-ch/vocabulary/lumabill-ch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumabill-ch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lumabill-ch/data-model/lumabill-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumabill-ch-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumabill-ch/errors/lumabill-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumabill-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumabill-ch/conformance/lumabill-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumabill-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumabill-ch/llms/lumabill-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumabill-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/lumabill-ch/hosts/lumabill-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumabill-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumabill-ch/vendors/lumabill-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumabill-ch-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://lumabill.ch/de/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://lumabill.ch/de/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/lumabill-ch/authentication/lumabill-ch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumabill-ch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumabill-ch/security/lumabill-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumabill-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumabill.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://lumabill.ch/de/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://lumabill.ch/de/vergleich
- group: company
  title: ''
  type: Blog
  url: https://lumabill.ch/de/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumabill.ch/de/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumabill.ch/de/terms
- group: commercial
  title: ''
  type: Legal
  url: https://lumabill.ch/de/impressum
created: '2026-11-17'
description: LumaBill is a Swiss SaaS platform offering invoicing and accounting software tailored for freelancers, sole proprietors, and small businesses. It provides QR‑invoice generation, double‑entry bookkeeping, bank import, AI‑assisted expense categorisation, and integrates with Stripe for online payments. All data is processed and stored in Switzerland, ensuring compliance with local data protection and tax regulations. The service is browser‑based, with optional cloud backup, and emphasizes simplicity without heavy enterprise overhead.
image: https://lumabill.ch/og-image.jpg
json_schemas:
- name: BankTransaction
  property_count: 36
  slug: lumabill-ch-bank-transaction
- name: BankTransactionUpdate
  property_count: 13
  slug: lumabill-ch-bank-transaction-update
- name: InvoiceWrite
  property_count: 10
  slug: lumabill-ch-invoice-write
- name: Profile
  property_count: 47
  slug: lumabill-ch-profile
- name: ProfileUpdate
  property_count: 41
  slug: lumabill-ch-profile-update
- name: RecurringInvoiceWrite
  property_count: 16
  slug: lumabill-ch-recurring-invoice-write
jsonld:
- class_count: 64
  name: Lumabill Ch Context
  property_count: 295
  slug: lumabill-ch-context
layout: provider
modified: '2026-11-17'
name: LumaBill
nav: Providers
network: true
overview: 'LumaBill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Bank Accounts API, Bank Imports API, and 14 more. Tagged areas include Accounting, Invoicing, Software-as-a-Service, Switzerland, and Small Business.


  The LumaBill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LumaBill''s developer surface includes signup flow, getting-started guide, authentication, documentation, pricing, engineering blog, legal docs, and 16 more developer resources.'
plans:
- name: LumaBill Plans Pricing
  plan_count: 3
  slug: lumabill-ch-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: LumaBill API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 10
  slug: lumabill-ch-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumabill-ch/lumabill-ch-2026-12-08T225522.png
security:
- kind: authentication
  name: LumaBill Authentication
  slug: lumabill-ch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LumaBill Domain Security
  slug: lumabill-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumabill-ch
tags:
- Accounting
- Invoicing
- Software-as-a-Service
- Switzerland
- Small Business
website: https://lumabill.ch/
---
