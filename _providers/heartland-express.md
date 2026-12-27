---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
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
api_count: 1
apis:
- description: The Heartland Express API provides access to platform services and data for enterprise integration and automation.
  name: Heartland Express API
  slug: heartland-express-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/heartland-express/hosts/heartland-express-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heartland-express-hosts.yml
- group: other
  href: https://artifacts.apis.io/heartland-express/vendors/heartland-express-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/heartland-express-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.heartlandexpress.com/news
- group: commercial
  href: https://artifacts.apis.io/heartland-express/plans/heartland-express-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heartland-express-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heartland-express/rate-limits/heartland-express-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heartland-express-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heartland-express/finops/heartland-express-finops.yml
  title: ''
  type: FinOps
  url: finops/heartland-express-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.heartlandexpress.com/news
- group: auth
  href: https://artifacts.apis.io/heartland-express/security/heartland-express-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heartland-express-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heartlandexpress
- group: company
  title: ''
  type: Website
  url: https://www.heartlandexpress.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heartlandexpress.com/privacy-policy
created: '2026-04-19'
description: Heartland Express is a leading transportation and logistics company in the United States, offering a comprehensive suite of services for truck drivers, carriers, and shippers. Their platform provides tools for load management, driver recruitment, compliance, and real‑time tracking. The Heartland Express API enables programmatic access to these services, allowing partners to integrate carrier data, automate freight operations, retrieve shipment status, and manage driver and equipment information securely across enterprise systems.
finops:
- has_sources: true
  method: generated
  name: Heartland Express Finops
  primary_unit: partner-agreement
  service_category: Transportation / Logistics Carrier Partner API
  slug: heartland-express-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heartland-express.png
layout: provider
modified: '2026-10-06'
name: Heartland Express
nav: Providers
network: true
overview: 'Heartland Express is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trucking, Transportation, Logistics, Freight, and Carrier.


  Heartland Express'' developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Heartland Express Plans Pricing
  plan_count: 1
  slug: heartland-express-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Heartland Express Rate Limits
  slug: heartland-express-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heartland-express/heartland-express-2026-06-20T182606.png
security:
- kind: domain-security
  name: Heartland Express Domain Security
  slug: heartland-express-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heartland-express
tags:
- Trucking
- Transportation
- Logistics
- Freight
- Carrier
website: https://www.heartlandexpress.com
---
