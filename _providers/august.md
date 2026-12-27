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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for August Home services
  name: August GraphQL API
  slug: august-graphql-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/august/hosts/august-hosts.yml
  title: ''
  type: Hosts
  url: hosts/august-hosts.yml
- group: build
  href: https://artifacts.apis.io/august/integrations/august-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/august-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/august/vendors/august-vendors.yml
  title: ''
  type: Vendors
  url: vendors/august-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://august.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.august.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.august.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.august.com/
- group: operate
  title: ''
  type: Support
  url: https://support.august.com/
- group: company
  title: ''
  type: Blog
  url: https://august.com/blogs/home
- group: commercial
  title: ''
  type: Pricing
  url: https://august.com/pages/shop-all-products
- group: start
  title: ''
  type: SignUp
  url: https://august.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://august.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://august.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/august/mcp/august-mcp.yml
  title: August Home UCP shopping MCP
  type: MCPServer
  url: mcp/august-mcp.yml
- group: agent
  href: https://artifacts.apis.io/august/well-known/august-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/august-well-known.yml
- group: agent
  href: https://artifacts.apis.io/august/llms/august-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/august-llms.txt
- group: auth
  href: https://artifacts.apis.io/august/security/august-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/august-domain-security.yml
- group: other
  href: https://artifacts.apis.io/august/eligibility/august-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/august-eligibility.yml
created: '2026-07-17'
description: 'August (August Home) makes Wi-Fi smart locks, keypads, doorbell cameras, and the August Connect bridge for keyless, app-controlled home entry. Founded in San Francisco and originally backed by Bessemer Venture Partners and Uncork Capital, August was acquired by Assa Abloy and its product line is now unified with Yale Home; the two brands share the August mobile app. August does not publish a public device-control API for consumers — third-party integrations rely on community-reverse-engineered endpoints or aggregators such as Seam, and Yale/August partners use the developer.august.com portal. Its august.com storefront (hosted on Shopify) does, however, expose an agent-native commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp and a hosted shopping MCP server at /api/ucp/mcp for buy-for-me agents, alongside Shopify customer-account OpenID Connect discovery.'
image: https://cdn.shopify.com/s/files/1/1354/7835/files/logoPng_10b2d83e-77e1-430a-8017-b882b2502d80.png?width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at august.com over HTTP; 5 tools listed.
  name: August Home UCP shopping MCP
  slug: august-home-ucp-shopping
modified: '2026-07-18'
name: August
nav: Providers
network: true
overview: 'August is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Smart Home, Smart Lock, and IoT.


  August''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/august/august-2026-07-25T201715.png
security:
- kind: domain-security
  name: August Domain Security
  slug: august-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: august
tags:
- Company
- Consumer
- Smart Home
- Smart Lock
- IoT
- Home Security
- Access Control
- Agentic Commerce
- MCP
website: https://august.com
---
