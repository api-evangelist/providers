---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: HCM v2 REST API for accessing worker demographics, payroll, time and attendance, benefits, talent, and organization data in ADP Workforce Now. Authentication uses OAuth 2.0 (client credentials) with m
  name: ADP Workforce Now HCM API
  slug: hcm-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/adp-workforce-now/security/adp-workforce-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adp-workforce-now-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adp.com/~/spark_feed/insights-trends
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/adpworkforcenow
- group: company
  title: ''
  type: Website
  url: https://www.adp.com/what-we-offer/products/adp-workforce-now.aspx
- group: docs
  title: ''
  type: Documentation
  url: https://developers.adp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.adp.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adp.com/what-we-offer/products/adp-workforce-now.aspx
- group: start
  title: ''
  type: Signup
  url: https://developers.adp.com/register
- group: start
  title: ''
  type: Login
  url: https://workforcenow.adp.com
- group: other
  title: ''
  type: Marketplace
  url: https://apps.adp.com
- group: operate
  title: ''
  type: Support
  url: https://www.adp.com/contact-us/customer-service.aspx
created: '2026-05-11'
description: ADP Workforce Now is ADP's cloud-based human capital management (HCM) suite for mid-sized businesses, covering payroll, HR, benefits administration, time and attendance, talent management, and analytics in a single platform. The product offers tax filing, compliance reporting, mobile self-service, and marketplace integrations through ADP's developer ecosystem. The ADP Workforce Now APIs (HCM v2) use OAuth 2.0 / OpenID Connect with mutual TLS client certificates and expose worker, payroll, time, benefits, and talent data through ADP API Central.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adp-workforce-now.png
layout: provider
modified: '2026-05-11'
name: ADP Workforce Now
nav: Providers
network: true
overview: 'ADP Workforce Now is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include HCM, Payroll, Human Resources, Workforce Management, and Benefits.


  ADP Workforce Now''s developer surface includes engineering blog, documentation, pricing, signup flow, support, and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.82
      facet: regulatory
      mean: 18.8
      score: 0.0
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adp-workforce-now/adp-workforce-now-2026-06-20T165101.png
security:
- kind: domain-security
  name: ADP Workforce Now Domain Security
  slug: adp-workforce-now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adp-workforce-now
tags:
- HCM
- Payroll
- Human Resources
- Workforce Management
- Benefits
- Time and Attendance
- Talent Management
- Employee Benefits
website: https://www.adp.com/what-we-offer/products/adp-workforce-now.aspx
---
