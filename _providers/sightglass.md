---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
- description: The Sightglass Coffee online store (built on Shopify) implements the Universal Commerce Protocol for agent-driven product discovery, carts and checkout. Its llms.txt directs agents to GET /.well-known
  name: Sightglass Coffee Storefront Commerce (UCP / MCP)
  slug: sightglass-storefront-ucp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/sightglass/integrations/sightglass-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sightglass-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sightglass/authentication/sightglass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sightglass-authentication.yml
- group: design
  href: https://artifacts.apis.io/sightglass/lifecycle/sightglass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sightglass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sightglass/conformance/sightglass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sightglass-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sightglass/llms/sightglass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sightglass-llms.txt
- group: agent
  href: https://artifacts.apis.io/sightglass/mcp/sightglass-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sightglass-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sightglass/well-known/sightglass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sightglass-well-known.yml
- group: other
  href: https://artifacts.apis.io/sightglass/hosts/sightglass-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sightglass-hosts.yml
- group: other
  href: https://artifacts.apis.io/sightglass/vendors/sightglass-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sightglass-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sightglass/security/sightglass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sightglass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sightglasscoffee.com
- group: company
  title: ''
  type: Blog
  url: https://sightglasscoffee.com/blogs/blog
- group: company
  title: ''
  type: About
  url: https://sightglasscoffee.com/pages/about-us
- group: operate
  title: ''
  type: Support
  url: https://sightglasscoffee.com/pages/faq
- group: company
  title: ''
  type: Careers
  url: https://sightglasscoffee.com/pages/careers
- group: start
  title: ''
  type: Login
  url: https://account.sightglasscoffee.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sightglasscoffee.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sightglasscoffee.com/pages/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sightglass/
coverage:
  checked: '2026-12-24'
  detail: 'Sightglass Coffee is a Shopify store whose only machine surfaces are Shopify''s: the UCP profile at /.well-known/ucp points at sightglass-coffee-store.myshopify.com/api/ucp/mcp and the generic ucp.dev schemas, and Sightglass publishes no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract of its own.'
  evidence:
  - status: 200
    url: https://sightglasscoffee.com/.well-known/ucp
  - status: 200
    url: https://sightglasscoffee.com/llms.txt
  - status: 403
    url: https://sightglasscoffee.com/api/graphql
  reason: tenant-only
  state: none
created: '2026-12-21'
description: Sightglass Coffee is a San Francisco specialty coffee roaster founded in 2009, named for the viewing window on its vintage PROBAT roaster. It sources coffee directly from producers worldwide, roasts small batches to order in California (including USDA-certified organic coffee), and sells single origins, blends, subscriptions, brewing gear and gift cards online. It runs cafes in San Francisco (SoMa, Mission, Divisadero), Berkeley and Hollywood, and offers wholesale and hospitality supply, catering and barista classes. No public developer API is published on its website.
image: https://sightglasscoffee.com/cdn/shop/files/Sightglass-logo-digital-800x800_633fe8a2-23ef-4fb9-8f78-f37b92210eb1.png?v=1757982416
layout: provider
mcp_servers:
- description: Remote MCP server at sightglasscoffee.com; 14 tools listed.
  name: Sightglass Coffee Storefront UCP MCP Server
  slug: shopify-ucp-mcp-sightglass-coffee-store-myshopify-com
modified: '2026-12-24'
name: Sightglass Coffee
nav: Providers
network: true
overview: 'Sightglass Coffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Specialty Coffee, Coffee Roaster, and Food and Beverage.


  Sightglass Coffee''s developer surface includes authentication, engineering blog, support, and 16 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 0
  name: Sightglass Coffee Rate Limits
  slug: sightglass-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sightglass Coffee Authentication
  slug: sightglass-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sightglass Coffee Domain Security
  slug: sightglass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sightglass
tags:
- Company
- Coffee
- Specialty Coffee
- Coffee Roaster
- Food and Beverage
- E-Commerce
- Subscription
- Wholesale
website: https://sightglasscoffee.com
---
