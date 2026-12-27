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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to recipe search, ingredient lookup, and cooking guides as described in the provider's documentation.
  name: Recipes Daily API
  slug: recipes-daily-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/recipes-daily-com/llms/recipes-daily-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recipes-daily-com-llms.txt
- group: other
  href: https://artifacts.apis.io/recipes-daily-com/hosts/recipes-daily-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recipes-daily-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recipes-daily-com/vendors/recipes-daily-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recipes-daily-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://recipes-daily.com/guides
- group: auth
  href: https://artifacts.apis.io/recipes-daily-com/security/recipes-daily-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recipes-daily-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recipes-daily.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are served as JavaScript-rendered HTML, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://recipes-daily.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Recipes Daily is an online culinary platform offering a wide variety of weekly recipes across categories such as appetizers, breakfast, desserts, dinner, and vegetarian meals. The site provides detailed cooking instructions, ingredient lists, and preparation times, helping home cooks plan meals and discover new dishes. It also features meal planning tools, a free weekly meal plan subscription, and a blog with cooking guides and tips.
image: https://recipes-daily.com/branding/share-image.jpg
layout: provider
modified: '2026-11-22'
name: Recipes Daily
nav: Providers
network: true
overview: 'Recipes Daily is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Recipes, Cooking, Meal Planning, and Blog.


  Recipes Daily''s developer surface includes documentation and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recipes Daily Domain Security
  slug: recipes-daily-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recipes-daily-com
tags:
- Food
- Recipes
- Cooking
- Meal Planning
- Blog
website: https://recipes-daily.com/
---
