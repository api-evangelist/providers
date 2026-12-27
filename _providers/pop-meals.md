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
- group: other
  href: https://artifacts.apis.io/pop-meals/hosts/pop-meals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pop-meals-hosts.yml
- group: other
  href: https://artifacts.apis.io/pop-meals/vendors/pop-meals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pop-meals-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.popmeals.com.my/
- group: auth
  href: https://artifacts.apis.io/pop-meals/security/pop-meals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pop-meals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.popmeals.com.my/
- group: operate
  title: ''
  type: Support
  url: https://help.popmeals.com.my/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://order.popmeals.com.my/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dah-makan/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/popmeals
coverage:
  checked: '2026-12-23'
  detail: Pop Meals is a consumer food-delivery brand whose site (www.popmeals.com.my), JS-rendered ordering app (order.popmeals.com.my) and Freshdesk help center (help.popmeals.com.my) carry no developer, API or integration pages, and its GitHub org holds only forks of third-party libraries.
  evidence:
  - status: 200
    url: https://www.popmeals.com.my/
  - status: 200
    url: https://help.popmeals.com.my/support/solutions
  - status: 404
    url: https://www.popmeals.com.my/llms.txt
  - status: 200
    url: https://api.github.com/orgs/popmeals/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pop Meals is a Malaysian food-delivery and quick-service brand operated by Farm To Fork Sdn Bhd (1152259-X), serving affordable, locally trending meals for delivery, pickup and dine-in around Kuala Lumpur from a halal-certified central kitchen. The company describes using AI, data and automated cooking equipment in its logistics and kitchens, and sells through its own web ordering site and iOS, Android and Huawei apps. It publishes no public developer program, API documentation or machine-readable API contract.
image: https://www.popmeals.com.my/og/pop-share-mantou-rm1-v3.jpg
layout: provider
modified: '2026-12-23'
name: Pop Meals
nav: Providers
network: true
overview: 'Pop Meals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Restaurant, Malaysia, and Consumer.


  Pop Meals'' developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pop Meals Domain Security
  slug: pop-meals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pop-meals
tags:
- Company
- Food Delivery
- Restaurant
- Malaysia
- Consumer
- Y Combinator
website: https://www.popmeals.com.my/
---
