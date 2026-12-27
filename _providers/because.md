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
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://becausemarket.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://becausemarket.com
- group: company
  title: ''
  type: Blog
  url: https://becausemarket.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://becausemarket.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://becausemarket.com/pages/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://becausemarket.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://becausemarket.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://becausemarket.com/account/register
- group: start
  title: ''
  type: Login
  url: https://becausemarket.com/account/login
- group: agent
  href: https://artifacts.apis.io/because/mcp/because-mcp.yml
  title: Because UCP shopping MCP
  type: MCPServer
  url: mcp/because-mcp.yml
- group: agent
  href: https://artifacts.apis.io/because/llms/because-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/because-llms.txt
- group: agent
  href: https://artifacts.apis.io/because/skills/_index.yml
  title: Because agent instructions (UCP commerce)
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/because/well-known/because-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/because-well-known.yml
- group: auth
  href: https://artifacts.apis.io/because/authentication/because-authentication.yml
  title: ''
  type: Authentication
  url: authentication/because-authentication.yml
- group: auth
  href: https://artifacts.apis.io/because/scopes/because-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/because-scopes.yml
- group: design
  href: https://artifacts.apis.io/because/conformance/because-conformance.yml
  title: ''
  type: Conformance
  url: conformance/because-conformance.yml
- group: auth
  href: https://artifacts.apis.io/because/security/because-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/because-domain-security.yml
- group: other
  href: https://artifacts.apis.io/because/privacy/because-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/because-privacy-policy.yml
created: '2026-07-17'
description: 'Because (Because Market) is a direct-to-consumer retail brand selling bladder protection, incontinence products, skincare, supplements and other everyday health essentials for older adults, trusted by over one million customers and also distributed through Walmart, CVS, Amazon and Target. The storefront runs on Shopify at becausemarket.com and exposes a modern agentic-commerce surface: a published llms.txt / agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a hosted MCP shopping endpoint, and Shopify Customer Account OIDC. Surfaced as an Index Ventures portfolio company and profiled by the API Evangelist enrichment pipeline. It has no separately published first-party developer API; agents transact via the UCP shopping service with human approval required at payment.'
image: https://becausemarket.com/cdn/shop/files/logo_0dbfcfd7-0598-4066-b687-a768edfab4ca.webp?crop=center&height=1200&v=1669043821&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at becausemarket.com over HTTP; 5 tools listed.
  name: Because UCP shopping MCP
  slug: because-ucp-shopping
modified: '2026-10-06'
name: Because
nav: Providers
network: true
overview: 'Because is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Health, and Incontinence.


  Because''s developer surface includes engineering blog, support, signup flow, authentication, and 14 more developer resources.'
random_paper: 8
scopes:
- name: Because Scopes
  scope_count: 4
  slug: because-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 12.1
      score: 25.2
      weight: 0.15
    base: 19.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/because/because-2026-08-07T162251.png
security:
- kind: authentication
  name: Because Authentication
  slug: because-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Because Domain Security
  slug: because-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: because
tags:
- Company
- Retail
- E-Commerce
- Health
- Incontinence
- Senior Care
- Agentic Commerce
- Shopify
website: https://becausemarket.com
---
