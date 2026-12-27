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
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Purefishing e‑commerce platform
  name: Purefishing API
  slug: purefishing-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/purefishing/llms/purefishing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/purefishing-llms.txt
- group: agent
  href: https://artifacts.apis.io/purefishing/mcp/purefishing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/purefishing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/purefishing/well-known/purefishing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/purefishing-well-known.yml
- group: other
  href: https://artifacts.apis.io/purefishing/hosts/purefishing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/purefishing-hosts.yml
- group: other
  href: https://artifacts.apis.io/purefishing/vendors/purefishing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/purefishing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.purefishing.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.purefishing.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.purefishing.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.purefishing.com/
- group: auth
  href: https://artifacts.apis.io/purefishing/security/purefishing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purefishing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://purefishing.com
coverage:
  checked: '2026-12-14'
  detail: Documentation site returns a JavaScript shell with no machine‑readable API spec
  evidence:
  - status: 404
    url: https://purefishing.com/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Purefishing is an online retailer specializing in fishing gear and accessories, offering a range of products such as rods, reels, lines, lures, and apparel. The company operates an e‑commerce storefront built on Shopify, providing customers with product catalogs, shopping cart functionality, and checkout services. While primarily a consumer‑facing store, the platform exposes standard web endpoints for product browsing and order processing.
image: http://www.purefishing.com/cdn/shop/files/PF-Favicon.png?v=1750806023
layout: provider
mcp_servers:
- description: Remote MCP server at purefishing.com.
  name: Purefishing MCP Server
  slug: purefishing-mcp-yml
modified: '2026-12-14'
name: Purefishing
nav: Providers
network: true
overview: 'Purefishing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Fishing, Retail, and Shopify.


  Purefishing''s developer surface includes documentation and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Purefishing Domain Security
  slug: purefishing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: purefishing
tags:
- Company
- E-Commerce
- Fishing
- Retail
- Shopify
website: https://purefishing.com
---
