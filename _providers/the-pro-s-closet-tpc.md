---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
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
    idempotency: derived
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-facing commerce service for The Pro's Closet online store, advertised in the store's /.well-known/ucp profile and llms.txt as a Universal Commerce Protocol (UCP 2026-08-25) MCP endpoint for prod
  name: The Pro's Closet Universal Commerce Protocol (UCP) MCP Server
  slug: the-pros-closet-universal-commerce-protocol-ucp-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/integrations/the-pro-s-closet-tpc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-pro-s-closet-tpc-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/conventions/the-pro-s-closet-tpc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-pro-s-closet-tpc-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/conventions/the-pro-s-closet-tpc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-pro-s-closet-tpc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/authentication/the-pro-s-closet-tpc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-pro-s-closet-tpc-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/conformance/the-pro-s-closet-tpc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-pro-s-closet-tpc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/llms/the-pro-s-closet-tpc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-pro-s-closet-tpc-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/mcp/the-pro-s-closet-tpc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-pro-s-closet-tpc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/well-known/the-pro-s-closet-tpc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-pro-s-closet-tpc-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/hosts/the-pro-s-closet-tpc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-pro-s-closet-tpc-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/vendors/the-pro-s-closet-tpc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-pro-s-closet-tpc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-pro-s-closet-tpc/security/the-pro-s-closet-tpc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-pro-s-closet-tpc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theproscloset.com/
- group: company
  title: ''
  type: Blog
  url: https://www.theproscloset.com/blogs/news
- group: operate
  title: ''
  type: HelpCenter
  url: https://theproscloset-taxvzqxext2.gorgias.help/en-US
- group: operate
  title: ''
  type: Contact
  url: https://www.theproscloset.com/pages/contact-us
- group: company
  title: ''
  type: About
  url: https://www.theproscloset.com/pages/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.theproscloset.com/pages/press
- group: company
  title: ''
  type: Careers
  url: https://www.theproscloset.com/pages/careers
- group: start
  title: ''
  type: Login
  url: https://dealers.theproscloset.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theproscloset.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theproscloset.com/pages/privacy-policy
created: '2026-12-23'
description: The Pro's Closet (TPC) is a Colorado-based online and retail bicycle shop that describes itself as the world's largest retailer of pre-owned bicycles. It buys, sells and trades used and new road, mountain, gravel and electric bikes, frames, wheels and components, putting each through a multi-point Certified Pre-Owned inspection, and runs a Trade Up partner program for dealers alongside retail stores in the Denver metro area. No public developer API is published.
examples:
- key_count: 3
  name: The Pro's Closet Ucp Mcp Tools List
  slug: the-pro-s-closet-tpc-ucp-mcp-tools-list
image: https://www.theproscloset.com/cdn/shop/files/12-20-social-share-1200x630.jpg?crop=center&height=630&v=1613576632&width=1200
layout: provider
mcp_servers:
- description: Shopify-hosted Universal Commerce Protocol (UCP) MCP service for The Pro's Closet online store, advertised in the store's llms.txt and /.well-known/ucp profile. Covers catalog search, store Q&A, carts
  name: The Pro's Closet UCP MCP Server
  slug: the-pro-s-closet-ucp-mcp-server
modified: '2026-12-24'
name: The Pro's Closet
nav: Providers
network: true
overview: 'The Pro''s Closet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bicycles, E-Commerce, Retail, and Pre-Owned.


  The Pro''s Closet''s developer surface includes authentication, engineering blog, and 19 more developer resources.'
plans:
- name: The Pro's Closet Plans Pricing
  plan_count: 0
  slug: the-pro-s-closet-tpc-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: The Pro's Closet Rate Limits
  slug: the-pro-s-closet-tpc-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 14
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
    discoverability: 76.7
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: The Pro's Closet Authentication
  slug: the-pro-s-closet-tpc-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Pro's Closet Domain Security
  slug: the-pro-s-closet-tpc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-pro-s-closet-tpc
tags:
- Company
- Bicycles
- E-Commerce
- Retail
- Pre-Owned
- Cycling
- Recommerce
website: https://www.theproscloset.com/
---
