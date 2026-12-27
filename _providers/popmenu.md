---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - https://get.popmenu.com/developer-api
  - https://get.popmenu.com/pricing
  - https://api.popmenu.com/graphql
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Popmenu Developer API gives partners access to restaurant data including menus, guests, and orders for building custom integrations with the Popmenu platform. Popmenu also connects with POS and ma
  name: Popmenu Developer API
  slug: rest-api
- description: 'Popmenu integrates with popular restaurant, ordering, delivery, reservation, and marketing applications including Square, Toast, Google Analytics, Google Business Profile, Mailchimp, Yelp, OpenTable, '
  name: Popmenu Integrations
  slug: integrations
artifact_total: 27
common:
- group: auth
  href: https://artifacts.apis.io/popmenu/security/popmenu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popmenu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://get.popmenu.com/
- group: other
  title: ''
  type: DeveloperProgram
  url: https://get.popmenu.com/developer-api
- group: operate
  title: ''
  type: Support
  url: https://support.popmenu.com/s/
- group: company
  title: ''
  type: Blog
  url: https://get.popmenu.com/blog
- group: company
  title: ''
  type: Partners
  url: https://get.popmenu.com/partnerships
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Popmenu
- group: commercial
  title: ''
  type: Pricing
  url: https://get.popmenu.com/pricing
- group: start
  title: ''
  type: Login
  url: https://my.popmenu.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://my.popmenu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://my.popmenu.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.popmenu.com/
- group: commercial
  href: https://artifacts.apis.io/popmenu/plans/popmenu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popmenu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/popmenu/rate-limits/popmenu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/popmenu-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/popmenu/lifecycle/popmenu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/popmenu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/popmenu/conformance/popmenu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popmenu-conformance.yml
- group: design
  href: https://artifacts.apis.io/popmenu/conventions/popmenu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/popmenu-conventions.yml
- group: design
  href: https://artifacts.apis.io/popmenu/errors/popmenu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/popmenu-problem-types.yml
- group: build
  href: https://artifacts.apis.io/popmenu/packages/popmenu-packages.yml
  title: ''
  type: Packages
  url: packages/popmenu-packages.yml
- group: agent
  href: https://artifacts.apis.io/popmenu/llms/popmenu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popmenu-llms.txt
- group: agent
  href: https://artifacts.apis.io/popmenu/well-known/popmenu-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/popmenu-well-known.yml
- group: agent
  href: https://artifacts.apis.io/popmenu/mcp/popmenu-mcp.yml
  title: ''
  type: MCPProbe
  url: mcp/popmenu-mcp.yml
- group: company
  title: ''
  type: Partners
  url: ''
- group: commercial
  href: https://artifacts.apis.io/popmenu/terms/popmenu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/popmenu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/popmenu/privacy/popmenu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/popmenu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/popmenu/eligibility/popmenu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/popmenu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/popmenu/ai-preferences/popmenu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/popmenu-ai-preferences.yml
created: '2026-06-02'
description: 'Popmenu is a restaurant technology platform offering websites, interactive and dynamic menus, online ordering, marketing automation, and menu management designed to turn a restaurant''s web presence into a customer conversion engine. Popmenu promotes a Developer API that gives partners access to data on menus, guests, orders, and more for custom integrations, and it connects to applications such as Square, Toast, Google Analytics, Mailchimp, OpenTable, Resy, DoorDash, and Yelp, plus hundreds of others through partner integrations. That API is GraphQL rather than REST: a live single endpoint was verified at https://api.popmenu.com/graphql on 2026-08-13, mirrored at https://my.popmenu.com/graphql, returning HTTP 200 with vendor popmenu-ratelimit-* headers — but introspection and every query answer "unauthorized" without partner credentials, so the schema cannot be discovered publicly. No OpenAPI, Swagger, AsyncAPI, webhook catalog, MCP server, agent card, llms.txt or /.well-known/
  document exists on any Popmenu host. Authentication, scopes, error codes and rate limits are undocumented, and get.popmenu.com/developer-api is a lead-capture form rather than a reference. Popmenu''s engineering stack is Ruby on Rails with a React front end, and its entire marketing estate returns HTTP 403 to non-browser clients.'
features:
- description: Mobile-responsive restaurant websites with built-in SEO designed to convert visitors into guests.
  name: Restaurant Websites
- description: Photo-rich, followable menu items with guest engagement, reviews, and AI-driven menu recommendations.
  name: Interactive Dynamic Menus
- description: First-party online ordering for pickup, delivery, and dine-in that keeps margins with the restaurant rather than third-party marketplaces.
  name: Online Ordering
- description: Automated email and SMS marketing, social posting, and reputation management driven by guest profile data.
  name: Marketing Automation
- description: Centralized menu management and publishing that syncs across the website, ordering, and partner channels such as OpenTable.
  name: Menu Management
graphqls:
- description: 'generated: ''2026-08-13'''
  name: Popmenu GraphQL API
  slug: popmenu-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/popmenu.png
integrations:
- description: POS integration for menu and order synchronization.
  name: Toast
- description: POS and payments integration.
  name: Square
- description: Preferred menu management and publishing partner for reservations.
  name: OpenTable
- description: Reservation platform embed and integration.
  name: Resy
- description: Third-party delivery integration.
  name: DoorDash
- description: Web analytics integration for restaurant websites.
  name: Google Analytics
- description: Business listing and reputation integration.
  name: Google Business Profile
- description: Email marketing integration.
  name: Mailchimp
- description: Reviews, reputation, and reservation integration.
  name: Yelp
- description: Online payments integration for ordering.
  name: PayPal
- description: Social posting and marketing integration.
  name: Facebook
- description: Social posting and marketing integration.
  name: Instagram
layout: provider
modified: '2026-08-13'
name: Popmenu
nav: Providers
network: true
overview: 'Popmenu is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Menus, Online Ordering, Websites, and Marketing.


  Popmenu''s developer surface includes support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Popmenu Plans Pricing
  plan_count: 4
  slug: popmenu-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Popmenu Rate Limits
  slug: popmenu-rate-limits
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 38.1
  previous_composite: 30.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/popmenu/popmenu-2026-06-20T191922.png
security:
- kind: authentication
  name: Popmenu Authentication
  slug: popmenu-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Popmenu Domain Security
  slug: popmenu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: popmenu
tags:
- Restaurant
- Menus
- Online Ordering
- Websites
- Marketing
- Integration
- Hospitality
- GraphQL
- Point-of-Sale
- Reservations
- Loyalty
- AI Marketing
use_cases:
- description: Use partner integrations to publish and keep menus consistent across ordering, delivery, and reservation platforms.
  name: Sync Menus to Partner Channels
- description: Centralize guest profile, order, and engagement data to power targeted marketing campaigns.
  name: Unify Guest Data
- description: Connect ordering and POS systems to streamline fulfillment for pickup, delivery, and dine-in.
  name: Streamline Online Ordering
website: https://get.popmenu.com/
---
