---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: FeedShine provides a developer API for product feed generation, documented on the pricing page.
  name: FeedShine API
  slug: feedshine-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/feedshine-app/plans/feedshine-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedshine-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/feedshine-app/well-known/feedshine-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedshine-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedshine-app/hosts/feedshine-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedshine-app-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://feedshine.app/help
- group: commercial
  title: ''
  type: Pricing
  url: https://feedshine.app/pricing
- group: auth
  href: https://artifacts.apis.io/feedshine-app/security/feedshine-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedshine-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedshine.app/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.feedshine.app/openapi.json
  - status: 200
    url: https://feedshine.app/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FeedShine provides product feed generation for Shopify merchants, enabling automatic listing of products on Google Shopping, Meta, Microsoft, Pinterest, TikTok, Snapchat, Criteo, and AppLovin. Users can customize fields via an AI assistant, simplifying multi‑channel advertising and inventory management. The platform offers a web dashboard, API access, and documentation for developers to integrate feed creation into their workflows, aiming to boost sales and reduce manual effort for e‑commerce stores.
image: https://feedshine.app/og/default.jpg
layout: provider
modified: '2026-11-07'
name: FeedShine
nav: Providers
network: true
overview: 'FeedShine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Shopify, Product Feeds, Marketing, and Automation.


  FeedShine''s developer surface includes support, pricing, and 5 more developer resources.'
plans:
- name: FeedShine Plans Pricing
  plan_count: 4
  slug: feedshine-app-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FeedShine Domain Security
  slug: feedshine-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feedshine-app
tags:
- E-Commerce
- Shopify
- Product Feeds
- Marketing
- Automation
website: https://feedshine.app/
---
