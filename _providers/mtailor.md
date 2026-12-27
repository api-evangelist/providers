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
  href: https://artifacts.apis.io/mtailor/security/mtailor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtailor-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mtailor.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.mtailor.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mtailor.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.mtailor.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MTailor
created: '2026-07-17'
description: MTailor is a Y Combinator-backed custom-clothing company that measures your body with your phone's camera and manufactures made-to-order apparel on demand. Its mobile apps capture a short video or 360-degree turn and use machine-learning models to compute roughly 60 body measurements, which the company claims are about 20 percent more accurate than a professional tailor. MTailor produces custom shirts, polos, tees, pants, jeans, blazers and suits for men and jeans for women, each cut to the customer's unique measurement pattern. The business is a direct-to-consumer mobile app and e-commerce brand; as of this profile it publishes no public developer API, developer portal, OpenAPI definition, or first-party SDK. This APIs.json profile captures the company's identity and public web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mtailor.png
layout: provider
modified: '2026-10-06'
name: Mtailor
nav: Providers
network: true
overview: 'Mtailor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Custom Clothing, Apparel, E-Commerce, and Body Measurement.


  Mtailor''s developer surface includes engineering blog, getting-started guide, support, and 3 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.51
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mtailor/mtailor-2026-08-07T184421.png
security:
- kind: domain-security
  name: Mtailor Domain Security
  slug: mtailor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mtailor
tags:
- Company
- Custom Clothing
- Apparel
- E-Commerce
- Body Measurement
- Machine Learning
- Mobile App
- Made to Order
- Fashion Tech
- Direct to Consumer
website: https://www.mtailor.com/
---
