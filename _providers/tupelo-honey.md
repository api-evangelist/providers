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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tupelo-honey/well-known/tupelo-honey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tupelo-honey-well-known.yml
- group: other
  href: https://artifacts.apis.io/tupelo-honey/hosts/tupelo-honey-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tupelo-honey-hosts.yml
- group: other
  href: https://artifacts.apis.io/tupelo-honey/vendors/tupelo-honey-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tupelo-honey-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tupelo-honey/security/tupelo-honey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tupelo-honey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tupelohoneycafe.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tupelohoneycafe.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tupelohoneycafe.com/news/
- group: company
  title: ''
  type: Blog
  url: https://tupelohoneycafe.com/recipes/
- group: operate
  title: ''
  type: Support
  url: https://tupelohoneycafe.com/contact/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.tupelohoneycafe.com/mcp
  - status: 403
    url: https://orders.tupelohoneycafe.com/mcp
  - status: 200
    url: https://tupelohoneycafe.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tupelo Honey (legally TUPELO HONEY HOSPITALITY CORPORATION, headquartered in Asheville, North Carolina) is a Southern restaurant group operating under the brand Tupelo Honey Southern Kitchen & Bar. Founded in 2000 as one of Asheville's first scratch-made, farm-to-table restaurants, the company serves Carolina-mountain and Appalachian-inspired Southern comfort food across multiple U.S. locations, and runs catering, gift-card and merch retail, its Honeycomb Club loyalty program, and online pickup and delivery ordering through orders.tupelohoneycafe.com.
image: https://tupelohoneycafe.com/wp-content/themes/tupelo-honey/img/layout/nav/main-logo.svg
layout: provider
modified: '2026-12-25'
name: Tupelo Honey
nav: Providers
network: true
overview: 'Tupelo Honey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Southern Food, Hospitality, and Catering.


  Tupelo Honey''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tupelo Honey Domain Security
  slug: tupelo-honey-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tupelo-honey
tags:
- Company
- Restaurant
- Southern Food
- Hospitality
- Catering
- Food and Beverage
- Loyalty Program
website: https://tupelohoneycafe.com
---
