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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ShopPad provides API documentation for its suite of Shopify apps and services. The docs are hosted at docs.shoppad.com and list guides for each app. No machine‑readable contract (OpenAPI, GraphQL, Asy
  name: ShopPad API
  slug: shoppad-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/shoppad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/shoppad/llms/shoppad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoppad-llms.txt
- group: other
  href: https://artifacts.apis.io/shoppad/hosts/shoppad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shoppad-hosts.yml
- group: other
  href: https://artifacts.apis.io/shoppad/vendors/shoppad-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shoppad-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shoppad.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shoppad.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.shoppad.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shoppad.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.theshoppad.com/
- group: auth
  href: https://artifacts.apis.io/shoppad/security/shoppad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoppad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shoppad.com/
created: '2026-12-21'
description: ShopPad provides a suite of Shopify apps and services that help e‑commerce merchants grow their businesses. Since 2012 the company has supported over 100,000 merchants worldwide with solutions such as Infinite Options for product customization, Uploadery for file uploads, Tracktor for order tracking, and Page Studio for building custom pages. The platform also integrates AI assistants via Yedric and workflow automation through MESA, offering tools that streamline store management and enhance the shopping experience.
image: https://www.shoppad.com/assets/images/fb-featured.jpg
layout: provider
modified: '2026-12-21'
name: ShopPad
nav: Providers
network: true
overview: 'ShopPad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, E-Commerce, Application, Product Options, and Order Tracking.


  ShopPad''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShopPad Domain Security
  slug: shoppad-domain-security
  summary_line: TLSv1.3 · HSTS
slug: shoppad
tags:
- Shopify
- E-Commerce
- Application
- Product Options
- Order Tracking
- Abandoned cart
- Currency Conversion
website: https://www.shoppad.com/
---
