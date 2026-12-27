---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cake/plans/cake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cake-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cake/rate-limits/cake-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cake-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cake/security/cake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cake-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cake/llms/cake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cake-llms.txt
- group: company
  title: ''
  type: Website
  url: https://ridecake.com/en-US
- group: operate
  title: ''
  type: Support
  url: https://ridecake.com/en-US/service-support
- group: company
  title: ''
  type: Blog
  url: https://ridecake.com/en-US/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ridecake.com/en-US/terms-for-purchasing-of-cake-products
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridecake.com/en-US/privacy-policy
- group: other
  href: https://artifacts.apis.io/cake/privacy/cake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cake-privacy-policy.yml
coverage:
  checked: '2026-08-10'
  detail: CAKE names a "CAKE API" for pulling vehicle data and controls into third-party fleet software on its own :work/food-delivery pages, but ships no developer portal, reference or spec — api.ridecake.com, developer.ridecake.com and docs.ridecake.com are all NXDOMAIN, app.ridecake.com resolves to AWS but refuses connections, and the only stated route to the API is the general contact-us form.
  evidence:
  - status: 200
    url: https://ridecake.com/en-US/food-delivery
  - status: 200
    url: https://ridecake.com/en-US/contact-us
  - status: 500
    url: https://ridecake.com/openapi.json
  - status: 404
    url: https://ridecake.com/.well-known/api-catalog
  - status: 404
    url: https://ridecake.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Cake (stylized CAKE) is a Stockholm, Sweden based maker of premium, lightweight, high-performance electric motorcycles and mopeds, built around a mission to accelerate the shift to a zero-emission society by combining excitement with responsibility. Its clean-mobility lineup spans commuter models (Makka, Osa), off-road bikes (Kalk, Bukk) and work-focused utility variants. Founded by Stefan Ytterborn and backed by Creandum, CAKE filed for bankruptcy in early 2024 and its brand and IP were acquired by Norway's Brages Holding AS, which relaunched the company. Cake sells direct to consumers and through dealers at ridecake.com. Its bikes ship with the CAKE Connect module, and CAKE markets a "CAKE API" on its own :work and delivery pages that lets fleet owners pull vehicle data, telemetry and controls into their own fleet software — but that API has no public developer portal, no reference and no machine-readable specification; access runs through the contact and partner forms.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cake.png
layout: provider
modified: '2026-08-10'
name: Cake
nav: Providers
network: true
overview: 'Cake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Electric Vehicles, Mobility, and Motorcycles.


  Cake''s developer surface includes support, engineering blog, and 8 more developer resources.'
plans:
- name: Cake Plans Pricing
  plan_count: 0
  slug: cake-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Cake Rate Limits
  slug: cake-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 11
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
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cake/cake-2026-07-25T204220.png
security:
- kind: domain-security
  name: Cake Domain Security
  slug: cake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cake
tags:
- Company
- Climate
- Electric Vehicles
- Mobility
- Motorcycles
- Transportation
- Sustainability
- E-Commerce
website: https://ridecake.com/en-US
---
