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
api_count: 1
apis:
- description: API reference for Recipe-Clipper providing endpoints for recipe management and AI integration.
  name: Recipe-Clipper API
  slug: recipe-clipper-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/recipe-clipper-com/plans/recipe-clipper-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recipe-clipper-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/recipe-clipper-com/llms/recipe-clipper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recipe-clipper-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recipe-clipper-com/well-known/recipe-clipper-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recipe-clipper-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/recipe-clipper-com/hosts/recipe-clipper-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recipe-clipper-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recipe-clipper-com/vendors/recipe-clipper-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recipe-clipper-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recipe-clipper.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.recipe-clipper.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recipe-clipper.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.recipe-clipper.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.recipe-clipper.com/news
- group: start
  title: ''
  type: Login
  url: https://www.recipe-clipper.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.recipe-clipper.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.recipe-clipper.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.recipe-clipper.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.recipe-clipper.com/blog/kitchen-renovation-digital-setup
- group: auth
  href: https://artifacts.apis.io/recipe-clipper-com/security/recipe-clipper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recipe-clipper-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recipe-clipper.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: error
    url: https://www.recipe-clipper.com/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Recipe-Clipper is a solo‑developer tool that lets home cooks save recipes from any website with a single click. It extracts clean ingredient and instruction cards, stores them in a personal cloud cookbook, and offers AI‑powered features like meal planning, scaling, and shopping‑list generation. Available as browser extensions for Chrome, Firefox, and Edge, it also provides an MCP server for AI assistants such as Claude and ChatGPT to access your collection. The service includes a free trial, transparent premium pricing, and no ads or tracking.
image: https://www.recipe-clipper.com/opengraph-image?bcba054548a60cdf
layout: provider
modified: '2026-11-22'
name: Recipe-Clipper
nav: Providers
network: true
overview: 'Recipe-Clipper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recipe, Cooking, Browser Extension, Artificial Intelligence, and Personal Cloud.


  Recipe-Clipper''s developer surface includes support, pricing, documentation, engineering blog, API reference, getting-started guide, and 11 more developer resources.'
plans:
- name: Recipe-Clipper Plans Pricing
  plan_count: 0
  slug: recipe-clipper-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recipe-Clipper Domain Security
  slug: recipe-clipper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recipe-clipper-com
tags:
- Recipe
- Cooking
- Browser Extension
- Artificial Intelligence
- Personal Cloud
website: https://recipe-clipper.com/
---
