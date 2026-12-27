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
- description: GraphQL endpoint providing schema for The Indus Valley services.
  name: The Indus Valley GraphQL API
  slug: the-indus-valley-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/theindusvalley/llms/theindusvalley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theindusvalley-llms.txt
- group: agent
  href: https://artifacts.apis.io/theindusvalley/well-known/theindusvalley-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theindusvalley-well-known.yml
- group: other
  href: https://artifacts.apis.io/theindusvalley/hosts/theindusvalley-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theindusvalley-hosts.yml
- group: other
  href: https://artifacts.apis.io/theindusvalley/vendors/theindusvalley-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theindusvalley-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.theindusvalley.in/account/login
- group: company
  title: ''
  type: Blog
  url: https://www.theindusvalley.in/blogs/blog
- group: auth
  href: https://artifacts.apis.io/theindusvalley/security/theindusvalley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theindusvalley-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theindusvalley.in
created: '2026-12-23'
description: The Indus Valley offers 100% healthy, toxin‑free cookware including cast iron, stainless steel pressure cookers, and tri‑ply sets. Focused on premium kitchen tools, the brand emphasizes safety, durability, and modern design, serving customers in India through its e‑commerce platform. Their product line also includes kitchen accessories such as knives, chopping boards, and steamers, all marketed as free from harmful chemicals.
layout: provider
modified: '2026-12-23'
name: The Indus Valley
nav: Providers
network: true
overview: 'The Indus Valley is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cookware, E-Commerce, Healthy, and India.


  The Indus Valley''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Indus Valley Domain Security
  slug: theindusvalley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theindusvalley
tags:
- Company
- Cookware
- E-Commerce
- Healthy
- India
website: https://theindusvalley.in
---
