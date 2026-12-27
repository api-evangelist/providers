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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Core REST API providing access to driver management, vehicle tracking, Hours of Service logs, IFTA trip reports, inspection reports, dashcam events, dispatch workflows, geofencing, messaging, fuel pur
  name: Motive Fleet API
  slug: motive-fleet-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/motive/security/motive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/motive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/motive/security/motive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gomotive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.gomotive.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer-docs.gomotive.com/reference/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gomotive.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KeepTruckin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/motive-inc
- group: other
  title: ''
  type: X
  url: https://twitter.com/Motive_inc
- group: company
  title: ''
  type: Blog
  url: https://gomotive.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://gomotive.com/blog/feed
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gomotive.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gomotive.com/legal/api-terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/motive/plans/motive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/motive/rate-limits/motive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/motive/finops/motive-finops.yml
  title: ''
  type: FinOps
  url: finops/motive-finops.yml
- group: start
  href: https://artifacts.apis.io/motive/blogs/blogs.json
  title: ''
  type: BlogIndex
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/motive/json-ld/motive-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/motive-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/motive/terms/motive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motive/eligibility/motive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/motive/ai-preferences/motive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/motive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/motive/data-license/motive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/motive-data-license.yml
created: 2026-06-12
description: Motive (formerly KeepTruckin) is a fleet management platform serving more than 120,000 businesses across trucking, logistics, construction, agriculture, and field service industries. The Motive REST API provides programmatic access to driver management, vehicle tracking, Hours of Service (HOS) compliance, IFTA reporting, dashcam events, dispatch workflows, geofencing, and real-time location data. Developers authenticate via OAuth 2.0 with scoped access tokens and can reach endpoints at api.gomotive.com (or the legacy api.keeptruckin.com base URL). The self-serve Developer Portal allows partners to build and publish apps to the Motive App Marketplace, and Postman collections are available alongside interactive API reference documentation.
finops:
- has_sources: false
  method: generated
  name: Motive Finops
  primary_unit: ''
  service_category: ''
  slug: motive-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motive.png
jsonld:
- class_count: 30
  name: Motive Context
  property_count: 0
  slug: motive-context
layout: provider
modified: '2026-06-12'
name: Motive
nav: Providers
network: true
overview: 'Motive is listed with 1 API on the [APIs.io](https://apis.io/) network: Fleet API. Tagged areas include Fleet Management, Trucking, Logistics, GPS Tracking, and Hours of Service.


  The Motive catalog on APIs.io includes 1 JSON-LD context.


  Motive''s developer surface includes documentation, API reference, engineering blog, and 19 more developer resources.'
plans:
- name: Motive Plans Pricing
  plan_count: 3
  slug: motive-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Motive Rate Limits
  slug: motive-rate-limits
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 10.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 28.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motive/motive-2026-06-20T185825.png
security:
- kind: domain-security
  name: Motive Domain Security
  slug: motive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Motive Trust Center
  slug: motive-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: motive
tags:
- Fleet Management
- Trucking
- Logistics
- GPS Tracking
- Hours of Service
- ELD
- IFTA
- Dash Cam
- Dispatch
- Compliance
- Driver Management
- Telematics
website: https://gomotive.com/
---
