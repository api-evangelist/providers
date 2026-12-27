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
api_count: 1
apis:
- description: Provides product catalog, ordering info, and store locations for the kosher bakery.
  name: Zomickskosherbakery API
  slug: zomickskosherbakery-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/zomickskosherbakery/hosts/zomickskosherbakery-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zomickskosherbakery-hosts.yml
- group: other
  href: https://artifacts.apis.io/zomickskosherbakery/vendors/zomickskosherbakery-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zomickskosherbakery-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://zomickskosherbakery.com/blog/
- group: auth
  href: https://artifacts.apis.io/zomickskosherbakery/security/zomickskosherbakery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zomickskosherbakery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zomickskosherbakery.com
created: '2026-12-25'
description: Zomickskosherbakery is a kosher bakery based in the United States, offering a range of baked goods that comply with Jewish dietary laws. The company provides an API for accessing product catalogs, ordering information, and store locations, enabling developers to integrate kosher bakery services into their applications. This description reflects the company’s focus on quality, tradition, and modern e‑commerce integration, and is intended for use in API directories and developer portals.
image: https://zomickskosherbakery.com/wp-content/uploads/2023/02/honey-challah-11.jpg
layout: provider
modified: '2026-12-25'
name: Zomickskosherbakery
nav: Providers
network: true
overview: 'Zomickskosherbakery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bakery, Kosher, Bread, Recipes, and Challah.


  Zomickskosherbakery''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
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
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zomickskosherbakery Domain Security
  slug: zomickskosherbakery-domain-security
  summary_line: TLSv1.3
slug: zomickskosherbakery
tags:
- Bakery
- Kosher
- Bread
- Recipes
- Challah
- Brioche
- Cinnamon Rolls
website: https://zomickskosherbakery.com
---
