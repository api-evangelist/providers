---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for programmatically accessing AlphaGeo climate risk scoring data for global locations and portfolios. Location-Level Data APIs (Scores/CRRI, Physical Risk, Resilience-adjusted Risk, G
  name: AlphaGeo Data API
  slug: alphageo-data-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/alphageo/plans/alphageo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphageo-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/alphageo/security/alphageo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alphageo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://alphageo.ai/security/
- group: auth
  title: ''
  type: Security
  url: https://alphageo.ai/security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alphageo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alphageo.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alphageo.ai/for-developers/alphageo-data-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alphageo.ai/client-onboarding-guide
- group: company
  title: ''
  type: Blog
  url: https://alphageo.ai/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.alphageo.ai/pricing/pricing-guide
- group: start
  title: ''
  type: SignUp
  url: https://app.alphageo.ai/trial_setup
- group: start
  title: ''
  type: Login
  url: https://app.alphageo.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@alphageo.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alphageo.ai/service-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alphageo-info.com/privacy
- group: company
  title: ''
  type: Website
  url: https://alphageo.ai/
- group: auth
  href: https://artifacts.apis.io/alphageo/authentication/alphageo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphageo-authentication.yml
- group: operate
  href: https://artifacts.apis.io/alphageo/rate-limits/alphageo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alphageo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/alphageo/errors/alphageo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alphageo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alphageo/conventions/alphageo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphageo-conventions.yml
- group: design
  href: https://artifacts.apis.io/alphageo/lifecycle/alphageo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alphageo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alphageo/data-model/alphageo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alphageo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/alphageo/mcp/alphageo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alphageo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alphageo/llms/alphageo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphageo-llms.txt
- group: auth
  href: https://artifacts.apis.io/alphageo/security/alphageo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphageo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/alphageo/terms/alphageo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphageo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphageo/privacy/alphageo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphageo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alphageo/compliance/alphageo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alphageo-compliance.yml
- group: other
  href: https://artifacts.apis.io/alphageo/eligibility/alphageo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alphageo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alphageo/data-license/alphageo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alphageo-data-license.yml
created: '2026-07-17'
description: AlphaGeo is an AI-powered geospatial predictive analytics company that quantifies climate risk and adaptation for real assets to guide resilient, future-proof investing. Its enterprise SaaS platform (AlphaGeo Explorer) and public REST Data API deliver location-level and portfolio-level climate risk scores, resilience-adjusted risk, physical hazard layers (heat stress, inland and coastal flooding, hurricanes, drought, wildfire), and financial impact metrics across CMIP6 emission scenarios (SSP245, SSP370, SSP585) and time horizons (2025, 2035, 2050, 2100). The Data API returns per-location scores by address, coordinates, or uploaded asset ID, and portfolio aggregates across an institution's assets. Backed by DCVC, AlphaGeo also ships a Snowflake Native App and an agentic AI co-pilot, "Darwin."
finops:
- has_sources: true
  method: derived
  name: Alphageo Finops
  primary_unit: ''
  service_category: ''
  slug: alphageo-finops
  template: true
image: https://app.alphageo.ai/assets/img/svg/alphaGeo-logo.svg
layout: provider
modified: '2026-07-17'
name: Alphageo
nav: Providers
network: true
overview: 'Alphageo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Climate Risk, Geospatial, and Analytics.


  Alphageo''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: Alphageo Plans Pricing
  plan_count: 2
  slug: alphageo-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 6
  name: Alphageo Rate Limits
  slug: alphageo-rate-limits
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 36.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.47
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 37.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alphageo/alphageo-2026-07-25T195759.png
security:
- kind: authentication
  name: Alphageo Authentication
  slug: alphageo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Alphageo Domain Security
  slug: alphageo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Alphageo Trust Center
  slug: alphageo-trust-center
  summary_line: SOC 2
slug: alphageo
tags:
- Company
- Climate
- Climate Risk
- Geospatial
- Analytics
- Risk Management
- Real Estate
- ESG
- Data
- Machine Learning
website: https://alphageo.ai/
---
