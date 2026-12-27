---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rebel-foods/security/rebel-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebel-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rebelfoods.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rebelfoods.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.rebelfoods.com/reach-out
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebelfoods.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rebelfoods.com/policy
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/rebel-foods-stock
- group: agent
  href: https://artifacts.apis.io/rebel-foods/llms/rebel-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebel-foods-llms.txt
- group: other
  href: https://artifacts.apis.io/rebel-foods/privacy/rebel-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rebel-foods-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Rebel Foods builds and runs its own Rebel Operating System for cloud-kitchen workflow and offers it to restaurant chains only through the Rebel Launcher partnership — there is no developer portal, no API reference and no api./developer./docs. subdomain that even resolves, and every /openapi.json, /swagger.json and /.well-known/ path on both www.rebelfoods.com and the EatSure consumer host returns 404.
  evidence:
  - status: 404
    url: https://www.rebelfoods.com/openapi.json
  - status: 404
    url: https://www.rebelfoods.com/.well-known/api-catalog
  - status: 404
    url: https://www.eatsure.com/.well-known/agent-card.json
  - status: <no dns>
    url: https://api.rebelfoods.com/
  - status: <no dns>
    url: https://developer.rebelfoods.com/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Rebel Foods is an Indian cloud-kitchen operator, headquartered in Mumbai, that describes itself as the world''s largest chain of internet restaurants. It runs a portfolio of delivery-first food brands — Faasos, Behrouz Biryani, Oven Story, Firangi Bake, The Good Bowl, Sweet Truth, Mandarin Oak, The Biryani Life and Lunch Box — out of a shared network of cloud kitchens, and consolidates them for consumers in the EatSure ordering app. Its internal technology platform, the Rebel Operating System, handles kitchen workflow, inventory, demand forecasting, order routing and logistics, and is offered to third-party restaurant chains through the Rebel Launcher partner programme. That platform is a commercial partnership, not a self-serve developer product: as of this profile Rebel Foods publishes no developer portal, no public API documentation, and no machine-readable API contract.'
image: https://www.rebelfoods.com/images/rebelicons/favicon.png
layout: provider
modified: '2026-08-26'
name: Rebel Foods
nav: Providers
network: true
overview: 'Rebel Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Restaurant, Cloud Kitchen, and Food Delivery.


  Rebel Foods'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rebel-foods/rebel-foods-2026-09-02T153026.png
security:
- kind: domain-security
  name: Rebel Foods Domain Security
  slug: rebel-foods-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rebel-foods
tags:
- Company
- Food and Beverage
- Restaurant
- Cloud Kitchen
- Food Delivery
- Consumer
- Logistics
- India
website: https://www.rebelfoods.com/
---
