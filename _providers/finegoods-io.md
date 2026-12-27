---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote MCP server (streamable HTTP, no authentication) over the published Fine Goods gift catalog: gift search with recipient, occasion, product type, source and price filters, structured gi'
  name: Fine Goods Gift Catalog MCP
  slug: gift-catalog-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/finegoods-io/plans/finegoods-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finegoods-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finegoods-io/conventions/finegoods-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finegoods-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finegoods-io/authentication/finegoods-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finegoods-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/finegoods-io/llms/finegoods-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finegoods-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/finegoods-io/mcp/finegoods-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finegoods-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finegoods-io/well-known/finegoods-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finegoods-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/finegoods-io/hosts/finegoods-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finegoods-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/finegoods-io/integrations/finegoods-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/finegoods-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/finegoods-io/vendors/finegoods-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finegoods-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finegoods-io/security/finegoods-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finegoods-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finegoods.io/
- group: company
  title: ''
  type: Blog
  url: https://finegoods.io/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://finegoods.io/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://finegoods.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finegoods.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finegoods.io/terms/
- group: company
  title: ''
  type: About
  url: https://finegoods.io/about/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC59P66E6bz_eCCagITcusRA
- group: other
  title: ''
  type: X
  url: https://x.com/finegoods_io
created: '2026-12-25'
description: Fine Goods (formerly Personalized Gifts Guide) is an independent affiliate gift and stationery finder curated by Enigma, organizing personalized cards, invitations and gifts from Zazzle and Amazon by occasion, recipient, department and licensed brand. It publishes a free, read-only, no-key remote MCP server (Fine Goods Gift Catalog, listed in the official MCP Registry) for gift search, gift-brief matching, guides, holiday order-by dates and shipping-deadline checks, plus an llms.txt index, an MCP server card and a gift-brief JSON Schema. There is no checkout or purchase API.
image: https://finegoods.io/og/fine-goods-home.jpg
json_schemas:
- name: Gift Brief and Shortlist
  property_count: 0
  slug: finegoods-io-gift-brief-1.0
layout: provider
mcp_servers:
- description: Remote MCP server at finegoods.io; 10 tools listed.
  name: Fine Goods Gift Catalog MCP
  slug: fine-goods-catalog
modified: '2026-12-25'
name: Fine Goods
nav: Providers
network: true
overview: 'Fine Goods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gifts, E-Commerce, Affiliate Marketing, and MCP.


  Fine Goods'' developer surface includes authentication, engineering blog, documentation, pricing, YouTube channel, and 14 more developer resources.'
plans:
- name: Fine Goods Plans Pricing
  plan_count: 1
  slug: finegoods-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Fine Goods Rate Limits
  slug: finegoods-io-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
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
  name: Fine Goods Authentication
  slug: finegoods-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fine Goods Domain Security
  slug: finegoods-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: finegoods-io
tags:
- Company
- Gifts
- E-Commerce
- Affiliate Marketing
- MCP
- Personalization
- Shopping
website: https://finegoods.io/
---
