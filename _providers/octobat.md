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
  - '{''url'': ''https://www.octobat.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.mirakl.com/ — a different registrable domain (octobat.com -> mirakl.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    pagination_ratio: false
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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Octobat Agentic Access
  operation_count: 48
  slug: octobat-agentic-access
  summary_line: 48 operations · 32 acting
api_count: 1
apis:
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Discount coupons for invoices and subscriptions.
  name: Octobat Coupons API
  slug: octobat-coupons-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Compliant credit notes issued against invoices.
  name: Octobat Credit Notes API
  slug: octobat-credit-notes-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Customers and their billing / tax details.
  name: Octobat Customers API
  slug: octobat-customers-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Compliant invoices, their items, and lifecycle actions.
  name: Octobat Invoices API
  slug: octobat-invoices-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Settlement payouts and their balance transactions.
  name: Octobat Payouts API
  slug: octobat-payouts-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Products and their tax categorization.
  name: Octobat Products API
  slug: octobat-products-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Recurring-billing subscriptions and metered usage.
  name: Octobat Subscriptions API
  slug: octobat-subscriptions-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Real-time tax determination for customers and carts / checkouts.
  name: Octobat Tax Evidence API
  slug: octobat-tax-evidence-api
- baseURL: https://apiv2.octobat.com
  baseurl_source: declared
  description: Payments registered against invoices for reconciliation and tax reporting.
  name: Octobat Transactions API
  slug: octobat-transactions-api
artifact_total: 26
collections:
- collection_type: open
  name: Octobat Coupons API
  slug: open-octobat-coupons-api
- collection_type: open
  name: Octobat Coupons Credit Notes API
  slug: open-octobat-credit-notes-api
- collection_type: open
  name: Octobat Coupons Customers API
  slug: open-octobat-customers-api
- collection_type: open
  name: Octobat Coupons Invoices API
  slug: open-octobat-invoices-api
- collection_type: open
  name: Octobat Coupons Payouts API
  slug: open-octobat-payouts-api
- collection_type: open
  name: Octobat Coupons Products API
  slug: open-octobat-products-api
- collection_type: open
  name: Octobat Coupons Subscriptions API
  slug: open-octobat-subscriptions-api
- collection_type: open
  name: Octobat Coupons Tax Evidence API
  slug: open-octobat-tax-evidence-api
- collection_type: open
  name: Octobat Coupons Transactions API
  slug: open-octobat-transactions-api
- collection_type: open
  name: Octobat API
  slug: open-octobat
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mirakl.com/blogs/
- group: other
  href: https://artifacts.apis.io/octobat/capabilities/octobat-capability-edges.yml
  title: Octobat Business Capability Map
  type: CapabilityMap
  url: capabilities/octobat-capability-edges.yml
- group: other
  title: Mirakl
  type: ParentCompany
  url: https://apis.io/providers/mirakl/
- group: agent
  href: https://artifacts.apis.io/octobat/agentic-access/octobat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octobat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/octobat/security/octobat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octobat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/octobat/authentication/octobat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octobat-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0ctobat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/octobat
- group: company
  title: ''
  type: Website
  url: https://www.octobat.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.octobat.com
- group: commercial
  href: https://artifacts.apis.io/octobat/plans/octobat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octobat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/octobat/rate-limits/octobat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octobat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/octobat/finops/octobat-finops.yml
  title: ''
  type: FinOps
  url: finops/octobat-finops.yml
created: '2026-07-03'
description: Octobat is a billing, invoicing, and tax-compliance platform for online businesses. It automates the creation, delivery, and storage of legally compliant invoices, credit notes, self-billing invoices, and tax receipts for every online transaction, and provides a real-time tax (VAT / GST / sales tax) determination engine for tax-exclusive and tax-inclusive billing models. Octobat integrates with Stripe, GoCardless, and other payment providers, and exposes a Stripe-style REST API at base URL https://apiv2.octobat.com authenticated with HTTP Basic (secret key). Octobat also ships Beanie (a hosted checkout) and Plaza (marketplace / platform tax and invoicing for connected accounts). Operating status - Octobat was acquired by Mirakl in November 2021; the standalone marketing site (octobat.com) now redirects to mirakl.com, while the developer documentation at docs.octobat.com and the apiv2.octobat.com API remain available to existing integrators.
finops:
- has_sources: true
  method: generated
  name: Octobat Finops
  primary_unit: ''
  service_category: Billing and Tax Compliance
  slug: octobat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octobat.png
layout: provider
modified: '2026-10-06'
name: Octobat
nav: Providers
network: true
overview: 'Octobat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Coupons API, Credit Notes API, Customers API, and 6 more. Tagged areas include Billing, Invoicing, Tax Compliance, VAT, and E-Commerce.


  The Octobat catalog on APIs.io includes 1 Spectral governance ruleset.


  Octobat''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Octobat Plans Pricing
  plan_count: 4
  slug: octobat-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Octobat Rate Limits
  slug: octobat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Octobat API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 1
  slug: octobat-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.2
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/octobat/octobat-2026-08-07T185941.png
security:
- kind: authentication
  name: Octobat Authentication
  slug: octobat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Octobat Domain Security
  slug: octobat-domain-security
  summary_line: TLSv1.3 · HSTS
slug: octobat
tags:
- Billing
- Invoicing
- Tax Compliance
- VAT
- E-Commerce
- Payments
- Fintech
website: https://www.octobat.com
---
