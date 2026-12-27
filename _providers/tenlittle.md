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
    mcp_server: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/tenlittle/security/tenlittle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenlittle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tenlittle/well-known/tenlittle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenlittle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tenlittle/authentication/tenlittle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenlittle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tenlittle/scopes/tenlittle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tenlittle-scopes.yml
- group: agent
  href: https://artifacts.apis.io/tenlittle/mcp/tenlittle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tenlittle-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://tenlittle.com/blogs/give-a-little
- group: operate
  title: ''
  type: Support
  url: https://tenlittle.com/pages/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenlittle.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenlittle.com/pages/privacy
- group: start
  title: ''
  type: Login
  url: https://tenlittle.com/account/login
- group: company
  title: ''
  type: Website
  url: https://tenlittle.com/
- group: commercial
  href: https://artifacts.apis.io/tenlittle/terms/tenlittle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenlittle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenlittle/privacy/tenlittle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenlittle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenlittle/eligibility/tenlittle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenlittle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tenlittle/ai-preferences/tenlittle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tenlittle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tenlittle/data-license/tenlittle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tenlittle-data-license.yml
created: '2026-07-17'
description: Ten Little is a direct-to-consumer children's footwear and essentials brand that designs healthy, non-toxic shoes for babies and kids. Its APMA-approved shoes use a proprietary TenForm Fit System — wide, foot-shaped toe boxes and flexible zero-drop soles grounded in medical and biomechanical research — to support natural movement and healthy foot development at every size and stage, and to accommodate AFO/SMO orthotics and braces. The brand sells online through a Shopify storefront and publishes no first-party developer API; the only API surfaces reachable on its domain are Shopify's platform-level Customer Account OIDC/OAuth and MCP endpoints.
image: https://tenlittle.com/cdn/shop/t/47/assets/social_preview_1024x.png
layout: provider
mcp_servers:
- description: Remote MCP server at shopify.com over HTTP.
  name: Ten Little MCP Server
  slug: shopify-customer-account-mcp
modified: '2026-07-21'
name: Ten Little
nav: Providers
network: true
overview: 'Ten Little is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Goods, and Children.


  Ten Little''s developer surface includes authentication, engineering blog, support, and 13 more developer resources.'
random_paper: 21
scopes:
- name: Ten Little Scopes
  scope_count: 4
  slug: tenlittle-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenlittle/tenlittle-2026-09-02T163102.png
security:
- kind: authentication
  name: Ten Little Authentication
  slug: tenlittle-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Ten Little Domain Security
  slug: tenlittle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tenlittle
tags:
- Company
- Retail
- E-Commerce
- Consumer Goods
- Children
- Footwear
- Direct to Consumer
- Shopify
website: https://tenlittle.com/
---
