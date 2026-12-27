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
  href: https://artifacts.apis.io/caper/security/caper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.caper.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.caper.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CaperAi
created: '2026-07-17'
description: Caper (caper.ai) is a New York-founded computer-vision company that builds AI-powered smart shopping carts and cashierless checkout technology for grocery and retail. Its Caper Cart uses a set of onboard cameras and deep-learning object recognition, running on NVIDIA Jetson edge AI, to auto-detect items as shoppers add them and let customers skip the checkout line. Founded in 2016 (Y Combinator) by Lindon Gao and team, Caper was acquired by Instacart in 2021 for roughly $350M and now operates as part of the Instacart Enterprise Platform (Connected Stores), deployed with retailers including ALDI and Coles. Caper ships retail hardware and an internal edge/vision platform; it does not publish a public developer API, OpenAPI, SDKs, or a developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caper.png
layout: provider
modified: '2026-07-18'
name: Caper
nav: Providers
network: true
overview: 'Caper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Grocery, Computer Vision, and Smart Cart.


  Caper''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caper/caper-2026-07-25T204410.png
security:
- kind: domain-security
  name: Caper Domain Security
  slug: caper-domain-security
  summary_line: TLSv1.3 · HSTS
slug: caper
tags:
- Company
- Retail
- Grocery
- Computer Vision
- Smart Cart
- Cashierless Checkout
- Edge AI
- Instacart
website: https://www.caper.ai/
---
