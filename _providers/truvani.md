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
  href: https://artifacts.apis.io/truvani/llms/truvani-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truvani-llms.txt
- group: agent
  href: https://artifacts.apis.io/truvani/mcp/truvani-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truvani-mcp.yml
- group: agent
  href: https://artifacts.apis.io/truvani/well-known/truvani-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truvani-well-known.yml
- group: other
  href: https://artifacts.apis.io/truvani/hosts/truvani-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/truvani-hosts.yml
- group: other
  href: https://artifacts.apis.io/truvani/vendors/truvani-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/truvani-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://shop.truvani.com/account/login
- group: auth
  href: https://artifacts.apis.io/truvani/security/truvani-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truvani-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truvani.com/
- group: company
  title: ''
  type: About
  url: https://www.truvani.com/about
- group: operate
  title: ''
  type: Support
  url: https://faq.truvani.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.truvani.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truvani.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truvani.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Truvani operates no API of its own; the only machine-readable surfaces under its hostname are Shopify platform endpoints on shop.truvani.com (Storefront GraphQL at /api/graphql, the Shopify storefront MCP at /api/mcp, and an OAuth protected-resource document whose authorization server is shopify.com/authentication/25383594), while api.truvani.com does not resolve and the site links no docs or developer portal.
  evidence:
  - status: 200
    url: https://shop.truvani.com/
  - status: 200
    url: https://shop.truvani.com/api/graphql
  - status: 200
    url: https://shop.truvani.com/.well-known/oauth-protected-resource
  - status: 200
    url: https://www.truvani.com/
  reason: tenant-only
  state: none
created: '2026-12-24'
description: Truvani (Truvani Inc, d/b/a TRUVANI) is a US consumer health and food brand co-founded by food activist Vani Hari that sells plant-based and whey protein powders, collagen peptides, electrolytes, creatine, The Only Bar and other supplements made without added chemicals, under the mission 'Products without toxins. Labels without lies.' It sells direct-to-consumer through its Shopify storefront with subscriptions, plus wholesale and retail store distribution. No public developer API, documentation or developer portal is published.
image: https://cdn.shopify.com/s/files/1/2538/3594/files/logo-header.png?v=1614715034
layout: provider
mcp_servers:
- description: Truvani does not build or publish an API of its own. Its Shopify storefront (shop.truvani.com) advertises a Universal Commerce Protocol (UCP) MCP endpoint in its own llms.txt and in its /.well-known/u
  name: Truvani storefront MCP server (Shopify UCP)
  slug: truvani-storefront-mcp-server-shopify-ucp
modified: '2026-12-24'
name: Truvani
nav: Providers
network: true
overview: 'Truvani is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Goods, Dietary Supplements, Protein Powder, and Health and Wellness.


  Truvani''s developer surface includes support and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.8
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
    developer_ergonomics: 4.7
    discoverability: 58.3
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
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Truvani Domain Security
  slug: truvani-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truvani
tags:
- Company
- Consumer Goods
- Dietary Supplements
- Protein Powder
- Health and Wellness
- Food
- E-Commerce
website: https://www.truvani.com/
---
