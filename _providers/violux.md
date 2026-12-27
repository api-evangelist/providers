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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/violux/llms/violux-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/violux-llms.txt
- group: agent
  href: https://artifacts.apis.io/violux/mcp/violux-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/violux-mcp.yml
- group: agent
  href: https://artifacts.apis.io/violux/well-known/violux-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/violux-well-known.yml
- group: other
  href: https://artifacts.apis.io/violux/hosts/violux-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/violux-hosts.yml
- group: other
  href: https://artifacts.apis.io/violux/vendors/violux-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/violux-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://shop.violux.com/account/login
- group: auth
  href: https://artifacts.apis.io/violux/security/violux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/violux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.violux.com/
- group: company
  title: ''
  type: Blog
  url: https://www.violux.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.violux.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.violux.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.violux.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.violux.com/about/
- group: company
  title: ''
  type: Press
  url: https://www.violux.com/press/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/violux_uv
coverage:
  checked: '2026-12-24'
  detail: Violux publishes no API, docs or developer portal on violux.com; the only machine-readable surfaces are Shopify platform endpoints on its store shop.violux.com (Storefront /api/graphql, /api/mcp, an oauth-protected-resource naming shopify.com as authorization server), which are Shopify's contracts, not Violux's, and were not saved.
  evidence:
  - status: 200
    url: https://www.violux.com/
  - status: 200
    url: https://shop.violux.com/
  - status: 200
    url: https://shop.violux.com/.well-known/oauth-protected-resource
  - status: 404
    url: https://www.violux.com/openapi.json
  - status: 404
    url: https://www.violux.com/developers
  reason: tenant-only
  state: none
created: '2026-12-24'
description: Violux is a US consumer hardware company that builds smart UV-C light cleaning devices. Its Luma Pro and Luma Pro+ units use a proprietary UV-C reactor to disinfect everyday objects in short, chemical-free and ozone-free clean cycles, and the company describes its products as laboratory tested and designed and made in the USA. Violux sells direct through its online shop. No public developer API, documentation or developer portal is published on violux.com.
image: https://www.violux.com/assets/images/violux-meta-image.jpg
layout: provider
mcp_servers:
- description: 'Violux runs no MCP server of its own and publishes no developer API. Its online store, shop.violux.com, runs on Shopify, and Shopify hosts MCP servers for every store. The store''s own llms.txt (https:'
  name: Violux Store MCP Servers
  slug: violux-store-mcp-servers
modified: '2026-12-24'
name: Violux
nav: Providers
network: true
overview: 'Violux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, UV-C Disinfection, Smart Home, and Hardware.


  Violux''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Violux Domain Security
  slug: violux-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: violux
tags:
- Company
- Consumer Electronics
- UV-C Disinfection
- Smart Home
- Hardware
- Health
website: https://www.violux.com/
---
