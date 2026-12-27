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
    agentic_commerce: platform
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Gozney product data and support resources.
  name: Gozney API
  slug: gozney-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gozney/llms/gozney-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gozney-llms.txt
- group: agent
  href: https://artifacts.apis.io/gozney/well-known/gozney-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gozney-well-known.yml
- group: other
  href: https://artifacts.apis.io/gozney/hosts/gozney-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gozney-hosts.yml
- group: other
  href: https://artifacts.apis.io/gozney/vendors/gozney-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gozney-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gozney.com/pages/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.gozney.com/pages/register-your-oven
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gozney.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gozney.com/blogs/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gozney.com/collections/pizza-oven-accessories?sort_by=created-descending
- group: auth
  href: https://artifacts.apis.io/gozney/security/gozney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gozney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gozney.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gozney.com/pages/about-us
- group: operate
  title: ''
  type: Support
  url: https://help.gozney.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gozney.com/blogs/academy
created: '2026-12-02'
description: Gozney designs and manufactures premium outdoor pizza ovens and accessories. Founded by Tom Gozney, the company blends traditional craftsmanship with modern technology to create wood‑fired and gas‑fired ovens for home chefs and professionals. Their products include the Dome XL, Arc XL, and a range of accessories, supported by a global dealer network and extensive online resources such as recipes, tutorials, and a support centre.
image: http://www.gozney.com/cdn/shop/files/Ben_Matthews_-_Dome_XL_Gen_2_-_April_2026_-_Large_6a3be8f0-4526-4aca-8426-04d3e987ea40.jpg?v=1791312396
layout: provider
modified: '2026-12-02'
name: Gozney
nav: Providers
network: true
overview: 'Gozney is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pizza Ovens, Outdoor Cooking, and Home Cooking.


  Gozney''s developer surface includes signup flow, getting-started guide, documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gozney/gozney-2026-12-08T213024.png
security:
- kind: domain-security
  name: Gozney Domain Security
  slug: gozney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gozney
tags:
- Pizza Ovens
- Outdoor Cooking
- Home Cooking
website: https://www.gozney.com/
---
