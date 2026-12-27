---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://mcp.mydesigns.io/mcp that connects AI assistants (Claude, ChatGPT, Gemini, Cursor, VS Code, n8n, Zapier and other MCP clients) to a MyDesigns seller acc
  name: MyDesigns MCP Server
  slug: mydesigns-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/mydesigns-io/rate-limits/mydesigns-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mydesigns-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mydesigns-io/plans/mydesigns-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mydesigns-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mydesigns-io/changelog/mydesigns-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mydesigns-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mydesigns-io/conventions/mydesigns-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mydesigns-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mydesigns-io/authentication/mydesigns-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mydesigns-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mydesigns-io/scopes/mydesigns-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mydesigns-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mydesigns-io/lifecycle/mydesigns-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mydesigns-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mydesigns-io/conformance/mydesigns-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mydesigns-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mydesigns-io/llms/mydesigns-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mydesigns-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mydesigns-io/well-known/mydesigns-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mydesigns-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mydesigns-io/hosts/mydesigns-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mydesigns-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mydesigns-io/integrations/mydesigns-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mydesigns-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mydesigns-io/vendors/mydesigns-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mydesigns-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mydesigns-io/security/mydesigns-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydesigns-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydesigns.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mydesigns.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mydesigns.io/docs/getting-started/quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://mydesigns.io/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://mydesigns.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://mydesigns.io/blog
- group: operate
  title: ''
  type: Support
  url: https://community.mydesigns.io/s/help-desk/
- group: operate
  title: ''
  type: Community
  url: https://community.mydesigns.io/
- group: operate
  title: ''
  type: Contact
  url: https://mydesigns.io/contact-us
- group: company
  title: ''
  type: About
  url: https://mydesigns.io/about-us
- group: agent
  title: ''
  type: MCPServer
  url: https://mydesigns.io/mcp
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://mydesigns.io/docs/integrations/mcp
- group: other
  title: ''
  type: PublicAPI
  url: https://mydesigns.io/public-api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mydesigns.io/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mydesigns.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydesigns.io/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://mydesigns.io/aup
- group: other
  title: ''
  type: CookiePolicy
  url: https://mydesigns.io/cookie-policy
- group: other
  title: ''
  type: X
  url: https://x.com/mydesignsio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCTdt07pWbBZ6aW9pKoB0_jA
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/mydesignsio/
created: '2026-12-25'
description: MyDesigns (MyDesigns, Inc., mydesigns.io) is an all-in-one print-on-demand and digital-product platform for online sellers. Sellers generate designs with Dream AI, edit them in Canvas, remove backgrounds, upscale and vectorize images in bulk, create image and video mockups, write listing titles, tags and descriptions with Vision AI, research products with Scout AI, and bulk-publish listings to Etsy, Shopify, WooCommerce and TikTok Shop or a hosted MyDesigns Store. Physical products are fulfilled through its print partner 240 Express or a connected Printify account. MyDesigns runs a remote MCP server so AI assistants can operate the platform; a public REST API is announced as coming soon.
image: https://mydesigns.io/og/mydesigns-3x.jpg
layout: provider
mcp_servers:
- description: ''
  name: MyDesigns MCP Server
  slug: mcp
- description: Turn designs into print-on-demand products and sell them in your MyDesigns store.
  name: MyDesigns MCP Server
  slug: mydesigns
modified: '2026-12-25'
name: MyDesigns
nav: Providers
network: true
overview: 'MyDesigns is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Print on Demand, E-Commerce, Digital Products, and Generative AI.


  MyDesigns'' developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: MyDesigns Plans Pricing
  plan_count: 4
  slug: mydesigns-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 6
  name: MyDesigns Rate Limits
  slug: mydesigns-io-rate-limits
scopes:
- name: MyDesigns Scopes
  scope_count: 1
  slug: mydesigns-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 17.9
      score: 26.0
      weight: 0.15
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MyDesigns Authentication
  slug: mydesigns-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MyDesigns Domain Security
  slug: mydesigns-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mydesigns-io
tags:
- Company
- Print on Demand
- E-Commerce
- Digital Products
- Generative AI
- Mockups
- Etsy
- Shopify
- MCP
website: https://mydesigns.io/
---
