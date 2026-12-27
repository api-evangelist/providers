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
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Homebase REST API provides programmatic access to employee scheduling, time tracking, payroll synchronization, and team management features. Authenticated via API key, it enables third-party devel
  name: Homebase API
  slug: homebase-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/homebase/security/homebase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/homebase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/homebase/security/homebase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homebase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homebase/security/homebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homebase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinhomebase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.joinhomebase.com/api-docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/homebase-app
- group: company
  title: ''
  type: Blog
  url: https://www.joinhomebase.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinhomebase.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinhomebase.com/
- group: other
  title: ''
  type: X
  url: https://x.com/joinhomebase
- group: operate
  title: ''
  type: Support
  url: https://support.joinhomebase.com/s/
- group: build
  title: ''
  type: Integrations
  url: https://www.joinhomebase.com/integrations
- group: commercial
  href: https://artifacts.apis.io/homebase/plans/homebase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homebase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/homebase/rate-limits/homebase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/homebase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/homebase/finops/homebase-finops.yml
  title: ''
  type: FinOps
  url: finops/homebase-finops.yml
- group: design
  href: https://artifacts.apis.io/homebase/json-ld/homebase-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/homebase-context.jsonld
- group: company
  href: https://artifacts.apis.io/homebase/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
created: 2026-06-12
description: Homebase is an all-in-one workforce management platform for small businesses, offering employee scheduling, time tracking, payroll, team communication, and HR tools designed for hourly teams. Founded in 2014 and headquartered in San Francisco, California, Homebase serves over 100,000 small businesses across restaurants, retail, and service industries. The platform provides a REST API that enables third-party integrations and custom applications to access scheduling, time tracking, payroll sync, and team management data. Developers can authenticate via API key obtained through the Homebase account settings portal, with the base endpoint at app.joinhomebase.com/api/public. Homebase integrates natively with major point-of-sale systems, payroll providers, and HR platforms including Square, Toast, Clover, Gusto, ADP, and QuickBooks.
finops:
- has_sources: false
  method: generated
  name: Homebase Finops
  primary_unit: ''
  service_category: ''
  slug: homebase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homebase.png
jsonld:
- class_count: 15
  name: Homebase Context
  property_count: 1
  slug: homebase-context
layout: provider
modified: '2026-06-12'
name: Homebase
nav: Providers
network: true
overview: 'Homebase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Time Tracking, Payroll, Human Resources, and Workforce Management.


  The Homebase catalog on APIs.io includes 1 JSON-LD context.


  Homebase''s developer surface includes documentation, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Homebase Plans Pricing
  plan_count: 4
  slug: homebase-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Homebase Rate Limits
  slug: homebase-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 18.8
      score: 30.4
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homebase/homebase-2026-06-20T182820.png
security:
- kind: domain-security
  name: Homebase Domain Security
  slug: homebase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Homebase Vulnerability Disclosure
  slug: homebase-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Homebase Trust Center
  slug: homebase-trust-center
  summary_line: SOC 2, PCI DSS
slug: homebase
tags:
- Scheduling
- Time Tracking
- Payroll
- Human Resources
- Workforce Management
- Team Communication
- Employee Scheduling
- Small Business
- Hourly Workers
- Integration
website: https://www.joinhomebase.com/
---
