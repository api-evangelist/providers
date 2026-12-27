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
- description: The NTIS National Technical Reports Library (NTRL) offers online, free and open access to authenticated government technical reports and documents.
  name: National Technical Information Service
  slug: national-technical-information-service
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/national-technical-information-service/plans/national-technical-information-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-technical-information-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-technical-information-service/rate-limits/national-technical-information-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-technical-information-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-technical-information-service/finops/national-technical-information-service-finops.yml
  title: ''
  type: FinOps
  url: finops/national-technical-information-service-finops.yml
- group: auth
  href: https://artifacts.apis.io/national-technical-information-service/security/national-technical-information-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-technical-information-service-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-technical-information-service
- group: company
  title: ''
  type: Website
  url: https://www.ntis.gov/
- group: start
  title: ''
  type: Portal
  url: https://ntrl.ntis.gov/
created: '2024-12-03'
description: The National Technical Information Service (NTIS) is a government agency that serves as the largest central resource for government-funded scientific, technical, engineering, and business-related information, collecting, archiving, and disseminating data and reports on energy, aerospace, health, and environmental topics.
finops:
- has_sources: false
  method: generated
  name: National Technical Information Service Finops
  primary_unit: request
  service_category: API
  slug: national-technical-information-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-technical-information-service.png
layout: provider
modified: '2026-04-28'
name: National Technical Information Service
nav: Providers
network: true
overview: 'National Technical Information Service is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Information, and Technical.


  National Technical Information Service''s developer surface includes developer portal and 6 more developer resources.'
plans:
- name: National Technical Information Service Plans Pricing
  plan_count: 3
  slug: national-technical-information-service-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: National Technical Information Service Rate Limits
  slug: national-technical-information-service-rate-limits
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-technical-information-service/national-technical-information-service-2026-06-20T190042.png
security:
- kind: domain-security
  name: National Technical Information Service Domain Security
  slug: national-technical-information-service-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-technical-information-service
tags:
- Federal Government
- Information
- Technical
website: https://www.ntis.gov/
---
