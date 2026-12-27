---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: platform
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The store's Shopify-hosted Universal Commerce Protocol service, advertised in its llms.txt and /.well-known/ucp profile, exposing product discovery, carts, checkout and order lookup to agents over MCP
  name: Wandering Bear Coffee Universal Commerce Protocol (MCP)
  slug: universal-commerce-protocol
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/wanderingbearcoffee/integrations/wanderingbearcoffee-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wanderingbearcoffee-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/wanderingbearcoffee/rate-limits/wanderingbearcoffee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wanderingbearcoffee-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wanderingbearcoffee/conventions/wanderingbearcoffee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wanderingbearcoffee-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wanderingbearcoffee/authentication/wanderingbearcoffee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wanderingbearcoffee-authentication.yml
- group: design
  href: https://artifacts.apis.io/wanderingbearcoffee/conformance/wanderingbearcoffee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wanderingbearcoffee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wanderingbearcoffee/llms/wanderingbearcoffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wanderingbearcoffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/wanderingbearcoffee/mcp/wanderingbearcoffee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wanderingbearcoffee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wanderingbearcoffee/well-known/wanderingbearcoffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wanderingbearcoffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/wanderingbearcoffee/hosts/wanderingbearcoffee-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wanderingbearcoffee-hosts.yml
- group: other
  href: https://artifacts.apis.io/wanderingbearcoffee/vendors/wanderingbearcoffee-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wanderingbearcoffee-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wanderingbearcoffee.com/blogs/press
- group: start
  title: ''
  type: Login
  url: https://wanderingbearcoffee.com/account/login
- group: auth
  href: https://artifacts.apis.io/wanderingbearcoffee/security/wanderingbearcoffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wanderingbearcoffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wanderingbearcoffee.com/
- group: company
  title: ''
  type: Blog
  url: https://wanderingbearcoffee.com/blogs/articles
- group: operate
  title: ''
  type: Support
  url: https://wanderingbearcoffee.gorgias.help/en-US
- group: operate
  title: ''
  type: Contact
  url: https://wanderingbearcoffee.com/pages/get-in-touch
- group: company
  title: ''
  type: About
  url: https://wanderingbearcoffee.com/pages/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wanderingbearcoffee.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wanderingbearcoffee.com/policies/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wanderingbearco/
created: '2026-12-24'
description: Wandering Bear Coffee is a cold brew coffee brand selling cafe-style cold brew iced coffee packaged in boxes designed to stay fresh, sold direct to consumers through its own Shopify online store (one-time and membership subscriptions), through retail partners found via its store locator, and to offices and food-service accounts. Surfaced via the API Evangelist secondary-market harvest; no public developer API, documentation or developer portal was found on its site.
examples:
- key_count: 3
  name: Wandering Bear Coffee Ucp Mcp Tools List
  slug: wanderingbearcoffee-ucp-mcp-tools-list
- key_count: 1
  name: Wandering Bear Coffee Ucp Profile
  slug: wanderingbearcoffee-ucp-profile
image: https://wanderingbearcoffee.com/cdn/shop/files/wandering-bear-coffee-image.jpg?v=1711545200
layout: provider
mcp_servers:
- description: Shopify-hosted Universal Commerce Protocol (UCP) MCP service for the Wandering Bear Coffee online store, advertised in the store's llms.txt and /.well-known/ucp profile. Exposes catalog search, produc
  name: Wandering Bear Coffee UCP MCP Server
  slug: wandering-bear-coffee-ucp-mcp-server
modified: '2026-12-24'
name: Wandering Bear Coffee
nav: Providers
network: true
overview: 'Wandering Bear Coffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Cold Brew, Beverages, and Consumer Packaged Goods.


  Wandering Bear Coffee''s developer surface includes authentication, engineering blog, support, and 18 more developer resources.'
plans:
- name: Wandering Bear Coffee Plans Pricing
  plan_count: 0
  slug: wanderingbearcoffee-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Wandering Bear Coffee Rate Limits
  slug: wanderingbearcoffee-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.31
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wandering Bear Coffee Authentication
  slug: wanderingbearcoffee-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wandering Bear Coffee Domain Security
  slug: wanderingbearcoffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wanderingbearcoffee
tags:
- Company
- Coffee
- Cold Brew
- Beverages
- Consumer Packaged Goods
- E-Commerce
- Subscription
website: https://wanderingbearcoffee.com/
---
