---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: National Agricultural Library Agentic Access
  operation_count: 9
  slug: national-agricultural-library-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: declared
  description: endpoints to retrieve nutrient data
  name: National Agricultural Library FDC API
  slug: national-agricultural-library-fdc-api
artifact_total: 10
collections:
- collection_type: open
  name: Food Data Central FDC API
  slug: open-national-agricultural-library-fdc-api
- collection_type: open
  name: Food Data Central API
  slug: open-national-agricultural-library
common:
- group: commercial
  href: https://artifacts.apis.io/national-agricultural-library/plans/national-agricultural-library-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-agricultural-library-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-agricultural-library/rate-limits/national-agricultural-library-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-agricultural-library-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-agricultural-library/finops/national-agricultural-library-finops.yml
  title: ''
  type: FinOps
  url: finops/national-agricultural-library-finops.yml
- group: agent
  href: https://artifacts.apis.io/national-agricultural-library/agentic-access/national-agricultural-library-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-agricultural-library-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-agricultural-library/security/national-agricultural-library-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-agricultural-library-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/national-agricultural-library/authentication/national-agricultural-library-authentication.yml
  title: ''
  type: Authentication
  url: authentication/national-agricultural-library-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-agricultural-library
- group: company
  title: ''
  type: Website
  url: https://www.nal.usda.gov/
- group: start
  title: ''
  type: Portal
  url: https://fdc.nal.usda.gov/
created: '2024-11-21'
description: The USDA National Agricultural Library houses one of the world's largest collections devoted to agriculture and its related sciences, and operates FoodData Central, an integrated data system providing nutrient profiles for foods.
finops:
- has_sources: false
  method: generated
  name: National Agricultural Library Finops
  primary_unit: request
  service_category: API
  slug: national-agricultural-library-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-agricultural-library.png
layout: provider
modified: '2026-05-19'
name: National Agricultural Library
nav: Providers
network: true
overview: 'National Agricultural Library publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: FDC API. Tagged areas include Agriculture, Federal Government, Library, Food, and Nutrition.


  The National Agricultural Library catalog on APIs.io includes 1 Spectral governance ruleset.


  National Agricultural Library''s developer surface includes authentication, developer portal, and 7 more developer resources.'
plans:
- name: National Agricultural Library Plans Pricing
  plan_count: 3
  slug: national-agricultural-library-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: National Agricultural Library Rate Limits
  slug: national-agricultural-library-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: National Agricultural Library API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: national-agricultural-library-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 18.4
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 53.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/national-agricultural-library/national-agricultural-library-2026-06-20T185959.png
security:
- kind: authentication
  name: National Agricultural Library Authentication
  slug: national-agricultural-library-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: National Agricultural Library Domain Security
  slug: national-agricultural-library-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: national-agricultural-library
tags:
- Agriculture
- Federal Government
- Library
- Food
- Nutrition
website: https://www.nal.usda.gov/
---
