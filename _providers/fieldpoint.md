---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Fieldpoint Data Transfer Service (FPDTS) is Fieldpoint's open REST API that enables data exchange between the Fieldpoint FSM platform and external enterprise systems. The API supports creating and
  name: Fieldpoint REST API (FPDTS)
  slug: fieldpoint-rest-api-fpdts
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/fieldpoint/security/fieldpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldpoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fieldpoint.net
- group: docs
  title: ''
  type: Documentation
  url: https://fieldpoint.net/integrations/
- group: company
  title: ''
  type: Blog
  url: https://fieldpoint.net/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fieldpoint-service-applications
- group: other
  title: ''
  type: X
  url: https://twitter.com/fieldpointtalks
- group: operate
  title: ''
  type: Support
  url: https://fieldpointsupport.net/
- group: other
  title: ''
  type: CaseStudies
  url: https://fieldpoint.net/case-studies/
- group: commercial
  href: https://artifacts.apis.io/fieldpoint/plans/fieldpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fieldpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fieldpoint/rate-limits/fieldpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fieldpoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fieldpoint/finops/fieldpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/fieldpoint-finops.yml
created: '2026-06-13'
description: Fieldpoint is an enterprise field service management (FSM) platform built for commercial contractors and service organizations across HVAC, electrical, fire inspection, security, medical equipment, and technology verticals. The platform covers the full service lifecycle including quoting, work order management, scheduling and dispatching, mobile technician apps, inventory tracking, service contracts, project costing, and customer management. Fieldpoint exposes an open REST API known as the Fieldpoint Data Transfer Service (FPDTS) that enables custom integrations with ERP, CRM, accounting, payroll, and workforce management systems. The platform ships pre-built connectors for Microsoft Dynamics GP/365, NetSuite, QuickBooks, Salesforce, WorkMarket, AvaTax, and more, while the FPDTS API allows enterprises to build bespoke integrations with any additional back-office system.
finops:
- has_sources: false
  method: generated
  name: Fieldpoint Finops
  primary_unit: ''
  service_category: ''
  slug: fieldpoint-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fieldpoint.png
jsonld:
- class_count: 7
  name: Fieldpoint Context
  property_count: 14
  slug: fieldpoint-context
layout: provider
modified: '2026-06-13'
name: Fieldpoint
nav: Providers
network: true
overview: 'Fieldpoint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Field Service Management, Work Orders, Scheduling, Dispatching, and Technician Management.


  The Fieldpoint catalog on APIs.io includes 1 JSON-LD context.


  Fieldpoint''s developer surface includes documentation, engineering blog, support, and 8 more developer resources.'
plans:
- name: Fieldpoint Plans Pricing
  plan_count: 2
  slug: fieldpoint-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Fieldpoint Rate Limits
  slug: fieldpoint-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fieldpoint/fieldpoint-2026-06-20T181152.png
security:
- kind: domain-security
  name: Fieldpoint Domain Security
  slug: fieldpoint-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fieldpoint
tags:
- Field Service Management
- Work Orders
- Scheduling
- Dispatching
- Technician Management
- Asset Tracking
- Service Contracts
- Mobile Workforce
- Inventory
- Enterprise Software
website: https://fieldpoint.net
---
