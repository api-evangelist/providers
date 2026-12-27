---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sinay Agentic Access
  operation_count: 14
  slug: sinay-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.sinay.ai/ports-vessels/api/v1
  baseurl_source: declared
  description: Per-voyage CO2 emission computation using vessel-model and GLEC tradelane methods.
  name: Sinay CO2 Emission API
  slug: sinay-co2-emission-api
- baseURL: https://api.sinay.ai/ports-vessels/api/v1
  baseurl_source: declared
  description: Estimated time of arrival prediction for a vessel to a destination port.
  name: Sinay ETA API
  slug: sinay-eta-api
- baseURL: https://api.sinay.ai/ports-vessels/api/v1
  baseurl_source: declared
  description: Meteorological and oceanographic conditions for an area and time.
  name: Sinay Metocean API
  slug: sinay-metocean-api
- baseURL: https://api.sinay.ai/ports-vessels/api/v1
  baseurl_source: declared
  description: Aggregated live port congestion data.
  name: Sinay Port Congestion API
  slug: sinay-port-congestion-api
- baseURL: https://api.sinay.ai/ports-vessels/api/v1
  baseurl_source: declared
  description: Vessel and port lookup from combined satellite and terrestrial AIS.
  name: Sinay Ports and Vessels API
  slug: sinay-ports-and-vessels-api
- baseURL: https://api.sinay.ai/ports-vessels/api/v1
  baseurl_source: declared
  description: Monthly API usage and credit-consumption reporting.
  name: Sinay Usage API
  slug: sinay-usage-api
artifact_total: 20
collections:
- collection_type: open
  name: Sinay Maritime APIs CO2 Emission API
  slug: open-sinay-co2-emission-api
- collection_type: open
  name: Sinay Maritime APIs CO2 Emission ETA API
  slug: open-sinay-eta-api
- collection_type: open
  name: Sinay Maritime APIs CO2 Emission Metocean API
  slug: open-sinay-metocean-api
- collection_type: open
  name: Sinay Maritime APIs CO2 Emission Port Congestion API
  slug: open-sinay-port-congestion-api
- collection_type: open
  name: Sinay Maritime APIs CO2 Emission Ports and Vessels API
  slug: open-sinay-ports-and-vessels-api
- collection_type: open
  name: Sinay Maritime APIs CO2 Emission Usage API
  slug: open-sinay-usage-api
- collection_type: open
  name: Sinay Maritime APIs
  slug: open-sinay
common:
- group: company
  title: ''
  type: Blog
  url: https://sinay.ai/en/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://sinay.ai/en/feed/
- group: other
  href: https://artifacts.apis.io/sinay/capabilities/sinay-capability-edges.yml
  title: Sinay Business Capability Map
  type: CapabilityMap
  url: capabilities/sinay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sinay/agentic-access/sinay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sinay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sinay/security/sinay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sinay/authentication/sinay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sinay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sinay.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.sinay.ai/sinay-apis
- group: start
  title: ''
  type: SignUp
  url: https://developers.sinay.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sinay
- group: commercial
  href: https://artifacts.apis.io/sinay/plans/sinay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sinay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sinay/rate-limits/sinay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sinay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sinay/finops/sinay-finops.yml
  title: ''
  type: FinOps
  url: finops/sinay-finops.yml
created: '2026-07-12'
description: Sinay is a maritime data and analytics company whose Developers Platform exposes a marketplace of REST APIs for the shipping and ocean-tech industry - vessel and port lookup from combined satellite and terrestrial AIS, metocean (weather and ocean) conditions, per-voyage CO2 emissions modeled on the GLEC Framework, ETA prediction, live port congestion, sailing schedules, and underwater noise. Every API is called over HTTPS at api.sinay.ai, authenticated with a single API_KEY header, and metered as monthly API units / credits with a free developer key to start.
finops:
- has_sources: true
  method: generated
  name: Sinay Finops
  primary_unit: ''
  service_category: Maritime Data and Analytics
  slug: sinay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sinay.png
layout: provider
modified: '2026-10-06'
name: Sinay
nav: Providers
network: true
overview: 'Sinay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CO2 Emission API, ETA API, Metocean API, and 3 more. Tagged areas include Vessel Tracking, AIS, Maritime, Maritime Data, and Weather.


  The Sinay catalog on APIs.io includes 1 Spectral governance ruleset.


  Sinay''s developer surface includes engineering blog, authentication, documentation, signup flow, and 9 more developer resources.'
plans:
- name: Sinay Plans Pricing
  plan_count: 4
  slug: sinay-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Sinay Rate Limits
  slug: sinay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Sinay API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: sinay-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sinay/sinay-2026-09-02T155607.png
security:
- kind: authentication
  name: Sinay Authentication
  slug: sinay-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sinay Domain Security
  slug: sinay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: sinay
tags:
- Vessel Tracking
- AIS
- Maritime
- Maritime Data
- Weather
- CO2 Emissions
- Port Congestion
- Ship Tracking
- ETA
- Ocean Data
website: https://sinay.ai
---
