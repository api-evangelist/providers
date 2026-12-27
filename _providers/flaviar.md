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
api_count: 1
apis:
- description: 'Flaviar''s Shopify storefront exposes an agent-driven commerce surface built on the Universal Commerce Protocol (ucp.dev): a discovery document at /.well-known/ucp and a hosted MCP endpoint for catalog'
  name: Flaviar Agent Commerce (UCP + MCP)
  slug: flaviar-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://flaviar.com/blogs/flaviar-times
- group: company
  title: ''
  type: BlogRSS
  url: https://flaviar.com/blogs/flaviar-times.atom
- group: auth
  href: https://artifacts.apis.io/flaviar/security/flaviar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flaviar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flaviar.com
- group: docs
  title: ''
  type: Documentation
  url: https://flaviar.com/llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://flaviar.com/account/login
- group: start
  title: ''
  type: Login
  url: https://flaviar.com/account/login
- group: commercial
  title: ''
  type: Pricing
  url: https://flaviar.com/pages/flaviar-black-membership
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flaviar.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flaviar.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://flaviar.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://flaviar.com/policies/shipping-policy
- group: agent
  href: https://artifacts.apis.io/flaviar/mcp/flaviar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flaviar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flaviar/llms/flaviar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flaviar-llms.txt
- group: agent
  href: https://artifacts.apis.io/flaviar/well-known/flaviar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flaviar-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flaviar/authentication/flaviar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flaviar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flaviar/scopes/flaviar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flaviar-scopes.yml
- group: design
  href: https://artifacts.apis.io/flaviar/conventions/flaviar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flaviar-conventions.yml
- group: design
  href: https://artifacts.apis.io/flaviar/conformance/flaviar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flaviar-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/flaviar/terms/flaviar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flaviar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flaviar/privacy/flaviar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flaviar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flaviar/eligibility/flaviar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flaviar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flaviar/ai-preferences/flaviar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flaviar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flaviar/data-license/flaviar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flaviar-data-license.yml
created: '2026-07-17'
description: 'Flaviar is an online spirits retailer and members club for whiskey, tequila, rum, gin and other premium spirits, offering curated tasting boxes, full-size bottles, and a subscription membership. Its direct-to-consumer storefront runs on Shopify and exposes a modern agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile and hosted MCP shopping endpoint, an llms.txt / agents.md agent-instruction document, and Shopify Customer Account authentication via OAuth 2.0 + OpenID Connect. This profile was added to the API Evangelist network as a portfolio lead and enriched from Flaviar''s live public discovery documents.'
image: https://flaviar.com/cdn/shop/files/image_29.png?v=1694778656
layout: provider
mcp_servers:
- description: Remote MCP server at flaviar.com.
  name: Flaviar MCP Server
  slug: flaviar-mcp-yml
modified: '2026-10-06'
name: Flaviar
nav: Providers
network: true
overview: 'Flaviar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spirits, Whiskey, E-Commerce, and Retail.


  Flaviar''s developer surface includes engineering blog, documentation, signup flow, pricing, authentication, and 19 more developer resources.'
random_paper: 21
scopes:
- name: Flaviar Scopes
  scope_count: 4
  slug: flaviar-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 26.0
  provenance:
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/flaviar/flaviar-2026-08-07T165347.png
security:
- kind: authentication
  name: Flaviar Authentication
  slug: flaviar-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Flaviar Domain Security
  slug: flaviar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flaviar
tags:
- Company
- Spirits
- Whiskey
- E-Commerce
- Retail
- Beverages
- Subscription
- Agentic Commerce
- Shopify
website: https://flaviar.com
---
