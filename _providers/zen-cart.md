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
- description: Zen Cart provides a RESTful API for managing store data, though no machine‑readable specification is published.
  name: Zen Cart API
  slug: zen-cart-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zen-cart/llms/zen-cart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zen-cart-llms.txt
- group: other
  href: https://artifacts.apis.io/zen-cart/hosts/zen-cart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zen-cart-hosts.yml
- group: other
  href: https://artifacts.apis.io/zen-cart/vendors/zen-cart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zen-cart-vendors.yml
- group: build
  href: https://artifacts.apis.io/zen-cart/packages/zen-cart-packages.yml
  title: ''
  type: SDKs
  url: packages/zen-cart-packages.yml
- group: build
  href: https://artifacts.apis.io/zen-cart/packages/zen-cart-packages.yml
  title: ''
  type: Packages
  url: packages/zen-cart-packages.yml
- group: auth
  href: https://artifacts.apis.io/zen-cart/security/zen-cart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zen-cart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zen-cart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zen-cart.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zen-cart.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zen-cart.com/user/first_steps/
- group: operate
  title: ''
  type: Support
  url: https://zen-cart.com/forums
- group: company
  title: ''
  type: Blog
  url: https://zen-cart.com/newsletter
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zencart
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zen-cart.com/privacy
- group: other
  href: https://artifacts.apis.io/zen-cart/privacy/zen-cart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zen-cart-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.zen-cart.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Zen Cart is an open‑source e‑commerce platform that enables merchants to build and manage online stores. It offers a flexible, modular architecture with a wide range of extensions, themes, and payment integrations, supporting both small businesses and larger enterprises. The community‑driven project provides extensive documentation, developer guides, and support forums, allowing developers to customize and extend functionality through plugins and custom code.
layout: provider
modified: '2026-10-27'
name: Zen Cart
nav: Providers
network: true
overview: 'Zen Cart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Open Source, PHP, Shopping Cart, and Community.


  Zen Cart''s developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/zen-cart/zen-cart-2026-11-03T150452.png
security:
- kind: domain-security
  name: Zen Cart Domain Security
  slug: zen-cart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zen-cart
tags:
- E-Commerce
- Open Source
- PHP
- Shopping Cart
- Community
- Platform
website: https://zen-cart.com/
---
