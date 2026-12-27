---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 12.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server implementing the Universal Commerce Protocol for the Anglo-Italian online store, provided by Shopify: search and look up the catalog, build and update carts, create, update, cancel a'
  name: Anglo-Italian Universal Commerce Protocol MCP
  slug: universal-commerce-protocol-mcp
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/angloitalian/rate-limits/angloitalian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angloitalian-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/angloitalian/conventions/angloitalian-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/angloitalian-conventions.yml
- group: design
  href: https://artifacts.apis.io/angloitalian/conventions/angloitalian-conventions.yml
  title: ''
  type: Conventions
  url: conventions/angloitalian-conventions.yml
- group: auth
  href: https://artifacts.apis.io/angloitalian/security/angloitalian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angloitalian-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/angloitalian/llms/angloitalian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angloitalian-llms.txt
- group: agent
  href: https://artifacts.apis.io/angloitalian/mcp/angloitalian-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/angloitalian-mcp.yml
- group: agent
  href: https://artifacts.apis.io/angloitalian/well-known/angloitalian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angloitalian-well-known.yml
- group: other
  href: https://artifacts.apis.io/angloitalian/hosts/angloitalian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/angloitalian-hosts.yml
- group: other
  href: https://artifacts.apis.io/angloitalian/vendors/angloitalian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/angloitalian-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://angloitalian.com
- group: company
  title: ''
  type: Blog
  url: https://angloitalian.com/blogs/journal
- group: operate
  title: ''
  type: Support
  url: https://angloitalian.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://angloitalian.com/pages/frequently-asked-questions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://angloitalian.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://angloitalian.com/policies/privacy-policy
created: '2026-12-09'
description: 'Anglo-Italian is a tailoring-focused menswear brand founded by Jake Grantham in 2017 and based in Marylebone, London, selling tailoring, shirting, knitwear, outerwear, footwear and made-to-measure and bespoke services through its own Shopify online store and Marylebone shop. Its machine-facing surface is the Shopify-provided Universal Commerce Protocol (UCP): a store profile at /.well-known/ucp and a remote MCP server for catalog search, product lookup, carts, checkout, orders, store questions and store locations, advertised in the store''s own llms.txt.'
image: https://angloitalian.com/cdn/shop/files/White_Logo-01.png?width=422
layout: provider
mcp_servers:
- description: Remote MCP server at angloitalian.myshopify.com; 16 tools listed.
  name: Anglo-Italian UCP MCP server
  slug: universal-commerce
modified: '2026-12-09'
name: Anglo-Italian
nav: Providers
network: true
overview: 'Anglo-Italian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Menswear, Fashion, Retail, and E-Commerce.


  Anglo-Italian''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 1
  name: Anglo-Italian Rate Limits
  slug: angloitalian-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
    - united-kingdom-ireland
  previous_composite: 15.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Anglo-Italian Domain Security
  slug: angloitalian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: angloitalian
tags:
- Company
- Menswear
- Fashion
- Retail
- E-Commerce
- Tailoring
- Shopify
- MCP
- Universal Commerce Protocol
website: https://angloitalian.com
---
