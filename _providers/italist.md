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
- description: Agent-native commerce surface for the Italist Shopify storefront — a Universal Commerce Protocol (UCP) merchant profile and a Model Context Protocol (MCP) shopping endpoint for catalog search, cart, a
  name: Italist Commerce (UCP / MCP)
  slug: italist-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://italist.com
- group: operate
  title: ''
  type: Support
  url: https://italist.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://italist.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://italist.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://italist.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://italist.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/italist/mcp/italist-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/italist-mcp.yml
- group: agent
  href: https://artifacts.apis.io/italist/llms/italist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/italist-llms.txt
- group: agent
  href: https://artifacts.apis.io/italist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/italist/well-known/italist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/italist-well-known.yml
- group: auth
  href: https://artifacts.apis.io/italist/authentication/italist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/italist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/italist/scopes/italist-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/italist-scopes.yml
- group: design
  href: https://artifacts.apis.io/italist/conventions/italist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/italist-conventions.yml
- group: design
  href: https://artifacts.apis.io/italist/conformance/italist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/italist-conformance.yml
- group: auth
  href: https://artifacts.apis.io/italist/security/italist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/italist-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/italist/terms/italist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/italist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/italist/privacy/italist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/italist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/italist/eligibility/italist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/italist-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/italist/data-license/italist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/italist-data-license.yml
created: '2026-07-17'
description: 'Italist is a luxury fashion e-commerce marketplace that ships designer apparel, shoes, bags, and accessories from Italy directly to shoppers worldwide, offering boutique inventory at Italian retail prices with duties and taxes handled at checkout. Originally surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a stub, italist.com now runs as a Shopify-hosted storefront that exposes a modern agent-native commerce surface: a published Universal Commerce Protocol (UCP) merchant profile, a Model Context Protocol (MCP) shopping endpoint, provider-published agents.md / llms.txt agent instructions, and Shopify Customer Account API authentication over OpenID Connect. This profile was enriched by the pipeline from live probes of the storefront''s public agent surface.'
image: https://italist.com/cdn/shop/files/1200_x_400_-_1_fcc31d9b-a5bb-4f2a-a3a6-baa1712f67d1.jpg?v=1776357993
layout: provider
mcp_servers:
- description: Remote MCP server at italist.com over HTTP; 5 tools listed.
  name: Italist MCP Server
  slug: italist-ucp-shopping
modified: '2026-07-19'
name: Italist
nav: Providers
network: true
overview: 'Italist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Fashion, and Luxury.


  Italist''s developer surface includes support, engineering blog, signup flow, authentication, and 15 more developer resources.'
random_paper: 2
scopes:
- name: Italist Scopes
  scope_count: 4
  slug: italist-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 22.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/italist/italist-2026-08-07T170928.png
security:
- kind: authentication
  name: Italist Authentication
  slug: italist-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Italist Domain Security
  slug: italist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: italist
tags:
- Company
- E-Commerce
- Retail
- Fashion
- Luxury
- Marketplace
- Shopify
- Agentic Commerce
- MCP
website: https://italist.com
---
