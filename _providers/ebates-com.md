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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cash‑back rewards API documented on Rakuten help site
  name: Ebates API
  slug: ebates-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ebates-com/well-known/ebates-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ebates-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ebates-com/hosts/ebates-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ebates-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ebates-com/vendors/ebates-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ebates-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rakuten.com/help/article/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.rakuten.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rakuten.com/help/article/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.rakuten.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.rakuten.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ebates.com/hc/en-us/categories/26577570486803-Getting-Started-with-Rakuten
- group: docs
  title: ''
  type: Documentation
  url: https://help.ebates.com/
- group: auth
  href: https://artifacts.apis.io/ebates-com/security/ebates-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebates-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rakuten.com
coverage:
  checked: '2026-12-15'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec was found despite probing API hosts.
  evidence:
  - status: 404
    url: https://api.ebates.com/openapi.json
  - status: 200
    url: https://help.ebates.com/hc/en-us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Ebates, now part of Rakuten, is a cash‑back and shopping rewards platform that partners with thousands of online retailers. Users earn rebates on purchases and can redeem them via the Rakuten website or mobile app. The service, originally launched as Ebates in 1998, was acquired by Rakuten in 2014 and rebranded, continuing to offer coupons, promo codes, and cash‑back incentives worldwide.
image: https://static.rakuten.com/img/media/46314/evergreen.jpg
layout: provider
modified: '2026-12-15'
name: Ebates
nav: Providers
network: true
overview: 'Ebates is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cashback and Rewards.


  Ebates'' developer surface includes support, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ebates Domain Security
  slug: ebates-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ebates-com
tags:
- Cashback
- Rewards
website: https://www.rakuten.com
---
