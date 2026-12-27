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
api_count: 1
apis:
- description: Live hosted Shopify Storefront MCP server on the Function of Beauty domain, exposing product catalog search, cart management, store policy/FAQ lookup, and product detail tools over JSON-RPC 2.0.
  name: Function of Beauty Storefront MCP
  slug: function-of-beauty-storefront-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://functionofbeauty.com/blogs/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://functionofbeauty.com/blogs/blog.atom
- group: company
  title: ''
  type: Website
  url: https://functionofbeauty.com/
- group: operate
  title: ''
  type: Support
  url: https://functionofbeauty.com/pages/faq
- group: operate
  title: ''
  type: Support
  url: https://functionofbeauty.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://functionofbeauty.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://functionofbeauty.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://functionofbeauty.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://functionofbeauty.com/account/register
- group: start
  title: ''
  type: Login
  url: https://functionofbeauty.com/account/login
- group: agent
  href: https://artifacts.apis.io/function-of-beauty/mcp/function-of-beauty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/function-of-beauty-mcp.yml
- group: agent
  href: https://artifacts.apis.io/function-of-beauty/well-known/function-of-beauty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/function-of-beauty-well-known.yml
- group: auth
  href: https://artifacts.apis.io/function-of-beauty/authentication/function-of-beauty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/function-of-beauty-authentication.yml
- group: auth
  href: https://artifacts.apis.io/function-of-beauty/scopes/function-of-beauty-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/function-of-beauty-scopes.yml
- group: auth
  href: https://artifacts.apis.io/function-of-beauty/security/function-of-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/function-of-beauty-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/function-of-beauty/llms/function-of-beauty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/function-of-beauty-llms.txt
- group: commercial
  href: https://artifacts.apis.io/function-of-beauty/terms/function-of-beauty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/function-of-beauty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/function-of-beauty/eligibility/function-of-beauty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/function-of-beauty-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/function-of-beauty/ai-preferences/function-of-beauty-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/function-of-beauty-ai-preferences.yml
created: '2026-07-17'
description: 'Function of Beauty is a direct-to-consumer beauty and personal-care brand built around personalization, best known for quiz-driven customizable hair care (shampoo and conditioner) and skin and body products formulated to an individual profile. The company sells online through a Shopify-hosted storefront. Its customer-facing programmatic surface is therefore the Shopify commerce platform: a live hosted Storefront MCP server at /api/mcp (product search, cart, policies, product details) and the Shopify Customer Account API exposed through OpenID Connect discovery on the company domain. Function of Beauty was added to the API Evangelist network as a GGV Capital portfolio company and enriched from its public discovery surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/function-of-beauty.png
layout: provider
mcp_servers:
- description: Remote MCP server at functionofbeauty.com over HTTP; 5 tools listed.
  name: Function of Beauty MCP Server
  slug: function-of-beauty-storefront
modified: '2026-10-06'
name: Function of Beauty
nav: Providers
network: true
overview: 'Function of Beauty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Beauty, Personal Care, and Personalization.


  Function of Beauty''s developer surface includes engineering blog, support, signup flow, authentication, and 15 more developer resources.'
random_paper: 23
scopes:
- name: Function of Beauty Scopes
  scope_count: 4
  slug: function-of-beauty-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 18.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 19.9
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
screenshot: https://apis.io/screenshots/function-of-beauty/function-of-beauty-2026-08-07T165515.png
security:
- kind: authentication
  name: Function of Beauty Authentication
  slug: function-of-beauty-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Function of Beauty Domain Security
  slug: function-of-beauty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: function-of-beauty
tags:
- Company
- Consumer
- Beauty
- Personal Care
- Personalization
- E-Commerce
- Shopify
- Direct to Consumer
- MCP
website: https://functionofbeauty.com/
---
