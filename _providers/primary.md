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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.primary.com/blogs/using-our-words
- group: company
  title: ''
  type: BlogRSS
  url: https://www.primary.com/blogs/using-our-words.atom
- group: company
  title: ''
  type: Website
  url: https://www.primary.com
- group: agent
  href: https://artifacts.apis.io/primary/mcp/primary-mcp.yml
  title: Primary Shopify Storefront MCP
  type: MCPServer
  url: mcp/primary-mcp.yml
- group: agent
  href: https://artifacts.apis.io/primary/llms/primary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primary-llms.txt
- group: agent
  href: https://artifacts.apis.io/primary/well-known/primary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/primary-well-known.yml
- group: auth
  href: https://artifacts.apis.io/primary/authentication/primary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primary-authentication.yml
- group: auth
  href: https://artifacts.apis.io/primary/scopes/primary-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/primary-scopes.yml
- group: design
  href: https://artifacts.apis.io/primary/conformance/primary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/primary-conformance.yml
- group: auth
  href: https://artifacts.apis.io/primary/security/primary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primary-domain-security.yml
created: '2026-07-17'
description: 'Primary (Primary Kids, Inc.) is a direct-to-consumer children''s apparel brand selling simple, slogan-free, mix-and-match clothing "in all colors, for all kids" — babies through age 14, plus adult sizes, swimwear, school uniforms and licensed Sesame Street collaborations. The company operates a Shopify-hosted online store at primary.com and is a portfolio company of Homebrew. Primary has no first-party developer API, but its storefront is agent-accessible: it serves a live hosted Shopify Storefront MCP server (catalog search, product lookup, cart, checkout, policy/FAQ lookup) and exposes Shopify''s Customer Account API (OAuth2/OIDC) for customer-scoped operations, along with a published llms.txt agent-instructions document.'
image: https://www.primary.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.primary.com over HTTP; 5 tools listed.
  name: Primary Shopify Storefront MCP
  slug: storefront-renderer
modified: '2026-10-06'
name: Primary
nav: Providers
network: true
overview: 'Primary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Apparel.


  Primary''s developer surface includes engineering blog, authentication, and 8 more developer resources.'
random_paper: 12
scopes:
- name: Primary Scopes
  scope_count: 4
  slug: primary-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 10.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/primary/primary-2026-09-02T152008.png
security:
- kind: authentication
  name: Primary Authentication
  slug: primary-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Primary Domain Security
  slug: primary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: primary
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Apparel
- Children
- Shopify
- Agents
website: https://www.primary.com
---
