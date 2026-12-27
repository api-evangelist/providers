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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: Storable Agentic Access
  operation_count: 69
  slug: storable-agentic-access
  summary_line: 69 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Delinquency event tracking and lien-unit auctions.
  name: Storable Delinquency & Auctions API
  slug: storable-delinquency-auctions-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Lease/rental documents and electronic signature.
  name: Storable Documents & eSign API
  slug: storable-documents-esign-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Gate codes, access points, and gate activity logging.
  name: Storable Gate Access API
  slug: storable-gate-access-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Tenant protection plan summary, activity, and enrollment settings.
  name: Storable Insurance API
  slug: storable-insurance-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Lead pipeline - reservations, inquiries, waitlist.
  name: Storable Leads & Reservations API
  slug: storable-leads-reservations-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Tenant ledgers, payments, payment methods, invoices.
  name: Storable Ledgers & Payments API
  slug: storable-ledgers-payments-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Rental move-in and move-out lifecycle.
  name: Storable Move Ins & Outs API
  slug: storable-move-ins-outs-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Asynchronous report requests at the facility and company level.
  name: Storable Reporting API
  slug: storable-reporting-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Facility and unit-level operational task management.
  name: Storable Tasks API
  slug: storable-tasks-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Tenant accounts, preferences, notes, and eligibility.
  name: Storable Tenants API
  slug: storable-tenants-api
- baseURL: https://api.storedgefms.com/v1
  baseurl_source: declared
  description: Unit inventory, unit groups/types, and tiered rate management.
  name: Storable Units & Rates API
  slug: storable-units-rates-api
artifact_total: 29
collections:
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions API
  slug: open-storable-delinquency-auctions-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Documents & eSign API
  slug: open-storable-documents-esign-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Gate Access API
  slug: open-storable-gate-access-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Insurance API
  slug: open-storable-insurance-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Leads & Reservations API
  slug: open-storable-leads-reservations-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Ledgers & Payments API
  slug: open-storable-ledgers-payments-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Move Ins & Outs API
  slug: open-storable-move-ins-outs-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Reporting API
  slug: open-storable-reporting-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Tasks API
  slug: open-storable-tasks-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Tenants API
  slug: open-storable-tenants-api
- collection_type: open
  name: Storable Edge (storEDGE) Delinquency & Auctions Units & Rates API
  slug: open-storable-units-rates-api
common:
- group: other
  href: https://artifacts.apis.io/storable/capabilities/storable-capability-edges.yml
  title: Storable Business Capability Map
  type: CapabilityMap
  url: capabilities/storable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/storable/agentic-access/storable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/storable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/storable/security/storable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/storable/authentication/storable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storable-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/storableinc
- group: company
  title: ''
  type: Website
  url: https://www.storable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.storedgefms.com/docs/v1.html
- group: commercial
  href: https://artifacts.apis.io/storable/plans/storable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/storable/rate-limits/storable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/storable/finops/storable-finops.yml
  title: ''
  type: FinOps
  url: finops/storable-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.storable.com/blog/
created: '2026-07-03'
description: Storable is the leading technology provider for the self-storage industry, serving 33,000+ facilities through a family of brands - SiteLink (legacy Web Edition property management, sold with a partner/NDA-gated SOAP API), storEDGE (modern cloud property management with a documented REST API at api.storedgefms.com), and the SpareFoot storage-unit listing marketplace. This entry models the storEDGE REST API, whose endpoint reference is genuinely publicly documented (no NDA to read the docs), while call access itself requires being a storEDGE customer and generating one-legged OAuth 1.0 credentials (API access key/secret) tied to a facility ID.
finops:
- has_sources: true
  method: generated
  name: Storable Finops
  primary_unit: ''
  service_category: Vertical SaaS - Property Management
  slug: storable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storable.png
layout: provider
modified: '2026-07-03'
name: Storable
nav: Providers
network: true
overview: 'Storable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Delinquency & Auctions API, Documents & eSign API, Gate Access API, and 8 more. Tagged areas include Self Storage, Property Management, Facility Management, Tenants, and Reservations.


  The Storable catalog on APIs.io includes 1 Spectral governance ruleset.


  Storable''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Storable Plans Pricing
  plan_count: 3
  slug: storable-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Storable Rate Limits
  slug: storable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Storable API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 4
  slug: storable-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/storable/storable-2026-09-02T160924.png
security:
- kind: authentication
  name: Storable Authentication
  slug: storable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Storable Domain Security
  slug: storable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: storable
tags:
- Self Storage
- Property Management
- Facility Management
- Tenants
- Reservations
- Payments
- Site Link
- storEDGE
- SpareFoot
website: https://www.storable.com/
---
