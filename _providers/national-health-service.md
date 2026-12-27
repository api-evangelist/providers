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
api_count: 1
apis:
- description: Use this API to submit ambulance data to the NHS Data Processing Service (DPS) so that it can be made available for analysis and review by NHS England and ambulance trusts.
  name: NHS Ambulance Data Submission FHIR API
  slug: ambulance-data-submission-fhir
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/national-health-service/plans/national-health-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-health-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-health-service/rate-limits/national-health-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-health-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-health-service/finops/national-health-service-finops.yml
  title: ''
  type: FinOps
  url: finops/national-health-service-finops.yml
- group: auth
  href: https://artifacts.apis.io/national-health-service/security/national-health-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/national-health-service-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/national-health-service/security/national-health-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-health-service-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nhs
- group: company
  title: ''
  type: Website
  url: https://www.nhs.uk/
- group: start
  title: ''
  type: Portal
  url: https://digital.nhs.uk/developer
- group: other
  title: ''
  type: ApiCatalog
  url: https://digital.nhs.uk/developer/api-catalogue
created: '2025-01-07'
description: The National Health Service (NHS) of England publishes a catalogue of APIs for health and care providers, including the Ambulance Data Submission FHIR API used to submit ambulance data to the NHS Data Processing Service (DPS) for analysis and review by NHS England and ambulance trusts.
finops:
- has_sources: false
  method: generated
  name: National Health Service Finops
  primary_unit: request
  service_category: API
  slug: national-health-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-health-service.png
layout: provider
modified: '2026-04-28'
name: National Health Service
nav: Providers
network: true
overview: 'National Health Service is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ambulance, Health, Healthcare, and National Health Service.


  National Health Service''s developer surface includes developer portal and 8 more developer resources.'
plans:
- name: National Health Service Plans Pricing
  plan_count: 3
  slug: national-health-service-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: National Health Service Rate Limits
  slug: national-health-service-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-health-service/national-health-service-2026-06-20T190024.png
security:
- kind: domain-security
  name: National Health Service Domain Security
  slug: national-health-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: National Health Service Vulnerability Disclosure
  slug: national-health-service-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: national-health-service
tags:
- Ambulance
- Health
- Healthcare
- National Health Service
website: https://www.nhs.uk/
---
