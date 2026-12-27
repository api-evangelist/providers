---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/customink-api/security/customink-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/customink-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/customink-api/security/customink-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customink-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.customink.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/customink
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/customink
- group: docs
  title: ''
  type: Documentation
  url: https://www.customink.com/help_center
- group: company
  title: ''
  type: Partners
  url: https://www.customink.com/about/partners
- group: commercial
  title: ''
  type: Pricing
  url: https://www.customink.com/help_center/get-a-price-quote
- group: company
  title: ''
  type: Blog
  url: https://technology.customink.com/
created: '2026-07-11'
description: Custom Ink is a direct-to-consumer custom apparel and promotional products company that lets groups design and order custom t-shirts, hoodies, hats, drinkware, bags, and other branded merchandise through an online Design Lab, instant price quotes, and full-service order fulfillment. As of the review date Custom Ink does not publish a public or partner developer API - there is no documented, self-serve programmatic surface for products, designs, quotes, or orders. An internal API host (api.customink.com) backs Custom Ink's own web and mobile storefront but is private and undocumented, secured behind AWS API Gateway and Cognito. Partnerships are handled as commercial/business relationships rather than technical developer integrations. This entry is a gated stub - the logical APIs below are honestly MODELED from Custom Ink's public product surface, not sourced from published API documentation, and no endpoints are fabricated as if real.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/customink-api.png
layout: provider
modified: '2026-07-25'
name: Custom Ink
nav: Providers
network: true
overview: 'Custom Ink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Custom Apparel, T-Shirts, Print on Demand, Promotional Products, and E-Commerce.


  Custom Ink''s developer surface includes documentation, pricing, engineering blog, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/customink-api/customink-api-2026-07-25T211011.png
security:
- kind: domain-security
  name: Custom Ink Domain Security
  slug: customink-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Custom Ink Vulnerability Disclosure
  slug: customink-api-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: customink-api
tags:
- Custom Apparel
- T-Shirts
- Print on Demand
- Promotional Products
- E-Commerce
- Design
website: https://www.customink.com/
---
