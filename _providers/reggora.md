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
    auth_clarity: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Create and manage the loan records that appraisal orders are placed against - sync loan data from the LOS, retrieve loan detail, update loan fields, and receive a webhook when a loan is deleted. Endpo
  name: Reggora Loans API
  slug: reggora-loans-api
- description: Place appraisal orders against a loan, list and retrieve orders, track order status through the appraisal lifecycle, and manage order-level actions. Order-created and order-updated events are delivere
  name: Reggora Orders (Appraisals) API
  slug: reggora-orders-api
- description: List the appraisal products (report types and associated fees) a lender has configured so an integration can present valid product options when placing an order. Endpoints modeled from Reggora's docum
  name: Reggora Products API
  slug: reggora-products-api
- description: Retrieve appraisal report submissions on an order, request and track revisions, and drive the document review workflow between lender and vendor. Endpoints modeled from Reggora's documented submission
  name: Reggora Submissions & Revisions API
  slug: reggora-submissions-revisions-api
- description: Access the eVault to list, upload, and download appraisal documents and supporting files associated with an order. Endpoints modeled from Reggora's documented eVault resource.
  name: Reggora Documents (eVault) API
  slug: reggora-documents-evault-api
- description: 'Manage the appraisal vendors (appraisers and AMCs) a lender works with and the lender''s branch structure used to route and assign orders. Endpoints modeled from Reggora''s documented vendor and branch '
  name: Reggora Vendors & Branches API
  slug: reggora-vendors-branches-api
- description: Authenticate integrations with a JWT bearer token plus a per-integration API key, and manage the lender users that act within the platform. Endpoints modeled from Reggora's documented authentication a
  name: Reggora Users & Authentication API
  slug: reggora-users-auth-api
- description: Subscribe to server-to-server webhook callbacks that notify an integration when an order is created or updated and when a loan is deleted. Delivery is HTTP POST to a configured endpoint URL, not a Web
  name: Reggora Webhook Events API
  slug: reggora-webhooks-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/reggora/security/reggora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reggora-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reggora/security/reggora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reggora-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reggora
- group: company
  title: ''
  type: Website
  url: https://www.reggora.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.reggora.io/docs/
- group: commercial
  href: https://artifacts.apis.io/reggora/plans/reggora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reggora-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reggora/rate-limits/reggora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reggora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reggora/finops/reggora-finops.yml
  title: ''
  type: FinOps
  url: finops/reggora-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.reggora.com/blog
created: '2026-07-04'
description: Reggora is a modern appraisal management platform that connects mortgage lenders and appraisal vendors on a single system, automating the appraisal lifecycle from order placement and product selection through payment, document submission, revision review, and delivery back into the loan origination system (LOS). Reggora exposes a documented Lender API and Vendor API so lenders can manage 100% of their appraisal orders directly from their own LOS or proprietary tech stack. All key platform functionality is available via secure REST endpoints (JWT bearer token plus a per-integration API key), with sandbox and production environments and webhook callbacks for loan and order events. Endpoint paths in this catalog are modeled from Reggora's documented resource areas; the full reference is partner-facing at api.reggora.io/docs.
finops:
- has_sources: true
  method: generated
  name: Reggora Finops
  primary_unit: ''
  service_category: Financial Services Software
  slug: reggora-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reggora.png
layout: provider
modified: '2026-07-04'
name: Reggora
nav: Providers
network: true
overview: 'Reggora is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Appraisal Management, Mortgage, Lending, Real Estate, and Valuation.


  Reggora''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Reggora Plans Pricing
  plan_count: 2
  slug: reggora-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Reggora Rate Limits
  slug: reggora-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 14.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reggora/reggora-2026-09-02T153241.png
security:
- kind: domain-security
  name: Reggora Domain Security
  slug: reggora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reggora Trust Center
  slug: reggora-trust-center
  summary_line: SOC 2, PCI DSS
slug: reggora
tags:
- Appraisal Management
- Mortgage
- Lending
- Real Estate
- Valuation
- Loan Origination
- LOS Integration
- Fintech
website: https://www.reggora.com
---
