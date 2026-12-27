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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Kidfresh providing access to data via queries.
  name: Kidfresh GraphQL API
  slug: kidfresh-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kidfresh/llms/kidfresh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kidfresh-llms.txt
- group: agent
  href: https://artifacts.apis.io/kidfresh/well-known/kidfresh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kidfresh-well-known.yml
- group: other
  href: https://artifacts.apis.io/kidfresh/hosts/kidfresh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kidfresh-hosts.yml
- group: other
  href: https://artifacts.apis.io/kidfresh/vendors/kidfresh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kidfresh-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://kidfresh.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/kidfresh/security/kidfresh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kidfresh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kidfresh.com/
- group: company
  title: ''
  type: AboutUs
  url: https://kidfresh.com/pages/about-us
- group: operate
  title: ''
  type: Contact
  url: https://kidfresh.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kidfresh.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kidfresh.com/pages/terms-of-service
- group: operate
  title: ''
  type: FAQ
  url: https://kidfresh.com/pages/faq
created: '2026-12-05'
description: Kidfresh provides frozen, kid‑friendly meals that hide vegetables in tasty dishes, aiming to make nutritious eating easy for families. Their mission is to help parents win more meals by offering wholesome, convenient options that appeal to children while delivering balanced nutrition. The company operates an online store where customers can browse meals, learn about the brand, and access policies and contact information.
image: http://kidfresh.com/cdn/shop/files/WEB-PREVIEW-KF.png?v=1791830493
layout: provider
modified: '2026-12-05'
name: Kidfresh
nav: Providers
network: true
overview: 'Kidfresh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Meals, Kids, Frozen Food, and Nutrition.


  Kidfresh''s developer surface includes FAQ and 11 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/kidfresh/kidfresh-2026-12-08T222738.png
security:
- kind: domain-security
  name: Kidfresh Domain Security
  slug: kidfresh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kidfresh
tags:
- Food
- Meals
- Kids
- Frozen Food
- Nutrition
website: https://kidfresh.com/
---
