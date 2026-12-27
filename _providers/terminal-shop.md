---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Terminal Agentic Access
  operation_count: 37
  slug: terminal-shop-agentic-access
  summary_line: 37 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Address API from Terminal — 2 operation(s) for address.
  name: Terminal Address API
  slug: terminal-shop-address-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The App API from Terminal — 2 operation(s) for app.
  name: Terminal App API
  slug: terminal-shop-app-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Card API from Terminal — 3 operation(s) for card.
  name: Terminal Card API
  slug: terminal-shop-card-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Cart API from Terminal — 5 operation(s) for cart.
  name: Terminal Cart API
  slug: terminal-shop-cart-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Email API from Terminal — 1 operation(s) for email.
  name: Terminal Email API
  slug: terminal-shop-email-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Order API from Terminal — 2 operation(s) for order.
  name: Terminal Order API
  slug: terminal-shop-order-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  conformant_ops: 2
  description: The Product API from Terminal — 2 operation(s) for product.
  name: Terminal Product API
  slug: terminal-shop-product-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Profile API from Terminal — 1 operation(s) for profile.
  name: Terminal Profile API
  slug: terminal-shop-profile-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Subscription API from Terminal — 2 operation(s) for subscription.
  name: Terminal Subscription API
  slug: terminal-shop-subscription-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The Token API from Terminal — 2 operation(s) for token.
  name: Terminal Token API
  slug: terminal-shop-token-api
- baseURL: https://api.terminal.shop
  baseurl_source: declared
  description: The View API from Terminal — 1 operation(s) for view.
  name: Terminal View API
  slug: terminal-shop-view-api
artifact_total: 30
collections:
- collection_type: open
  name: Terminal Shop Address API
  slug: open-terminal-shop-address-api
- collection_type: open
  name: Terminal Shop Address App API
  slug: open-terminal-shop-app-api
- collection_type: open
  name: Terminal Shop Address Card API
  slug: open-terminal-shop-card-api
- collection_type: open
  name: Terminal Shop Address Cart API
  slug: open-terminal-shop-cart-api
- collection_type: open
  name: Terminal Shop Address Email API
  slug: open-terminal-shop-email-api
- collection_type: open
  name: Terminal Shop Address Order API
  slug: open-terminal-shop-order-api
- collection_type: open
  name: Terminal Shop Address Product API
  slug: open-terminal-shop-product-api
- collection_type: open
  name: Terminal Shop Address Profile API
  slug: open-terminal-shop-profile-api
- collection_type: open
  name: Terminal Shop Address Subscription API
  slug: open-terminal-shop-subscription-api
- collection_type: open
  name: Terminal Shop Address Token API
  slug: open-terminal-shop-token-api
- collection_type: open
  name: Terminal Shop Address View API
  slug: open-terminal-shop-view-api
- collection_type: open
  name: Terminal Shop API
  slug: open-terminal-shop
common:
- group: other
  href: https://artifacts.apis.io/terminal-shop/capabilities/terminal-shop-capability-edges.yml
  title: Terminal Business Capability Map
  type: CapabilityMap
  url: capabilities/terminal-shop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/terminal-shop/agentic-access/terminal-shop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terminal-shop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/terminal-shop/security/terminal-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terminal-shop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/terminal-shop/authentication/terminal-shop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terminal-shop-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/terminaldotshop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terminalshop
- group: company
  title: ''
  type: Website
  url: https://www.terminal.shop
- group: docs
  title: ''
  type: Documentation
  url: https://www.terminal.shop/api
- group: commercial
  href: https://artifacts.apis.io/terminal-shop/plans/terminal-shop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terminal-shop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/terminal-shop/rate-limits/terminal-shop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terminal-shop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terminal-shop/finops/terminal-shop-finops.yml
  title: ''
  type: FinOps
  url: finops/terminal-shop-finops.yml
created: '2026-06-20'
description: Terminal is a developer-focused coffee company with an API-first, SSH-first ordering experience. The Terminal Shop API is a public REST API (Bearer token) for browsing coffee products, managing carts, placing orders, running subscriptions, and handling addresses, cards, and profiles - the same surface that powers the famous `ssh terminal.shop` storefront.
finops:
- has_sources: true
  method: generated
  name: Terminal Finops
  primary_unit: ''
  service_category: E-Commerce and Retail
  slug: terminal-shop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terminal-shop.png
layout: provider
modified: '2026-06-20'
name: Terminal
nav: Providers
network: true
overview: 'Terminal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Address API, App API, Card API, and 8 more. Tagged areas include Coffee, E-Commerce, Developers, SSH, and Ordering.


  The Terminal catalog on APIs.io includes 1 Spectral governance ruleset.


  Terminal''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Terminal Plans Pricing
  plan_count: 3
  slug: terminal-shop-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Terminal Rate Limits
  slug: terminal-shop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Terminal API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: terminal-shop-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.8
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/terminal-shop/terminal-shop-2026-06-20T195128.png
security:
- kind: authentication
  name: Terminal Authentication
  slug: terminal-shop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Terminal Domain Security
  slug: terminal-shop-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: terminal-shop
tags:
- Coffee
- E-Commerce
- Developers
- SSH
- Ordering
website: https://www.terminal.shop
---
