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
- group: operate
  href: https://artifacts.apis.io/targetspot/rate-limits/targetspot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/targetspot-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://targetspot.com
- group: start
  title: ''
  type: Portal
  url: https://passport.targetspot.com/
- group: start
  title: ''
  type: Login
  url: https://passport.targetspot.com/
- group: company
  title: ''
  type: Blog
  url: https://www.targetspot.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.targetspot.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.targetspot.com/privacy-policy/
- group: other
  title: ''
  type: Products
  url: https://www.targetspot.com/products/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.targetspot.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/targetspot
- group: auth
  href: https://artifacts.apis.io/targetspot/security/targetspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/targetspot-domain-security.yml
- group: build
  href: https://artifacts.apis.io/targetspot/packages/targetspot-packages.yml
  title: ''
  type: Packages
  url: packages/targetspot-packages.yml
- group: commercial
  href: https://artifacts.apis.io/targetspot/plans/targetspot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/targetspot-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/targetspot/llms/targetspot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/targetspot-llms.txt
- group: other
  href: https://artifacts.apis.io/targetspot/privacy/targetspot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/targetspot-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Targetspot markets a Passport reporting API on its product page but publishes no reference for it anywhere — the only route to the contract is a tenant login at passport.targetspot.com, whose server answers 200 with the same JavaScript app shell for every path including ones that cannot exist, while the API host api.targetspot.com resolves in DNS and then refuses TCP on 80 and 443.
  evidence:
  - status: 200
    url: https://www.targetspot.com/passport/
  - status: 200
    url: https://passport.targetspot.com/openapi.json
  - status: 404
    url: https://www.targetspot.com/.well-known/api-catalog
  - status: 0
    url: https://api.targetspot.com/
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Targetspot is a global digital-audio advertising (AdTech) company founded in 2007 and headquartered in New York, connecting brands with audiences across podcasts, online radio, streaming, in-video audio, mobile gaming, and in-home/out-of-home audio. Its Passport product is a self-serve ad-serving platform for publishers and advertisers, with granular reporting data made available via a partner API, and Targetplay extends audio advertising into gaming and in-app inventory. Targetspot is now part of the Azerion platform. This profile originated as a Union Square Ventures portfolio lead and has been enriched from public web probes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/targetspot.png
layout: provider
modified: '2026-08-12'
name: Targetspot
nav: Providers
network: true
overview: 'Targetspot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Digital Audio, and Ad Serving.


  Targetspot''s developer surface includes developer portal, engineering blog, support, and 12 more developer resources.'
plans:
- name: Targetspot Plans Pricing
  plan_count: 0
  slug: targetspot-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Targetspot Rate Limits
  slug: targetspot-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/targetspot/targetspot-2026-09-02T162542.png
security:
- kind: domain-security
  name: Targetspot Domain Security
  slug: targetspot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: targetspot
tags:
- Company
- Advertising
- AdTech
- Digital Audio
- Ad Serving
- Podcast Advertising
- Publishers
- Advertisers
website: https://targetspot.com
---
