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
- description: Agent-driven commerce surface for the Molekule storefront implementing the Universal Commerce Protocol over MCP. Agents discover capabilities at /.well-known/ucp, then search the catalog, build a cart
  name: Molekule Agent Commerce (UCP / MCP)
  slug: molekule-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://molekule.com/blogs/all
- group: company
  title: ''
  type: BlogRSS
  url: https://molekule.com/blogs/all.atom
- group: company
  title: ''
  type: Website
  url: https://molekule.com
- group: agent
  href: https://artifacts.apis.io/molekule/mcp/molekule-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/molekule-mcp.yml
- group: agent
  href: https://artifacts.apis.io/molekule/llms/molekule-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/molekule-llms.txt
- group: agent
  href: https://artifacts.apis.io/molekule/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/molekule/well-known/molekule-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/molekule-well-known.yml
- group: auth
  href: https://artifacts.apis.io/molekule/authentication/molekule-authentication.yml
  title: ''
  type: Authentication
  url: authentication/molekule-authentication.yml
- group: other
  href: https://artifacts.apis.io/molekule/well-known/molekule-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/molekule-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/molekule/scopes/molekule-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/molekule-scopes.yml
- group: design
  href: https://artifacts.apis.io/molekule/conformance/molekule-conformance.yml
  title: ''
  type: Conformance
  url: conformance/molekule-conformance.yml
- group: auth
  href: https://artifacts.apis.io/molekule/security/molekule-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/molekule-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://molekule.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://molekule.com/policies/terms-of-service
created: '2026-07-17'
description: 'Molekule is a consumer air-quality hardware company that makes FDA-cleared HEPA air purifiers for homes and businesses. It sells direct-to-consumer through molekule.com, a Shopify-hosted storefront. While Molekule does not publish a traditional developer API, its store exposes a live agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a Model Context Protocol (MCP) endpoint at /api/ucp/mcp for AI shopping agents, OpenID Connect buyer authentication via the Shopify Customer Account API, and published agent instructions at /agents.md and /llms.txt. This profile captures that machine-readable commerce surface for the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/molekule.png
layout: provider
mcp_servers:
- description: Molekule's storefront (a Shopify-hosted store) exposes a live agent-commerce MCP endpoint implementing the Universal Commerce Protocol (UCP). Agents discover capabilities via GET /.well-known/ucp, the
  name: Molekule MCP Server
  slug: molekule-ucp
modified: '2026-10-06'
name: Molekule
nav: Providers
network: true
overview: 'Molekule is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Air Quality, Consumer IoT, and E-Commerce.


  Molekule''s developer surface includes engineering blog, authentication, and 12 more developer resources.'
random_paper: 22
scopes:
- name: Molekule Scopes
  scope_count: 4
  slug: molekule-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 19.9
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/molekule/molekule-2026-08-07T184120.png
security:
- kind: authentication
  name: Molekule Authentication
  slug: molekule-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Molekule Domain Security
  slug: molekule-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: molekule
tags:
- Company
- Hardware
- Air Quality
- Consumer IoT
- E-Commerce
- Agentic Commerce
- MCP
- Shopify
website: https://molekule.com
---
