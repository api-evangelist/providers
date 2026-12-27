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
- description: GraphQL API for Murphy's Naturals product data and store information.
  name: Murphys Naturals GraphQL API
  slug: murphys-naturals-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/murphysnaturals/llms/murphysnaturals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/murphysnaturals-llms.txt
- group: agent
  href: https://artifacts.apis.io/murphysnaturals/well-known/murphysnaturals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/murphysnaturals-well-known.yml
- group: other
  href: https://artifacts.apis.io/murphysnaturals/hosts/murphysnaturals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/murphysnaturals-hosts.yml
- group: other
  href: https://artifacts.apis.io/murphysnaturals/vendors/murphysnaturals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/murphysnaturals-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.murphysnaturals.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/murphysnaturals/security/murphysnaturals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murphysnaturals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.murphysnaturals.com
created: '2026-12-16'
description: Murphy's Naturals creates natural mosquito repellents and other outdoor protection products. The company is a Certified B Corp and a 1% For the Planet member, supporting community initiatives, clean water projects, and refugee employment. It emphasizes doing others good (people, planet, profit) and operates from Raleigh, North Carolina, with a mission to help people enjoy the outdoors while protecting the environment.
image: http://www.murphysnaturals.com/cdn/shop/files/OPT_2_DESKTOP_ecd66df4-6921-406d-86a0-510b9234e53c.png?crop=center&height=1200&v=1773848604&width=1200
layout: provider
modified: '2026-12-16'
name: Murphysnaturals
nav: Providers
network: true
overview: Murphysnaturals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Natural Products, Mosquito Repellent, Skincare, Health, and Consumer Goods.
random_paper: 26
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Murphysnaturals Domain Security
  slug: murphysnaturals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: murphysnaturals
tags:
- Natural Products
- Mosquito Repellent
- Skincare
- Health
- Consumer Goods
website: https://www.murphysnaturals.com
---
