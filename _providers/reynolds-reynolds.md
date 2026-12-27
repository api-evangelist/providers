---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Access to dealership customer and prospect records held in the Reynolds ERA-IGNITE / POWER DMS - contact details, ownership history, and marketing consent - read and (per certification scope) written '
  name: Reynolds DMS Customer Data API
  provenance: modeled
  slug: reynolds-reynolds-dms-customer-data-api
- description: New and used vehicle inventory in the Reynolds DMS - VINs, stock numbers, pricing, and status - available to certified partners for read and pricing write-back (the "DMS writeback" pattern used by inv
  name: Reynolds Vehicle Inventory API
  provenance: modeled
  slug: reynolds-reynolds-vehicle-inventory-api
- description: Retail and lease deal, desking, and Finance and Insurance (F&I) data in the Reynolds DMS - deal structures, lender submissions, and F&I products - for certified partners to read and, where authorized,
  name: Reynolds Sales, Deals and F&I API
  provenance: modeled
  slug: reynolds-reynolds-sales-deals-fi-api
- description: Service department data - repair orders, labor operations, and appointments - in the Reynolds DMS. Certified service and scheduling partners push appointments into the DMS and pull DMS appointments an
  name: Reynolds Service and Repair Orders API
  provenance: modeled
  slug: reynolds-reynolds-service-repair-orders-api
- description: Parts department data in the Reynolds DMS - on-hand quantities, pricing, purchase orders, and suppliers - for certified parts, catalog, and e-commerce partners. Gated behind RCI certification; endpoin
  name: Reynolds Parts Inventory API
  provenance: modeled
  slug: reynolds-reynolds-parts-inventory-api
- description: Dealership accounting data in the Reynolds DMS - general ledger entries, accounts receivable and payable, cash receipts, and postings - exposed to certified accounting, reconciliation, and reporting p
  name: Reynolds Accounting API
  provenance: modeled
  slug: reynolds-reynolds-accounting-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/reynolds-reynolds/hosts/reynolds-reynolds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reynolds-reynolds-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reyrey.com/ext/terms-and-conditions-of-purchase-order
- group: operate
  title: ''
  type: Support
  url: https://support.reyrey.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.reyrey.com/Privacy.aspx
- group: company
  title: ''
  type: Newsroom
  url: https://www.reyrey.com/media/idm-promo
- group: company
  title: ''
  type: Blog
  url: https://www.reyrey.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/reynolds-reynolds/security/reynolds-reynolds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reynolds-reynolds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reyrey.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.reyrey.com/partners/reynolds-certified-interface
- group: start
  title: ''
  type: SignUp
  url: https://www.reyrey.com/company/reynolds-data-management
- group: commercial
  href: https://artifacts.apis.io/reynolds-reynolds/plans/reynolds-reynolds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reynolds-reynolds-plans-pricing.yml
coverage:
  checked: '2026-12-11'
  detail: Developer documentation at https://www.reyrey.com/partners/reynolds-certified-interface returns 403 Forbidden, blocking access to any API spec.
  evidence:
  - status: 403
    url: https://www.reyrey.com/partners/reynolds-certified-interface
  reason: auth-required
  state: gated
created: '2026-07-10'
description: Reynolds and Reynolds is one of the automotive industry's largest Dealership Management System (DMS) providers, running the ERA-IGNITE and POWER platforms that operate the core of thousands of franchised car dealerships - sales and desking, F&I, service and repair orders, parts inventory, CRM, and dealership accounting. Reynolds does NOT publish an open, self-serve developer API. All programmatic access to DMS data flows through the Reynolds Certified Interface (RCI) program, a certification-gated, contract-and-NDA partner program run by Reynolds Data Management. RCI provides secured, real-time, bi-directional interfaces so certified third parties can read from and write back to a dealer's Reynolds DMS. There is no public developer portal, no public API reference, and no published OpenAPI. The APIs below are logical groupings of the DMS data domains exposed through RCI; endpoints are modeled, not sourced from public documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reynolds-reynolds.png
layout: provider
modified: '2026-10-06'
name: Reynolds and Reynolds
nav: Providers
network: true
overview: 'Reynolds and Reynolds is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealership Management System, DMS, Reynolds Certified Interface, and RCI.


  Reynolds and Reynolds'' developer surface includes support, engineering blog, documentation, signup flow, and 7 more developer resources.'
plans:
- name: Reynolds and Reynolds Plans Pricing
  plan_count: 2
  slug: reynolds-reynolds-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 16.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reynolds-reynolds/reynolds-reynolds-2026-09-02T153742.png
security:
- kind: domain-security
  name: Reynolds and Reynolds Domain Security
  slug: reynolds-reynolds-domain-security
  summary_line: DMARC
slug: reynolds-reynolds
tags:
- Automotive
- Dealership Management System
- DMS
- Reynolds Certified Interface
- RCI
- Certified Interface
- Partner API
- Gated Access
website: https://www.reyrey.com
---
