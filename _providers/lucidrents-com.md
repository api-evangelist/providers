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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page (no machine-readable spec found).
  name: Lucid Rents API
  slug: lucid-rents-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lucidrents-com/llms/lucidrents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucidrents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lucidrents-com/hosts/lucidrents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucidrents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucidrents-com/vendors/lucidrents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucidrents-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lucidrents.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lucidrents.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://lucidrents.com/nyc/news
- group: auth
  href: https://artifacts.apis.io/lucidrents-com/security/lucidrents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidrents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucidrents.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lucidrents.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://lucidrents.com/nyc/building-rankings
- group: docs
  title: ''
  type: APIReference
  url: https://lucidrents.com/nyc/landlords
coverage:
  checked: '2026-11-17'
  detail: API reference page returns HTML with no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract.
  evidence:
  - status: 404
    url: https://lucidrents.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lucid Rents is a free apartment transparency platform that aggregates public records, violations, complaints, crime data, rent stabilization information, and tenant reviews for New York City buildings. It provides tools such as rent affordability calculators, building comparisons, and tenant rights guides to help renters make informed decisions before signing a lease. The service covers over 950,000 NYC buildings across all five boroughs, updating data daily from official city sources.
image: https://lucidrents.com/opengraph-image?676b2749ca0a583c
layout: provider
modified: '2026-11-17'
name: Lucid Rents
nav: Providers
network: true
overview: 'Lucid Rents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Data Platform, NYC, Transparency, and Rentals.


  Lucid Rents'' developer surface includes documentation, getting-started guide, API reference, and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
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
security:
- kind: domain-security
  name: Lucid Rents Domain Security
  slug: lucidrents-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lucidrents-com
tags:
- Real Estate
- Data Platform
- NYC
- Transparency
- Rentals
website: https://lucidrents.com/
---
