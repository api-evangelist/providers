---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yr Agentic Access
  operation_count: 38
  slug: yr-no-agentic-access
  summary_line: 38 operations
api_count: 5
apis:
- description: REST API for historical meteorological observation data from weather stations worldwide, maintained by MET Norway. Access time-series temperature, precipitation, wind, and other observations.
  name: Frost API
  slug: frost-api
- description: Forecasts of air quality for locations in Norway, including concentrations of PM2.5, PM10, NO2, and ozone, with daily and hourly granularity.
  name: Air Quality Forecast API
  slug: air-quality-forecast-api
- baseURL: https://api.met.no/weatherapi/metalerts/2.0
  baseurl_source: contract
  description: Weather alert endpoints
  name: Yr Alerts API
  slug: yr-no-alerts-api
- baseURL: https://api.met.no/weatherapi/locationforecast/2.0/
  baseurl_source: declared
  conformant_ops: 0
  description: Forecast data endpoints
  name: Yr Data API
  slug: yr-no-data-api
- baseURL: https://api.met.no/weatherapi/locationforecast/2.0/
  baseurl_source: declared
  conformant_ops: 0
  description: Service metadata endpoints
  name: Yr Metadata API
  slug: yr-no-metadata-api
artifact_total: 22
collections:
- collection_type: open
  name: Locationforecast alerts API
  slug: open-yr-no-alerts-api
- collection_type: open
  name: Locationforecast alerts data API
  slug: open-yr-no-data-api
- collection_type: open
  name: Locationforecast alerts metadata API
  slug: open-yr-no-metadata-api
common:
- group: agent
  href: https://artifacts.apis.io/yr-no/agentic-access/yr-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yr-no-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yr-no/security/yr-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yr-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yr-no/security/yr-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yr-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yr.no/en
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yr.no/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/YR
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/metno
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/met-norway/
- group: company
  title: ''
  type: Blog
  url: https://developer.yr.no/
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.yr.no/doc/TermsOfService/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.yr.no/doc/TermsOfService/
- group: commercial
  title: ''
  type: License
  url: https://developer.yr.no/doc/License/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.met.no/en/About-us/privacy
- group: other
  title: ''
  type: X
  url: https://twitter.com/meteorologene
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/yrno-22652235447/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.yr.no/doc/GettingStarted/
- group: commercial
  href: https://artifacts.apis.io/yr-no/plans/yr-no-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yr-no-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yr-no/rate-limits/yr-no-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yr-no-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yr-no/finops/yr-no-finops.yml
  title: ''
  type: FinOps
  url: finops/yr-no-finops.yml
- group: commercial
  href: https://artifacts.apis.io/yr-no/terms/yr-no-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yr-no-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yr-no/privacy/yr-no-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yr-no-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/yr-no/data-license/yr-no-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yr-no-data-license.yml
created: '2026-06-13'
description: Yr is a weather service from the Norwegian Meteorological Institute (MET Norway) and the Norwegian Broadcasting Corporation (NRK), providing free, high-quality weather forecasts for locations worldwide via a simple REST interface. The MET Weather API offers a comprehensive suite of products including location-based forecasts, weather alerts, nowcasts, ocean forecasts, aviation weather, sunrise and sun event calculations, radar imagery, and historical meteorological observation data. All data is open under CC BY 4.0 and requires only a User-Agent identification header — no API key or account is needed.
examples:
- key_count: 3
  name: Yr Compact Forecast Example
  slug: yr-no-compact-forecast-example
- key_count: 2
  name: Yr Metalert Example
  slug: yr-no-metalert-example
- key_count: 3
  name: Yr Oceanforecast Example
  slug: yr-no-oceanforecast-example
- key_count: 2
  name: Yr Sunrise Example
  slug: yr-no-sunrise-example
finops:
- has_sources: false
  method: generated
  name: Yr Finops
  primary_unit: ''
  service_category: ''
  slug: yr-no-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yr-no.png
json_schemas:
- name: MET Norway MetAlerts GeoJSON Schema
  property_count: 2
  slug: yr-no-alert
- name: MET Norway Forecast Response Schema
  property_count: 3
  slug: yr-no-forecast
jsonld:
- class_count: 21
  name: Yr No Context
  property_count: 48
  slug: yr-no-context
layout: provider
modified: '2026-06-13'
name: Yr
nav: Providers
network: true
overview: 'Yr publishes 5 API contracts indexed on the [APIs.io](https://apis.io/) network, including Alerts API, Data API, Metadata API, and 2 more. Tagged areas include Weather, Forecast, Meteorology, Climate, and Norway.


  The Yr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yr''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 18 more developer resources.'
plans:
- name: Yr Plans Pricing
  plan_count: 1
  slug: yr-no-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Yr Rate Limits
  slug: yr-no-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Yr — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: yr-no-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.3
      score: 26.5
      weight: 0.15
    base: 37.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 59.5
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yr-no/yr-no-2026-06-20T201749.png
security:
- kind: domain-security
  name: Yr Domain Security
  slug: yr-no-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Yr Vulnerability Disclosure
  slug: yr-no-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yr-no
tags:
- Weather
- Forecast
- Meteorology
- Climate
- Norway
- Nordic
- Open Data
- Aviation Weather
- Marine Weather
- Alerts
website: https://www.yr.no/en
---
