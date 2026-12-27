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
  score: 15.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/simbasleep/llms/simbasleep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simbasleep-llms.txt
- group: agent
  href: https://artifacts.apis.io/simbasleep/mcp/simbasleep-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simbasleep-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simbasleep/well-known/simbasleep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simbasleep-well-known.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.simbasleep.com/
- group: other
  href: https://artifacts.apis.io/simbasleep/hosts/simbasleep-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simbasleep-hosts.yml
- group: other
  href: https://artifacts.apis.io/simbasleep/vendors/simbasleep-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simbasleep-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simbasleep/security/simbasleep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simbasleep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simbasleep.com
- group: company
  title: ''
  type: Blog
  url: https://simbasleep.com/blogs/night-life
- group: operate
  title: ''
  type: Support
  url: https://help.simbasleep.com/hc/en-gb
- group: start
  title: ''
  type: Login
  url: https://account.simbasleep.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simbasleep.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simbasleep.com/pages/privacy
- group: company
  title: ''
  type: About
  url: https://simbasleep.com/pages/our-story
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simba-sleep/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SimbaSleep/
coverage:
  checked: '2026-12-24'
  detail: Simba Sleep publishes no developer docs or contract of its own; the only machine-readable endpoints under its hostnames are vendor tenancies -- Shopify's platform Storefront GraphQL and Storefront MCP paths on simbasleep.com (robots.txt states "we use Shopify as our ecommerce platform") and Zendesk's MCP endpoint on help.simbasleep.com (401) -- which are Shopify/Zendesk contracts, not Simba's, so none was saved.
  evidence:
  - status: 200
    url: https://simbasleep.com/robots.txt
  - status: 200
    url: https://simbasleep.com
  - status: 401
    url: https://help.simbasleep.com/mcp
  reason: tenant-only
  state: none
created: '2026-12-19'
description: Simba Sleep (Simba Sleep Limited, registered in England, Company No 9703422, Bristol) is a UK direct-to-consumer sleep technology brand selling hybrid mattresses, beds, pillows, duvets, toppers, bedding and furniture online at simbasleep.com and through stores, with a 200-night trial, a 10-year guarantee, finance options and mattress recycling. It is a certified B Corp. No public developer API, developer portal or API documentation is published on its site.
image: https://cdn.simbasleep.com/b0defcef-c838-42da-afdc-81fe91083a5b/cdn.shopify.com/s/files/1/1059/4836/files/Simba_2023_Digital_Bundle_Bcorp.jpg?v=1695030363
layout: provider
mcp_servers:
- description: Simba Sleep's Shopify storefront advertises a Universal Commerce Protocol (UCP) MCP endpoint in its own llms.txt (and /agents.md). The server is Shopify's platform UCP implementation for the simba-mat
  name: Simba Sleep UCP MCP server
  slug: simba-sleep-ucp-mcp-server
modified: '2026-12-24'
name: Simba Sleep
nav: Providers
network: true
overview: 'Simba Sleep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Goods, E-Commerce, Mattresses, and Sleep Technology.


  Simba Sleep''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
plans:
- name: Simba Sleep Plans Pricing
  plan_count: 0
  slug: simbasleep-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Simba Sleep Rate Limits
  slug: simbasleep-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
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
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simba Sleep Domain Security
  slug: simbasleep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simbasleep
tags:
- Company
- Consumer Goods
- E-Commerce
- Mattresses
- Sleep Technology
- Retail
- B Corp
- United Kingdom
website: https://simbasleep.com
---
