---
access_model:
  confidence: medium
  label: Unknown — no API is offered
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - lifecycle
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RETIRED. A commercial computer-vision API that detected food items in a photograph and returned nutritional facts including calories and macronutrients. Endpoint and authentication details were issued
  name: Foodvisor Vision API (retired)
  slug: vision
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/foodvisor/plans/foodvisor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foodvisor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/foodvisor/rate-limits/foodvisor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foodvisor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foodvisor/finops/foodvisor-finops.yml
  title: ''
  type: FinOps
  url: finops/foodvisor-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.foodvisor.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Foodvisor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foodvisor
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foodvisor.io/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foodvisor.io/en/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.foodvisor.io/en/signup/
- group: auth
  href: https://artifacts.apis.io/foodvisor/security/foodvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodvisor-domain-security.yml
- group: design
  href: https://artifacts.apis.io/foodvisor/lifecycle/foodvisor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/foodvisor-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/foodvisor/llms/foodvisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foodvisor-llms.txt
coverage:
  checked: '2026-09-10'
  detail: 'Foodvisor retired its Vision API: the product page /en/vision/ now returns HTTP 404, the documentation host vision.foodvisor.io is NXDOMAIN from three resolvers, and the live marketing SPA''s router declares no /vision/, /api/ or /developers/ route at all — the company ships only the consumer app now.'
  evidence:
  - status: 404
    url: https://www.foodvisor.io/en/vision/
  - status: 0
    url: https://vision.foodvisor.io/docs/
  - status: 404
    url: https://api.foodvisor.io/openapi.json
  - status: 404
    url: https://www.foodvisor.io/.well-known/api-catalog
  - status: 404
    url: https://www.foodvisor.io/llms.txt
  reason: no-developer-program
  state: none
created: '2025-03-01'
description: 'Foodvisor is a French mobile nutrition platform whose app identifies food items from a photograph using computer vision and returns nutritional information — calories, macronutrients and portion estimates. Between 2023 and 2025 Foodvisor also sold that capability to developers as the Foodvisor Vision API, a commercial image-recognition and nutrition-analysis service documented at vision.foodvisor.io. That developer product has since been withdrawn: the Vision product page now returns HTTP 404, the documentation host no longer resolves in DNS, and the live site carries no API, developer or enterprise content. Foodvisor today publishes no machine-readable contract, no SDK, no MCP server and no /.well-known document, and operates as a consumer subscription app.'
finops:
- has_sources: true
  method: searched
  name: Foodvisor Finops
  primary_unit: ''
  service_category: ''
  slug: foodvisor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/foodvisor.png
layout: provider
modified: '2026-09-10'
name: Foodvisor
nav: Providers
network: true
overview: 'Foodvisor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Computer Vision, Food, Health, and Nutrition.


  Foodvisor''s developer surface includes signup flow and 11 more developer resources.'
plans:
- name: Foodvisor Plans Pricing
  plan_count: 0
  slug: foodvisor-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Foodvisor Rate Limits
  slug: foodvisor-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foodvisor/foodvisor-2026-06-20T181405.png
security:
- kind: domain-security
  name: Foodvisor Domain Security
  slug: foodvisor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foodvisor
tags:
- Artificial Intelligence
- Computer Vision
- Food
- Health
- Nutrition
- Mobile
website: https://www.foodvisor.io/
---
