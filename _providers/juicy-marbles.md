---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-facing shopping service for the Juicy Marbles online store, advertised in the store''s own UCP profile (https://juicymarbles.com/.well-known/ucp, version 2026-08-25) and llms.txt. It is a remote '
  name: Juicy Marbles Universal Commerce Protocol (UCP) Shopping MCP
  slug: juicy-marbles-universal-commerce-protocol-ucp-shopping-mcp
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/juicy-marbles/conventions/juicy-marbles-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/juicy-marbles-conventions.yml
- group: design
  href: https://artifacts.apis.io/juicy-marbles/conventions/juicy-marbles-conventions.yml
  title: ''
  type: Conventions
  url: conventions/juicy-marbles-conventions.yml
- group: start
  href: https://artifacts.apis.io/juicy-marbles/sandbox/juicy-marbles-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/juicy-marbles-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/juicy-marbles/authentication/juicy-marbles-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juicy-marbles-authentication.yml
- group: design
  href: https://artifacts.apis.io/juicy-marbles/lifecycle/juicy-marbles-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/juicy-marbles-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/juicy-marbles/conformance/juicy-marbles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juicy-marbles-conformance.yml
- group: agent
  href: https://artifacts.apis.io/juicy-marbles/llms/juicy-marbles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juicy-marbles-llms.txt
- group: agent
  href: https://artifacts.apis.io/juicy-marbles/mcp/juicy-marbles-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/juicy-marbles-mcp.yml
- group: agent
  href: https://artifacts.apis.io/juicy-marbles/well-known/juicy-marbles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juicy-marbles-well-known.yml
- group: other
  href: https://artifacts.apis.io/juicy-marbles/hosts/juicy-marbles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juicy-marbles-hosts.yml
- group: build
  href: https://artifacts.apis.io/juicy-marbles/integrations/juicy-marbles-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/juicy-marbles-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/juicy-marbles/vendors/juicy-marbles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/juicy-marbles-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://juicymarbles.com
- group: auth
  href: https://artifacts.apis.io/juicy-marbles/security/juicy-marbles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juicy-marbles-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://juicymarbles.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://juicymarbles.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://juicymarbles.com/pages/faq
- group: company
  title: ''
  type: About
  url: https://juicymarbles.com/pages/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juicymarbles.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/98675839
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juicymarbles/
created: '2026-12-17'
description: Juicy Marbles is a plant-based food company, operated by Formidable Foods, Inc. (Dover, Delaware), that makes raw whole-cut plant-based meats such as filet steaks, loins and ribs, and sells them direct to consumers through its Shopify-powered online store at juicymarbles.com, alongside a recipe site at times.juicymarbles.com. The company is backed by Y Combinator. Its storefront publishes a Universal Commerce Protocol (UCP) discovery document at /.well-known/ucp, but it does not publish a public developer portal or API documentation.
image: https://juicymarbles.com/cdn/shop/files/008A2456.jpg?v=1743410997
layout: provider
mcp_servers:
- description: Remote MCP (JSON-RPC over HTTP) endpoint advertised by the Juicy Marbles storefront in its llms.txt and UCP profile (/.well-known/ucp). It implements the open Universal Commerce Protocol shopping serv
  name: Juicy Marbles UCP Shopping MCP Server
  slug: juicy-marbles-ucp-shopping-mcp-server
modified: '2026-12-17'
name: Juicy Marbles
nav: Providers
network: true
overview: 'Juicy Marbles is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Plant-Based Meat, Consumer Packaged Goods, and E-Commerce.


  Juicy Marbles'' developer surface includes sandbox, authentication, engineering blog, support, FAQ, and 16 more developer resources.'
plans:
- name: Juicy Marbles Plans Pricing
  plan_count: 0
  slug: juicy-marbles-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Juicy Marbles Rate Limits
  slug: juicy-marbles-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 20.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.7
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Juicy Marbles Authentication
  slug: juicy-marbles-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Juicy Marbles Domain Security
  slug: juicy-marbles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juicy-marbles
tags:
- Company
- Food
- Plant-Based Meat
- Consumer Packaged Goods
- E-Commerce
- Shopify
- Y Combinator
website: https://juicymarbles.com
---
