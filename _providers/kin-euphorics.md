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
    agentic_access: unknown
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Kin Euphorics Shopify storefront agent-commerce surface. Its UCP discovery document (/.well-known/ucp) advertises a Universal Commerce Protocol shopping service over MCP transport, supporting cata
  name: Kin Euphorics Storefront (UCP / MCP)
  slug: kin-euphorics-storefront
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/kin-euphorics/security/kin-euphorics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kin-euphorics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kineuphorics.com/
- group: start
  title: Website
  type: DeveloperPortal
  url: https://www.kineuphorics.com
- group: start
  title: Storefront
  type: Portal
  url: https://www.kineuphorics.com
- group: start
  title: Customer Account Login
  type: Login
  url: https://account.kineuphorics.com
- group: start
  title: Customer Account Sign Up
  type: SignUp
  url: https://account.kineuphorics.com
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.kineuphorics.com/policies/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.kineuphorics.com/policies/privacy-policy
- group: agent
  title: Agent Instructions (agents.md)
  type: AgenticAccess
  url: https://www.kineuphorics.com/agents.md
- group: agent
  href: https://artifacts.apis.io/kin-euphorics/mcp/kin-euphorics-mcp.yml
  title: UCP / MCP Shopping Server
  type: MCPServer
  url: mcp/kin-euphorics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kin-euphorics/well-known/kin-euphorics-well-known.yml
  title: Well-Known Discovery Index
  type: WellKnown
  url: well-known/kin-euphorics-well-known.yml
- group: other
  href: https://artifacts.apis.io/kin-euphorics/well-known/kin-euphorics-openid-configuration.json
  title: OpenID Connect Configuration
  type: OpenIDConnect
  url: well-known/kin-euphorics-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/kin-euphorics/authentication/kin-euphorics-authentication.yml
  title: Authentication Profile
  type: Authentication
  url: authentication/kin-euphorics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kin-euphorics/scopes/kin-euphorics-scopes.yml
  title: OAuth Scopes
  type: OAuthScopes
  url: scopes/kin-euphorics-scopes.yml
- group: auth
  href: https://artifacts.apis.io/kin-euphorics/security/kin-euphorics-domain-security.yml
  title: Domain Security
  type: DomainSecurity
  url: security/kin-euphorics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kin-euphorics/llms/kin-euphorics-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/kin-euphorics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kin-euphorics/terms/kin-euphorics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kin-euphorics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kin-euphorics/privacy/kin-euphorics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kin-euphorics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kin-euphorics/eligibility/kin-euphorics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kin-euphorics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kin-euphorics/data-license/kin-euphorics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kin-euphorics-data-license.yml
created: '2026-07-17'
description: 'Kin Euphorics is a non-alcoholic functional beverage company that makes "euphorics" — botanical drinks blending adaptogens, nootropics, and botanics formulated to lift mood, ease stress, and offer a social alternative to alcohol. Co-founded by Jen Batchelor and Bella Hadid, the brand sells ready-to-drink and mixable products such as Kin Spritz, Dream Light, Lightwave, and High Rhode direct to consumers through a Shopify storefront. That storefront exposes a modern agent-commerce surface: a UCP (Universal Commerce Protocol) discovery document advertising an MCP shopping endpoint for catalog search, cart, and checkout, alongside Shopify customer-account OpenID Connect for authentication and Google Pay / Shop Pay payment handlers.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kin-euphorics.png
layout: provider
mcp_servers:
- description: Remote MCP server at kin-cocktails.myshopify.com over HTTP.
  name: UCP / MCP Shopping Server
  slug: kin-euphorics-shopping
modified: '2026-07-19'
name: Kin Euphorics
nav: Providers
network: true
overview: 'Kin Euphorics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Non-Alcoholic, Functional Beverage, and Adaptogens.


  Kin Euphorics'' developer surface includes developer portal, signup flow, authentication, and 17 more developer resources.'
random_paper: 25
scopes:
- name: Kin Euphorics Scopes
  scope_count: 4
  slug: kin-euphorics-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 23.0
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
screenshot: https://apis.io/screenshots/kin-euphorics/kin-euphorics-2026-08-07T171224.png
security:
- kind: authentication
  name: Kin Euphorics Authentication
  slug: kin-euphorics-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Kin Euphorics Domain Security
  slug: kin-euphorics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kin-euphorics
tags:
- Company
- Beverages
- Non-Alcoholic
- Functional Beverage
- Adaptogens
- Nootropics
- Consumer Packaged Goods
- E-Commerce
- Shopify
- Direct to Consumer
- Agentic Commerce
- Universal Commerce Protocol
- MCP
website: https://www.kineuphorics.com/
---
