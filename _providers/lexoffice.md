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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: lexoffice Agentic Access
  operation_count: 35
  slug: lexoffice-agentic-access
  summary_line: 35 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Customers and vendors.
  name: lexoffice Contacts API
  slug: lexoffice-contacts-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Credit note documents.
  name: lexoffice Credit Notes API
  slug: lexoffice-credit-notes-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Delivery note documents.
  name: lexoffice Delivery Notes API
  slug: lexoffice-delivery-notes-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Down payment invoice documents.
  name: lexoffice Down Payment Invoices API
  slug: lexoffice-down-payment-invoices-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Payment reminder documents.
  name: lexoffice Dunnings API
  slug: lexoffice-dunnings-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Webhook subscriptions for change events.
  name: lexoffice Event Subscriptions API
  slug: lexoffice-event-subscriptions-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: File upload and download for voucher receipts.
  name: lexoffice Files API
  slug: lexoffice-files-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Outgoing invoices.
  name: lexoffice Invoices API
  slug: lexoffice-invoices-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Order confirmation documents.
  name: lexoffice Order Confirmations API
  slug: lexoffice-order-confirmations-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Payment status for a voucher and payment conditions.
  name: lexoffice Payments API
  slug: lexoffice-payments-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Account profile and reference metadata.
  name: lexoffice Profile API
  slug: lexoffice-profile-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Sales quotations / offers.
  name: lexoffice Quotations API
  slug: lexoffice-quotations-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Templates that generate recurring invoices.
  name: lexoffice Recurring Templates API
  slug: lexoffice-recurring-templates-api
- baseURL: https://api.lexware.io/v1
  baseurl_source: declared
  description: Bookkeeping vouchers and the voucherlist search.
  name: lexoffice Vouchers API
  slug: lexoffice-vouchers-api
artifact_total: 36
collections:
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts API
  slug: open-lexoffice-contacts-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Credit Notes API
  slug: open-lexoffice-credit-notes-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Delivery Notes API
  slug: open-lexoffice-delivery-notes-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Down Payment Invoices API
  slug: open-lexoffice-down-payment-invoices-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Dunnings API
  slug: open-lexoffice-dunnings-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Event Subscriptions API
  slug: open-lexoffice-event-subscriptions-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Files API
  slug: open-lexoffice-files-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Invoices API
  slug: open-lexoffice-invoices-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Order Confirmations API
  slug: open-lexoffice-order-confirmations-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Payments API
  slug: open-lexoffice-payments-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Profile API
  slug: open-lexoffice-profile-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Quotations API
  slug: open-lexoffice-quotations-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Recurring Templates API
  slug: open-lexoffice-recurring-templates-api
- collection_type: open
  name: lexoffice (lexware Office) Public Contacts Vouchers API
  slug: open-lexoffice-vouchers-api
- collection_type: open
  name: lexoffice (lexware Office) Public API
  slug: open-lexoffice
common:
- group: other
  href: https://artifacts.apis.io/lexoffice/capabilities/lexoffice-capability-edges.yml
  title: lexoffice Business Capability Map
  type: CapabilityMap
  url: capabilities/lexoffice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lexoffice/agentic-access/lexoffice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lexoffice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lexoffice/security/lexoffice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexoffice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lexoffice/authentication/lexoffice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexoffice-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lexware
- group: company
  title: ''
  type: Website
  url: https://www.lexware.de/lexware-office/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lexware.io/docs/
- group: commercial
  href: https://artifacts.apis.io/lexoffice/plans/lexoffice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexoffice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lexoffice/rate-limits/lexoffice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lexoffice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lexoffice/finops/lexoffice-finops.yml
  title: ''
  type: FinOps
  url: finops/lexoffice-finops.yml
created: '2026-07-12'
description: lexoffice (rebranded to "lexware Office" in 2025) is a German cloud accounting, invoicing, and bookkeeping SaaS from Lexware (Haufe Group). Its public REST API lets developers push and pull business data - contacts, invoices, quotations, order confirmations, delivery notes, credit notes, dunnings, bookkeeping vouchers, files, payments, and profile metadata - and subscribe to webhooks via event subscriptions. Authentication is a self-serve Bearer API key. The API gateway moved from api.lexoffice.io to api.lexware.io on 26 May 2025 as part of the rebrand; the legacy host remained available through December 2025.
finops:
- has_sources: true
  method: generated
  name: lexoffice Finops
  primary_unit: ''
  service_category: Accounting and Invoicing Software
  slug: lexoffice-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lexoffice.png
layout: provider
modified: '2026-07-12'
name: lexoffice
nav: Providers
network: true
overview: 'lexoffice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Contacts API, Credit Notes API, Delivery Notes API, and 11 more. Tagged areas include Accounting, Invoicing, Bookkeeping, Finance, and Germany.


  The lexoffice catalog on APIs.io includes 1 Spectral governance ruleset.


  lexoffice''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: lexoffice Plans Pricing
  plan_count: 4
  slug: lexoffice-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: lexoffice Rate Limits
  slug: lexoffice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: lexoffice API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: lexoffice-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lexoffice/lexoffice-2026-07-25T225004.png
security:
- kind: authentication
  name: lexoffice Authentication
  slug: lexoffice-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: lexoffice Domain Security
  slug: lexoffice-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lexoffice
tags:
- Accounting
- Invoicing
- Bookkeeping
- Finance
- Germany
- Vouchers
- Contacts
- Software-as-a-Service
- Financial Software
website: https://www.lexware.de/lexware-office/
---
