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
api_count: 1
apis:
- description: The Universal Commerce Protocol (UCP) endpoint served on the Vendah Shopify storefront and advertised in its own agents.md and /.well-known/ucp profile. It exposes the dev.ucp.shopping and dev.ucp.com
  name: Vendah UCP Commerce MCP API
  slug: vendah-ucp-commerce-mcp-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/vendah/llms/vendah-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendah-llms.txt
- group: agent
  href: https://artifacts.apis.io/vendah/well-known/vendah-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vendah-well-known.yml
- group: other
  href: https://artifacts.apis.io/vendah/hosts/vendah-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vendah-hosts.yml
- group: build
  href: https://artifacts.apis.io/vendah/integrations/vendah-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vendah-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vendah/vendors/vendah-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vendah-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vendah/security/vendah-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendah-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendah.com.br/
- group: company
  title: ''
  type: Blog
  url: https://vendah.com.br/blogs/vendah
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendah.com.br/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendah.com.br/pages/termos-e-condicoes
- group: start
  title: ''
  type: SignUp
  url: https://web.vendah.com.br/cadastro/inicio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vendah
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@vendahbr
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/vendah.oficial/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vendah.com.br/policies/privacy-policy
created: '2026-12-24'
description: Vendah (Vendah Atividades de Internet Ltda., Sao Paulo, founded 2021, backed by Y Combinator) is a Brazilian social-selling and direct-sales platform that connects digital health and beauty brands with a network of independent resellers who sell to end consumers, with free reseller signup, installment payments and WhatsApp support. Vendah does not run a public developer program; its Shopify storefront at vendah.com.br advertises a Universal Commerce Protocol MCP endpoint for agent-driven catalog search, cart and checkout in its agents.md and /.well-known/ucp.
image: https://lp.vendah.com.br/home/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at vendah.com.br over streamable HTTP; 14 tools listed.
  name: Vendah MCP Server
  slug: universal-commerce
modified: '2026-12-24'
name: Vendah
nav: Providers
network: true
overview: 'Vendah is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Direct Sales, Social Selling, Beauty, and E-Commerce.


  Vendah''s developer surface includes engineering blog, signup flow, YouTube channel, and 12 more developer resources.'
plans:
- name: Vendah Plans Pricing
  plan_count: 0
  slug: vendah-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Vendah Rate Limits
  slug: vendah-rate-limits
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vendah Domain Security
  slug: vendah-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vendah
tags:
- Company
- Direct Sales
- Social Selling
- Beauty
- E-Commerce
- Brazil
- MCP
- Agentic Commerce
website: https://vendah.com.br/
---
