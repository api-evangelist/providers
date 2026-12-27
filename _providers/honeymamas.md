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
- description: API for Honeymamas e-commerce platform
  name: Honeymamas API
  slug: honeymamas-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/honeymamas/llms/honeymamas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeymamas-llms.txt
- group: agent
  href: https://artifacts.apis.io/honeymamas/well-known/honeymamas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honeymamas-well-known.yml
- group: other
  href: https://artifacts.apis.io/honeymamas/hosts/honeymamas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeymamas-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeymamas/vendors/honeymamas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeymamas-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://honeymamas.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://www.blog.honeymamas.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/honeymamas/security/honeymamas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeymamas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honeymamas.com
created: '2026-12-03'
description: Honey Mama’s offers refrigerated truffle bars and other indulgent, organic, superfood‑infused snacks. Founded by Christy Goldsby, the brand emphasizes clean‑label ingredients, free from refined sugar, dairy, gluten, and soy. Their products are sold online and in Whole Foods, featuring flavors like Chocolate Cake, Peanut Butter Cup, and Girl Scout Thin Mints, aiming to combine health and pleasure for wellness‑focused consumers.
image: http://honeymamas.com/cdn/shop/files/Web-thumbnail.jpg?v=1726168449
layout: provider
modified: '2026-12-03'
name: Honey Mama’s
nav: Providers
network: true
overview: 'Honey Mama’s is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Snacks, Organic, and Health.


  Honey Mama’s'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 9.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honeymamas/honeymamas-2026-12-08T214949.png
security:
- kind: domain-security
  name: Honey Mama’s Domain Security
  slug: honeymamas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honeymamas
tags:
- Company
- Food
- Snacks
- Organic
- Health
website: https://honeymamas.com
---
