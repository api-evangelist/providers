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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.ecosoulhome.com/
- group: agent
  href: https://artifacts.apis.io/ecosoul/mcp/ecosoul-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ecosoul-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ecosoul/llms/ecosoul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecosoul-llms.txt
- group: agent
  href: https://artifacts.apis.io/ecosoul/well-known/ecosoul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecosoul-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ecosoul/authentication/ecosoul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecosoul-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ecosoul/scopes/ecosoul-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ecosoul-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ecosoul/security/ecosoul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecosoul-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ecosoulhome.com/blogs/sustainable-living
- group: operate
  title: ''
  type: Support
  url: https://www.ecosoulhome.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.ecosoulhome.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.ecosoulhome.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecosoulhome.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ecosoulhome.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/ecosoul/terms/ecosoul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ecosoul-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ecosoul/privacy/ecosoul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecosoul-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecosoul/eligibility/ecosoul-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ecosoul-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ecosoul/ai-preferences/ecosoul-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ecosoul-ai-preferences.yml
created: '2026-07-17'
description: 'EcoSoul Home is a direct-to-consumer sustainable home-essentials brand selling compostable and eco-friendly tableware — plates, bowls, hot cups, cutlery, napkins, bagasse and areca-leaf products — plus everyday household goods made from renewable materials. The brand sells online through its Shopify storefront (and via major retail marketplaces) with the mission of replacing single-use plastic in the home. Backed by Accel, EcoSoul was added to the API Evangelist network as a portfolio lead and enriched from its public agent-native commerce surface: a published /llms.txt (agents.md) instruction file, Shopify Customer Accounts OpenID Connect for authentication, and a Universal Commerce Protocol (UCP) MCP endpoint that lets buyer-approved AI shopping agents search the catalog, build carts, and complete checkout via Shop Pay, Google Pay, or card.'
image: https://www.ecosoulhome.com/cdn/shop/files/B1.webp?v=1755690792
layout: provider
mcp_servers:
- description: Remote MCP server at www.ecosoulhome.com over HTTP; 5 tools listed.
  name: EcoSoul Home MCP Server
  slug: ecosoul-home
modified: '2026-07-19'
name: EcoSoul Home
nav: Providers
network: true
overview: 'EcoSoul Home is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sustainability, Home Goods, and Compostable.


  EcoSoul Home''s developer surface includes authentication, engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 2
scopes:
- name: EcoSoul Home Scopes
  scope_count: 4
  slug: ecosoul-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecosoul/ecosoul-2026-08-07T164718.png
security:
- kind: authentication
  name: EcoSoul Home Authentication
  slug: ecosoul-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: EcoSoul Home Domain Security
  slug: ecosoul-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ecosoul
tags:
- Company
- Consumer
- Sustainability
- Home Goods
- Compostable
- Tableware
- Retail
- E-Commerce
- Shopify
- Agentic Commerce
website: https://www.ecosoulhome.com/
---
