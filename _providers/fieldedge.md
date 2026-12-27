---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: Manage customers, their service locations, and installed equipment records (make, model, age, and service history). Endpoint paths are modeled from FieldEdge's documented Customers & Locations module;
  name: FieldEdge Customers API
  provenance: modeled
  slug: fieldedge-customers-api
- description: Create and track work orders (service calls / jobs) through their lifecycle, including status transitions, notes, attachments (photos), and technician signatures captured in the mobile app. Endpoint p
  name: FieldEdge Work Orders API
  provenance: modeled
  slug: fieldedge-work-orders-api
- description: Read and manage appointments on the dispatch board - assigning jobs to technicians and viewing scheduled work across technicians and time windows. Endpoint paths are modeled from FieldEdge's documente
  name: FieldEdge Dispatch & Scheduling API
  provenance: modeled
  slug: fieldedge-dispatch-api
- description: Generate and retrieve invoices from completed work and record payments, feeding the QuickBooks accounting sync. Endpoint paths are modeled from FieldEdge's documented Invoices/Payments module; the aut
  name: FieldEdge Invoices & Payments API
  provenance: modeled
  slug: fieldedge-invoices-api
- description: Manage recurring service agreements (maintenance plans) tied to customers and equipment, including covered visits and renewal tracking. Endpoint paths are modeled from FieldEdge's documented Service A
  name: FieldEdge Service Agreements API
  provenance: modeled
  slug: fieldedge-service-agreements-api
- description: Read the flat-rate pricebook of services, parts, and materials used to build quotes and invoices in the field. Endpoint paths are modeled from FieldEdge's documented Pricebook module; the authoritativ
  name: FieldEdge Pricebook API
  provenance: modeled
  slug: fieldedge-pricebook-api
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://fieldedge.com/feed/
- group: auth
  href: https://artifacts.apis.io/fieldedge/security/fieldedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldedge-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fieldedge
- group: company
  title: ''
  type: Website
  url: https://fieldedge.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.fieldedge.com
- group: commercial
  title: ''
  type: Pricing
  url: https://fieldedge.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/fieldedge/plans/fieldedge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fieldedge-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://fieldedge.com/blog/feed/
created: '2026-07-03'
description: FieldEdge is field service management (FSM) software for HVAC, plumbing, electrical, and other home- and commercial-services contractors, owned by Xplor Technologies (branded "FieldEdge by Xplor"). It provides customer management, dispatching and scheduling, work orders, a technician mobile app, flat-rate pricebook, service agreements, invoicing and payments, and QuickBooks accounting sync. FieldEdge operates a partner-gated API delivered through an Azure API Management developer portal (docs.api.fieldedge.com); API products and keys are restricted to approved integration partners rather than being openly self-serve. The logical APIs listed here are honestly modeled from FieldEdge's documented product modules and its partner/integration surface - endpoint paths are modeled, not copied from a published public reference, because the reference and OpenAPI live behind the partner portal sign-in.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fieldedge.png
layout: provider
modified: '2026-10-06'
name: FieldEdge
nav: Providers
network: true
overview: 'FieldEdge is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Field Service Management, HVAC, Plumbing, Electrical, and Home Services.


  FieldEdge''s developer surface includes documentation, pricing, engineering blog, and 5 more developer resources.'
plans:
- name: FieldEdge Plans Pricing
  plan_count: 2
  slug: fieldedge-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fieldedge/fieldedge-2026-07-25T214426.png
security:
- kind: domain-security
  name: FieldEdge Domain Security
  slug: fieldedge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fieldedge
tags:
- Field Service Management
- HVAC
- Plumbing
- Electrical
- Home Services
- Dispatch
- Work Orders
- Contractors
- Xplor
website: https://fieldedge.com
---
