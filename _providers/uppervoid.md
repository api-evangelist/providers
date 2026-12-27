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
- description: 'Agent-facing shopping service for the UPPERVOID online store, advertised in the store''s own llms.txt / agents.md: a Universal Commerce Protocol profile at /.well-known/ucp and a remote MCP endpoint of'
  name: UPPERVOID Storefront Agent Commerce (UCP / MCP)
  slug: uppervoid-storefront-ucp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/uppervoid/integrations/uppervoid-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uppervoid-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/uppervoid/rate-limits/uppervoid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uppervoid-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/uppervoid/conventions/uppervoid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uppervoid-conventions.yml
- group: auth
  href: https://artifacts.apis.io/uppervoid/authentication/uppervoid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uppervoid-authentication.yml
- group: agent
  href: https://artifacts.apis.io/uppervoid/llms/uppervoid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uppervoid-llms.txt
- group: agent
  href: https://artifacts.apis.io/uppervoid/mcp/uppervoid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uppervoid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uppervoid/well-known/uppervoid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uppervoid-well-known.yml
- group: other
  href: https://artifacts.apis.io/uppervoid/hosts/uppervoid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uppervoid-hosts.yml
- group: other
  href: https://artifacts.apis.io/uppervoid/vendors/uppervoid-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uppervoid-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uppervoid/security/uppervoid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uppervoid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uppervoid.com/
- group: operate
  title: ''
  type: Support
  url: https://www.uppervoid.com/pages/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.uppervoid.com/pages/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uppervoid.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uppervoid.com/pages/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/uppervoid_/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@UPPERVOID
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/uppervoid
coverage:
  checked: '2026-12-24'
  detail: UPPERVOID is a Shopify store whose only machine-readable surfaces are Shopify platform services under www.uppervoid.com (the UCP profile and /api/ucp/mcp advertised in its llms.txt, whose contracts are generic ucp.dev/shopify.dev schemas); it publishes no API, docs or contract of its own.
  evidence:
  - status: 200
    url: https://www.uppervoid.com/llms.txt
  - status: 200
    url: https://www.uppervoid.com/.well-known/ucp
  - status: 200
    url: https://www.uppervoid.com/api/ucp/mcp
  - status: 403
    url: https://www.uppervoid.com/api/graphql
  reason: tenant-only
  state: none
created: '2026-12-24'
description: UPPERVOID is an alpine and outdoor apparel brand ("Fine Alpine Apparel, Built Precise, Made to Wander"; tagline "In Nature We Trust"), founded in 2020 by Vis Bi. It designs technical clothing and footwear for trail running, mountaineering and trekking, including GORE-TEX hard shells, fleece, layering systems and the HOVER recovery mule, and sells direct to consumers worldwide through its online store at uppervoid.com. It is a venture-backed private company listed on the EquityZen secondary market. No public developer API, documentation or developer portal was found on its site.
image: https://www.uppervoid.com/cdn/shop/files/herobanner2.png?v=1794419330
layout: provider
mcp_servers:
- description: Remote MCP endpoint advertised in UPPERVOID's own llms.txt / agents.md ("Connect to the MCP endpoint advertised in the profile (https://www.uppervoid.com/api/ucp/mcp) and use tools/list"). It is Shopi
  name: UPPERVOID Storefront MCP (Shopify Universal Commerce Protocol)
  slug: uppervoid-storefront-mcp-shopify-universal-commerce-protocol
modified: '2026-12-24'
name: UPPERVOID
nav: Providers
network: true
overview: 'UPPERVOID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Outdoor, Mountaineering, and Trail Running.


  UPPERVOID''s developer surface includes authentication, support, FAQ, YouTube channel, and 14 more developer resources.'
plans:
- name: UPPERVOID Plans Pricing
  plan_count: 0
  slug: uppervoid-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: UPPERVOID Rate Limits
  slug: uppervoid-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UPPERVOID Authentication
  slug: uppervoid-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UPPERVOID Domain Security
  slug: uppervoid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uppervoid
tags:
- Company
- Apparel
- Outdoor
- Mountaineering
- Trail Running
- E-Commerce
- Retail
website: https://www.uppervoid.com/
---
