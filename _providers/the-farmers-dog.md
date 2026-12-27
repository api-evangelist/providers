---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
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
- group: company
  title: ''
  type: Blog
  url: https://www.thefarmersdog.com/p/blog
- group: company
  title: ''
  type: Website
  url: https://www.thefarmersdog.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/farmersdog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thefarmersdog.com/content/privacy
- group: auth
  href: https://artifacts.apis.io/the-farmers-dog/security/the-farmers-dog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-farmers-dog-domain-security.yml
- group: other
  href: https://artifacts.apis.io/the-farmers-dog/privacy/the-farmers-dog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-farmers-dog-privacy-policy.yml
created: '2026-07-17'
description: The Farmer's Dog is a direct-to-consumer pet health company that delivers fresh, human-grade dog food on a personalized subscription. Customers complete an online profile of their dog (breed, age, weight, activity, health goals) and the company formulates and ships pre-portioned meal plans on a recurring cadence. Founded in 2014 and headquartered in New York City, it is backed by Forerunner Ventures among others and has delivered over one billion meals nationwide. The business runs on a JavaScript/TypeScript stack with an internal "Core API" that powers ordering, subscription management, and its veterinarian program, but the company does not publish a public developer platform, API documentation, or client SDKs. This profile captures its public identity and domain-security posture; there is no public API surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-farmers-dog.png
layout: provider
modified: '2026-10-06'
name: The Farmer's Dog
nav: Providers
network: true
overview: 'The Farmer''s Dog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Pet Food, Subscription, and Direct to Consumer.


  The Farmer''s Dog''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.97
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-farmers-dog/the-farmers-dog-2026-10-11T193843.png
security:
- kind: domain-security
  name: The Farmer's Dog Domain Security
  slug: the-farmers-dog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-farmers-dog
tags:
- Company
- Consumer
- Pet Food
- Subscription
- Direct to Consumer
- E-Commerce
- Pets
website: https://www.thefarmersdog.com
---
