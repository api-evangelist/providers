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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lmk-today/llms/lmk-today-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lmk-today-llms.txt
- group: agent
  href: https://artifacts.apis.io/lmk-today/mcp/lmk-today-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lmk-today-mcp.yml
- group: other
  href: https://artifacts.apis.io/lmk-today/hosts/lmk-today-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lmk-today-hosts.yml
- group: other
  href: https://artifacts.apis.io/lmk-today/vendors/lmk-today-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lmk-today-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lmk.today/terms
- group: operate
  title: ''
  type: Support
  url: https://lmk.today/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lmk.today/privacy
- group: start
  title: ''
  type: Login
  url: https://lmk.today/auth/login
- group: company
  title: ''
  type: Blog
  url: https://blog.lmk.today/
- group: auth
  href: https://artifacts.apis.io/lmk-today/security/lmk-today-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lmk-today-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lmk.today/
created: '2026-11-17'
description: LMK.today is a universal wishlist and price‑tracker platform that lets users create and share wishlists, track price changes across major retailers, and discover deals. It offers AI‑powered gift‑exchange tools, browser extensions, and affiliate links that earn commissions for the service. Operated by LMK Labs, LLC, the site aggregates products from Amazon, Best Buy, Macy’s and others, providing curated collections, holiday guides, and price‑watch alerts for shoppers.
image: https://lmk.today/images/marketing/1.png
layout: provider
mcp_servers:
- description: Remote MCP server at lmk.today.
  name: LMK.today MCP Server
  slug: lmk-today-mcp-yml
modified: '2026-11-17'
name: LMK.today
nav: Providers
network: true
overview: 'LMK.today is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wishlist, Price-Tracker, E-Commerce, Affiliates, and AI-Extension.


  LMK.today''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lmk-today/lmk-today-2026-12-08T225047.png
security:
- kind: domain-security
  name: LMK.today Domain Security
  slug: lmk-today-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lmk-today
tags:
- Wishlist
- Price-Tracker
- E-Commerce
- Affiliates
- AI-Extension
website: https://lmk.today/
---
