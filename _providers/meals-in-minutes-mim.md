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
  type: Website
  url: https://mealsinminutes.co
- group: company
  title: ''
  type: Blog
  url: https://mealsinminutes.co/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://mealsinminutes.co/pages/contact
- group: start
  title: ''
  type: Login
  url: https://mealsinminutes.co/account/login
- group: start
  title: ''
  type: SignUp
  url: https://mealsinminutes.co/account/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mealsinminutes.co/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mealsinminutes.co/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/meals-in-minutes-mim/mcp/meals-in-minutes-mim-mcp.yml
  title: Meals In Minutes UCP MCP
  type: MCPServer
  url: mcp/meals-in-minutes-mim-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meals-in-minutes-mim/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/meals-in-minutes-mim/llms/meals-in-minutes-mim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meals-in-minutes-mim-llms.txt
- group: agent
  href: https://artifacts.apis.io/meals-in-minutes-mim/well-known/meals-in-minutes-mim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meals-in-minutes-mim-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meals-in-minutes-mim/authentication/meals-in-minutes-mim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meals-in-minutes-mim-authentication.yml
- group: other
  href: https://artifacts.apis.io/meals-in-minutes-mim/well-known/meals-in-minutes-mim-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/meals-in-minutes-mim-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/meals-in-minutes-mim/scopes/meals-in-minutes-mim-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meals-in-minutes-mim-scopes.yml
- group: design
  href: https://artifacts.apis.io/meals-in-minutes-mim/conformance/meals-in-minutes-mim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meals-in-minutes-mim-conformance.yml
- group: auth
  href: https://artifacts.apis.io/meals-in-minutes-mim/security/meals-in-minutes-mim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meals-in-minutes-mim-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/meals-in-minutes-mim/terms/meals-in-minutes-mim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meals-in-minutes-mim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meals-in-minutes-mim/privacy/meals-in-minutes-mim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meals-in-minutes-mim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meals-in-minutes-mim/eligibility/meals-in-minutes-mim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meals-in-minutes-mim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meals-in-minutes-mim/ai-preferences/meals-in-minutes-mim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meals-in-minutes-mim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meals-in-minutes-mim/data-license/meals-in-minutes-mim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meals-in-minutes-mim-data-license.yml
created: '2026-07-17'
description: 'Meals In Minutes (MIM) is a direct-to-consumer healthy meal company that sells portioned, prepped, vacuum-packed meal components — mix-and-match proteins, bases, and sides — delivered to the customer''s door. The storefront at mealsinminutes.co runs on Shopify and is backed by 500 Global. While MIM publishes no bespoke developer API, its Shopify store natively exposes an agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a hosted MCP endpoint at /api/ucp/mcp for buyer-approved agent checkout, Shopify Customer Accounts OpenID Connect (with a customer-account-mcp-api scope), a published /llms.txt and /agents.md with agent instructions, and the standard Shopify storefront product/collection JSON endpoints. This profile captures that agent-facing surface for the API Evangelist network.'
image: https://mealsinminutes.co/cdn/shop/files/banner_1.png?v=1762865371
layout: provider
mcp_servers:
- description: Meals In Minutes runs on Shopify and natively exposes a Universal Commerce Protocol (UCP) agent-commerce surface. A hosted MCP server accepts JSON-RPC POSTs at https://mealsinminutes.co/api/ucp/mcp (C
  name: Meals In Minutes UCP MCP
  slug: meals-in-minutes-mim-ucp
modified: '2026-07-20'
name: Meals In Minutes, MIM
nav: Providers
network: true
overview: 'Meals In Minutes, MIM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Meal Delivery, E-Commerce, and Direct to Consumer.


  Meals In Minutes, MIM''s developer surface includes engineering blog, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 16
scopes:
- name: Meals In Minutes, MIM Scopes
  scope_count: 4
  slug: meals-in-minutes-mim-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 23.9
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
screenshot: https://apis.io/screenshots/meals-in-minutes-mim/meals-in-minutes-mim-2026-08-07T172302.png
security:
- kind: authentication
  name: Meals In Minutes, MIM Authentication
  slug: meals-in-minutes-mim-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Meals In Minutes, MIM Domain Security
  slug: meals-in-minutes-mim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meals-in-minutes-mim
tags:
- Company
- Food and Beverage
- Meal Delivery
- E-Commerce
- Direct to Consumer
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
website: https://mealsinminutes.co
---
