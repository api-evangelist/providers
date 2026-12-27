---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tillpoint/security/tillpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tillpoint-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tillpoint
- group: company
  title: ''
  type: Website
  url: https://www.tillpoint.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.tillpoint.com/pos-system-integration/
- group: commercial
  href: https://artifacts.apis.io/tillpoint/plans/tillpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tillpoint-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/tillpoint/finops/tillpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/tillpoint-finops.yml
- group: other
  title: ''
  type: ProductPage
  url: https://www.tillpoint.com/
created: '2026-07-11'
description: Tillpoint is a modular, cloud-based EPOS (electronic point of sale) and business management platform for retail, hospitality, and services. A single subscription bundles 25+ modules - Point of Sale, Inventory, Customers/CRM, Staff, Accounting, Purchase Orders, Reporting, and more - across one terminal or thousands of locations. As of this review Tillpoint does not publish a documented public or partner developer API - there is no developer portal, no API reference, and no OpenAPI. Connectivity is delivered through pre-built integrations (QuickBooks Online, Xero, WooCommerce, PayPal, Worldpay, Mailchimp). The API surfaces catalogued here (Point of Sale, Inventory, Customers, Accounting) are logical capability areas of the platform and are honestly marked as endpointsModeled - no endpoints are fabricated. Direct/programmatic access requires contacting Tillpoint.
finops:
- has_sources: true
  method: generated
  name: Tillpoint Finops
  primary_unit: ''
  service_category: Point of Sale and Business Management
  slug: tillpoint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tillpoint.png
layout: provider
modified: '2026-07-25'
name: Tillpoint
nav: Providers
network: true
overview: 'Tillpoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, EPOS, Retail, Business Management, and Inventory.


  Tillpoint''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Tillpoint Plans Pricing
  plan_count: 3
  slug: tillpoint-plans-pricing
random_paper: 31
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tillpoint/tillpoint-2026-09-02T163747.png
security:
- kind: domain-security
  name: Tillpoint Domain Security
  slug: tillpoint-domain-security
  summary_line: TLSv1.3
slug: tillpoint
tags:
- Point-of-Sale
- EPOS
- Retail
- Business Management
- Inventory
- Hospitality
- CRM
- Accounting
website: https://www.tillpoint.com
---
