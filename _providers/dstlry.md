---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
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
api_count: 0
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/dstlry/integrations/dstlry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dstlry-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/dstlry/authentication/dstlry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dstlry-authentication.yml
- group: design
  href: https://artifacts.apis.io/dstlry/lifecycle/dstlry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dstlry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dstlry/conformance/dstlry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dstlry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dstlry/llms/dstlry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dstlry-llms.txt
- group: agent
  href: https://artifacts.apis.io/dstlry/mcp/dstlry-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dstlry-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dstlry/well-known/dstlry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dstlry-well-known.yml
- group: other
  href: https://artifacts.apis.io/dstlry/hosts/dstlry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dstlry-hosts.yml
- group: other
  href: https://artifacts.apis.io/dstlry/vendors/dstlry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dstlry-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dstlry/security/dstlry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dstlry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dstlry.co
- group: company
  title: ''
  type: Blog
  url: https://dstlry.co/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://dstlry.co/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://dstlry.co/pages/faq
- group: company
  title: ''
  type: About
  url: https://dstlry.co/pages/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dstlry.co/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dstlry.co/pages/privacy-policy
created: '2026-12-15'
description: DSTLRY is a next-generation comics publisher and physical-digital collectibles company built around creator-owned comic books, co-founded by David Steinberger (CEO) and Chip Mosher (CCO) with a slate of founding creators who own a piece of the company. Its Shopify-based store at dstlry.co sells premium-format, oversized limited-edition single issues, hardcovers and merch in physical and digital form, and runs a marketplace where owners of digital copies can read and resell them. No public developer API or documentation was found on its site. Surfaced via the API Evangelist harvest backlog (vc-portfolio, backed by Bullpen Capital).
image: https://dstlry.co/cdn/shop/files/dtslry-meta-image_ee857316-1b31-43ab-8139-4e4b73f83a19.jpg?v=1693336240
layout: provider
mcp_servers:
- description: 'DSTLRY''s Shopify store advertises a remote MCP endpoint in its llms.txt and its UCP profile (/.well-known/ucp) for Universal Commerce Protocol shopping: catalog search and lookup, carts, checkout, ord'
  name: DSTLRY Store MCP Server (Shopify UCP)
  slug: dstlry-store-mcp-server-shopify-ucp
modified: '2026-12-15'
name: DSTLRY
nav: Providers
network: true
overview: 'DSTLRY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Comics, Publishing, Digital Collectibles, and Marketplace.


  DSTLRY''s developer surface includes authentication, engineering blog, support, and 14 more developer resources.'
plans:
- name: DSTLRY Plans Pricing
  plan_count: 0
  slug: dstlry-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: DSTLRY Rate Limits
  slug: dstlry-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.6
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DSTLRY Authentication
  slug: dstlry-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DSTLRY Domain Security
  slug: dstlry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dstlry
tags:
- Company
- Comics
- Publishing
- Digital Collectibles
- Marketplace
- E-Commerce
- Creator Economy
website: https://dstlry.co
---
