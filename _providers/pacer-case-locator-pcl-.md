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
- description: The PACER Case Locator (PCL) API allows users to programmatically search the nationwide index of federal court cases for U.S. district, bankruptcy, and appellate courts.
  name: PACER Case Locator (PCL) API
  slug: pacer-case-locator-pcl-
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pacer-case-locator-pcl-/plans/pacer-case-locator-pcl--plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pacer-case-locator-pcl--plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pacer-case-locator-pcl-/rate-limits/pacer-case-locator-pcl--rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pacer-case-locator-pcl--rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pacer-case-locator-pcl-/finops/pacer-case-locator-pcl--finops.yml
  title: ''
  type: FinOps
  url: finops/pacer-case-locator-pcl--finops.yml
- group: auth
  href: https://artifacts.apis.io/pacer-case-locator-pcl-/security/pacer-case-locator-pcl--domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacer-case-locator-pcl--domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pacer.uscourts.gov
- group: docs
  title: ''
  type: Documentation
  url: https://pacer.uscourts.gov/file-case/developer-resources
- group: operate
  title: ''
  type: Contact
  url: mailto:developers@psc.uscourts.gov
- group: company
  title: ''
  type: Blog
  url: https://pacer.uscourts.gov/rss.xml
created: '2024-11-20'
description: The PACER Case Locator (PCL) is a nationwide index of federal court cases. The public PCL API allows users to programmatically search the PCL for federal cases across U.S. district, bankruptcy, and appellate courts using the same search functionality and dataset as the PCL web application.
finops:
- has_sources: false
  method: generated
  name: PACER Case Locator (PCL) Finops
  primary_unit: request
  service_category: API
  slug: pacer-case-locator-pcl--finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pacer-case-locator-pcl-.png
layout: provider
modified: '2026-04-28'
name: PACER Case Locator (PCL)
nav: Providers
network: true
overview: 'PACER Case Locator (PCL) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Courts, Federal Cases, Government, and Legal.


  PACER Case Locator (PCL)''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: PACER Case Locator (PCL) Plans Pricing
  plan_count: 3
  slug: pacer-case-locator-pcl--plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: PACER Case Locator (PCL) Rate Limits
  slug: pacer-case-locator-pcl--rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pacer-case-locator-pcl-/pacer-case-locator-pcl--2026-06-20T191307.png
security:
- kind: domain-security
  name: PACER Case Locator (PCL) Domain Security
  slug: pacer-case-locator-pcl--domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: pacer-case-locator-pcl-
tags:
- Courts
- Federal Cases
- Government
- Legal
website: https://pacer.uscourts.gov
---
