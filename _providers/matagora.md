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
  href: https://artifacts.apis.io/matagora/llms/matagora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matagora-llms.txt
- group: agent
  href: https://artifacts.apis.io/matagora/mcp/matagora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matagora-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matagora/well-known/matagora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matagora-well-known.yml
- group: other
  href: https://artifacts.apis.io/matagora/hosts/matagora-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matagora-hosts.yml
- group: other
  href: https://artifacts.apis.io/matagora/vendors/matagora-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matagora-vendors.yml
- group: auth
  href: https://artifacts.apis.io/matagora/security/matagora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matagora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.matagora.com
- group: company
  title: ''
  type: Blog
  url: https://matagora.com/blogs/matagora-blog
- group: operate
  title: ''
  type: Support
  url: https://matagora.com/pages/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matagora.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matagora.com/policies/terms-of-service
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.matagora.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Matagora is a Shopify migration and ecommerce services firm — a Top 1% Shopify Partner, Y Combinator–backed — that moves independent retailers' point-of-sale and ecommerce stores from platforms such as Lightspeed, Square, WooCommerce, Magento and BigCommerce onto Shopify POS and Shopify Plus, pairing data migration and POS setup with staff training, custom workflow configuration, growth, design and fractional ecommerce-manager services.
image: https://matagora.com/cdn/shop/files/matagora-logo-transparent-green_2.png?v=1769184117
layout: provider
mcp_servers:
- description: Remote MCP server at matagora.com over streamable HTTP; 14 tools listed.
  name: Matagora Inc. MCP Server
  slug: universal-commerce
modified: '2026-12-24'
name: Matagora Inc.
nav: Providers
network: true
overview: 'Matagora Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, E-Commerce, Migration, Point-of-Sale, and Retail.


  Matagora Inc.''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Matagora Inc. Domain Security
  slug: matagora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matagora
tags:
- Shopify
- E-Commerce
- Migration
- Point-of-Sale
- Retail
- Shopify Plus
- Consulting
website: https://www.matagora.com
---
