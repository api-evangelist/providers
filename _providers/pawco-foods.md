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
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 18.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PawCo's Shopify storefront implements the Universal Commerce Protocol (UCP) for product discovery, carts and checkout. Its own llms.txt and /.well-known/ucp profile advertise an MCP endpoint whose ano
  name: PawCo Storefront UCP MCP Server
  slug: ucp-storefront
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/pawco-foods/rate-limits/pawco-foods-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pawco-foods-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pawco-foods/conventions/pawco-foods-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pawco-foods-conventions.yml
- group: design
  href: https://artifacts.apis.io/pawco-foods/conventions/pawco-foods-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pawco-foods-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pawco-foods/authentication/pawco-foods-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pawco-foods-authentication.yml
- group: design
  href: https://artifacts.apis.io/pawco-foods/lifecycle/pawco-foods-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pawco-foods-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pawco-foods/conformance/pawco-foods-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pawco-foods-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pawco-foods/llms/pawco-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pawco-foods-llms.txt
- group: agent
  href: https://artifacts.apis.io/pawco-foods/mcp/pawco-foods-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pawco-foods-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pawco-foods/well-known/pawco-foods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pawco-foods-well-known.yml
- group: other
  href: https://artifacts.apis.io/pawco-foods/hosts/pawco-foods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pawco-foods-hosts.yml
- group: build
  href: https://artifacts.apis.io/pawco-foods/integrations/pawco-foods-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pawco-foods-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pawco-foods/vendors/pawco-foods-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pawco-foods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pawco-foods/security/pawco-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pawco-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mypawco.com
- group: company
  title: ''
  type: About
  url: https://www.mypawco.com/pages/about
- group: company
  title: ''
  type: Blog
  url: https://www.mypawco.com/blogs/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.mypawco.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.mypawco.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.mypawco.com/pages/frequently-asked-questions
created: '2026-12-18'
description: PawCo Foods (PawCo, mypawco.com) is a San Francisco-based dog food company selling fresh, vet-developed, plant-based meals, toppers, sides and treats direct to consumers, largely on subscription. Its meals are positioned around digestion, hip and joint, skin and coat, and heart health, with an online quiz to tailor plans and a web-based dog wellness assistant at chat.mypawco.com. The storefront runs on Shopify; PawCo publishes no developer API or documentation.
examples:
- key_count: 3
  name: PawCo Foods Ucp Mcp Tools List
  slug: pawco-foods-ucp-mcp-tools-list
image: https://cdn.shopify.com/s/files/1/0627/5042/5345/files/pawco_meta_img.jpg?v=1790062682
layout: provider
mcp_servers:
- description: Remote MCP server at www.mypawco.com; 14 tools listed.
  name: PawCo Storefront UCP MCP Server
  slug: pawco-storefront-ucp-mcp-server
modified: '2026-12-23'
name: PawCo Foods
nav: Providers
network: true
overview: 'PawCo Foods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Food, Dog Food, Plant-Based, and Direct to Consumer.


  PawCo Foods'' developer surface includes authentication, engineering blog, support, FAQ, and 15 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 1
  name: PawCo Foods Rate Limits
  slug: pawco-foods-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.45
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 7.8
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PawCo Foods Authentication
  slug: pawco-foods-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: PawCo Foods Domain Security
  slug: pawco-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pawco-foods
tags:
- Company
- Pet Food
- Dog Food
- Plant-Based
- Direct to Consumer
- Subscription
- E-Commerce
website: https://mypawco.com
---
