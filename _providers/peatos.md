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
  score: 9.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/peatos/llms/peatos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peatos-llms.txt
- group: build
  href: https://artifacts.apis.io/peatos/mcp/peatos-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peatos-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peatos/mcp/peatos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peatos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peatos/well-known/peatos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peatos-well-known.yml
- group: other
  href: https://artifacts.apis.io/peatos/hosts/peatos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peatos-hosts.yml
- group: other
  href: https://artifacts.apis.io/peatos/vendors/peatos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peatos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peatos/security/peatos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peatos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peatos.com
- group: company
  title: ''
  type: Blog
  url: https://peatos.com/blogs/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peatos.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peatos.com/policies/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://peatos.com/account/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-peas-brand/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/peatosbrand/
coverage:
  checked: '2026-12-23'
  detail: PeaTos is a plant-based snack brand whose peatos.com Shopify storefront links no developer, API or docs pages; the only machine-readable surface under its host (/api/graphql) is Shopify's Storefront API, which PeaTos neither documents nor owns.
  evidence:
  - status: 200
    url: https://peatos.com
  - status: 200
    url: https://peatos.com/api/graphql
  - status: 404
    url: https://peatos.com/api/mcp
  - status: 404
    url: https://peatos.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: PeaTos is a US plant-based snack food brand (marketed by World Peas Brand) that makes crunchy pea-based versions of classic junk-food snacks such as cheese curls, rings and puffs, positioned as "junk-free junk food" with the taste of familiar snacks and better nutrition. Its own site, peatos.com, is a Shopify storefront selling the snacks direct, with a store locator, nutrition facts and a press page; the company publishes no public developer API.
image: https://peatos.com/cdn/shop/files/Social_Share_Logo_3ccc7ccc-2990-4c95-acf4-8ca9b252ffa4.png?v=1622641392
layout: provider
mcp_servers:
- description: Remote MCP server advertised by the PeaTos Shopify storefront in its llms.txt and UCP profile (/.well-known/ucp). It is the Shopify-platform Universal Commerce Protocol server (serverInfo universal-co
  name: PeaTos Storefront MCP (Shopify Universal Commerce Protocol)
  slug: peatos-storefront-mcp-shopify-universal-commerce-protocol
modified: '2026-12-23'
name: PeaTos
nav: Providers
network: true
overview: 'PeaTos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Snacks, Plant-Based, and Consumer Packaged Goods.


  PeaTos'' developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: PeaTos Plans Pricing
  plan_count: 0
  slug: peatos-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: PeaTos Rate Limits
  slug: peatos-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PeaTos Domain Security
  slug: peatos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peatos
tags:
- Company
- Food
- Snacks
- Plant-Based
- Consumer Packaged Goods
- E-Commerce
website: https://peatos.com
---
