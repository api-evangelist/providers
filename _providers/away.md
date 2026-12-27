---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-driven commerce surface for the Away storefront implementing the Universal Commerce Protocol (dev.ucp.shopping) over an MCP endpoint, with catalog search, cart, checkout, fulfillment, discount, '
  name: Away Agent Commerce (UCP / MCP)
  slug: away-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.awaytravel.com/blogs/the-away-pages
- group: company
  title: ''
  type: BlogRSS
  url: https://www.awaytravel.com/blogs/the-away-pages.atom
- group: auth
  href: https://artifacts.apis.io/away/security/away-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/away-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.awaytravel.com
- group: agent
  href: https://artifacts.apis.io/away/mcp/away-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/away-mcp.yml
- group: agent
  href: https://artifacts.apis.io/away/well-known/away-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/away-well-known.yml
- group: agent
  href: https://artifacts.apis.io/away/llms/away-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/away-llms.txt
- group: agent
  href: https://artifacts.apis.io/away/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/away/authentication/away-authentication.yml
  title: ''
  type: Authentication
  url: authentication/away-authentication.yml
- group: auth
  href: https://artifacts.apis.io/away/scopes/away-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/away-scopes.yml
- group: design
  href: https://artifacts.apis.io/away/conformance/away-conformance.yml
  title: ''
  type: Conformance
  url: conformance/away-conformance.yml
- group: start
  title: ''
  type: Login
  url: https://accounts.awaytravel.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awaytravel.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.awaytravel.com/policies/terms-of-service
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.awaytravel.com/policies/refund-policy
created: '2026-07-17'
description: 'Away (Away: Built for modern travel) is a direct-to-consumer travel and lifestyle brand that designs and sells thoughtfully engineered suitcases, bags, and travel accessories built for modern travel. Its storefront at awaytravel.com runs on Shopify and is agent-commerce ready: it publishes an /llms.txt and /agents.md with agent instructions, implements the Universal Commerce Protocol (UCP, ucp.dev) service dev.ucp.shopping over a Model Context Protocol (MCP) endpoint for buyer-approved catalog search, cart, and checkout, and exposes Shopify Customer Account OpenID Connect authentication. Surfaced in the API Evangelist network as a portfolio company of Accel, Battery Ventures, and Forerunner Ventures; enriched from its live public discovery surfaces.'
image: http://www.awaytravel.com/cdn/shop/files/12EVER25_Ecomm-HPH-Desktop-1_9936be52-b9e2-4e19-985f-78aa1d091f3a.jpg?v=1771448528
layout: provider
mcp_servers:
- description: Away's storefront exposes an agent-commerce MCP endpoint implementing the Universal Commerce Protocol (UCP, ucp.dev) service dev.ucp.shopping. Agents discover it via /.well-known/ucp and /llms.txt. Ch
  name: Away MCP Server
  slug: away-ucp-shopping
modified: '2026-10-06'
name: Away
nav: Providers
network: true
overview: 'Away is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Retail, and E-Commerce.


  Away''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
random_paper: 34
scopes:
- name: Away Scopes
  scope_count: 4
  slug: away-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 19.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/away/away-2026-08-07T162033.png
security:
- kind: authentication
  name: Away Authentication
  slug: away-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Away Domain Security
  slug: away-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: away
tags:
- Company
- Consumer
- Travel
- Retail
- E-Commerce
- Luggage
- Agentic Commerce
- Shopify
- MCP
website: http://www.awaytravel.com
---
