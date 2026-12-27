---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/swiggy/security/swiggy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiggy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.swiggy.com
- group: company
  title: ''
  type: Blog
  url: https://blog.swiggy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swiggy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swiggy.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/swiggy/terms/swiggy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swiggy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swiggy/privacy/swiggy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swiggy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swiggy/eligibility/swiggy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swiggy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swiggy/ai-preferences/swiggy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swiggy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swiggy/data-license/swiggy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swiggy-data-license.yml
created: '2026-07-17'
description: Swiggy is an Indian hyperlocal on-demand commerce and food-delivery platform founded in 2014 and headquartered in Bengaluru. Through a single consumer app it connects users with restaurant and merchant partners for food delivery, Swiggy Instamart (quick grocery and essentials commerce), Swiggy Genie (pick-up and drop errands), Swiggy Dineout (restaurant reservations and dining), and the Swiggy One membership program, operating across hundreds of cities in India with a large network of restaurant and delivery partners. Swiggy is a publicly listed company backed by Accel, Bessemer Venture Partners, Norwest Venture Partners and SoftBank Vision Fund. It exposes a login-gated merchant partner portal but does not publish a public developer API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swiggy.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.swiggy.com over HTTP.
  name: Swiggy MCP Server
  slug: swiggy
modified: '2026-07-21'
name: Swiggy
nav: Providers
network: true
overview: 'Swiggy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food Delivery, Quick Commerce, and Grocery Delivery.


  Swiggy''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiggy/swiggy-2026-10-11T193117.png
security:
- kind: domain-security
  name: Swiggy Domain Security
  slug: swiggy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swiggy
tags:
- Company
- Consumer
- Food Delivery
- Quick Commerce
- Grocery Delivery
- Logistics
- E-Commerce
- India
- Restaurant
website: http://www.swiggy.com
---
