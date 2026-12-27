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
- description: 'Agent-driven shopping surface on the uppercase storefront implementing the Universal Commerce Protocol over MCP: discover via /.well-known/ucp, then search_catalog, create_cart, create_checkout, updat'
  name: Uppercase Storefront Agent Commerce (UCP/MCP)
  slug: uppercase-storefront-agent-commerce-ucpmcp
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://uppercase.co.in/blogs/blogs.atom
- group: company
  title: ''
  type: Website
  url: https://uppercase.co.in/
- group: company
  title: ''
  type: Blog
  url: https://uppercase.co.in/blogs/blogs
- group: operate
  title: ''
  type: Support
  url: https://uppercase.co.in/pages/complaint-form
- group: start
  title: ''
  type: Login
  url: https://uppercase.co.in/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uppercase.co.in/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uppercase.co.in/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/uppercase/mcp/uppercase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uppercase-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uppercase/llms/uppercase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uppercase-llms.txt
- group: agent
  href: https://artifacts.apis.io/uppercase/well-known/uppercase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uppercase-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uppercase/authentication/uppercase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uppercase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uppercase/scopes/uppercase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uppercase-scopes.yml
- group: design
  href: https://artifacts.apis.io/uppercase/conformance/uppercase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uppercase-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uppercase/security/uppercase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uppercase-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uppercase/terms/uppercase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uppercase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uppercase/privacy/uppercase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uppercase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uppercase/eligibility/uppercase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uppercase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uppercase/ai-preferences/uppercase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uppercase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uppercase/data-license/uppercase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uppercase-data-license.yml
created: '2026-07-17'
description: 'Uppercase is an Accel-backed, design-first and environmentally sensitive Indian travel-gear brand selling backpacks, trolley bags, duffles, messenger and sling bags direct-to-consumer at uppercase.co.in. The Shopify-powered storefront is notably agent-ready: it publishes /llms.txt and /agents.md agent instructions, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live MCP shopping endpoint at /api/ucp/mcp (catalog search, cart, checkout with buyer-approved payment), OIDC/OAuth 2.0 customer authentication, and unauthenticated product/collection JSON for read-only agents.'
image: https://uppercase.co.in/cdn/shop/files/uc_web_logo.svg
layout: provider
mcp_servers:
- description: 'The uppercase storefront (Shopify) publishes a live agent-commerce surface via the Universal Commerce Protocol (UCP): the merchant profile at /.well-known/ucp advertises a dev.ucp.shopping service wit'
  name: Uppercase MCP Server
  slug: uppercase-storefront-ucp
modified: '2026-10-06'
name: Uppercase
nav: Providers
network: true
overview: 'Uppercase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Luggage, and Backpacks.


  Uppercase''s developer surface includes engineering blog, support, authentication, and 16 more developer resources.'
random_paper: 8
scopes:
- name: Uppercase Scopes
  scope_count: 4
  slug: uppercase-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 24.0
  provenance:
    conformance: first-party
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/uppercase/uppercase-2026-09-02T165053.png
security:
- kind: authentication
  name: Uppercase Authentication
  slug: uppercase-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Uppercase Domain Security
  slug: uppercase-domain-security
  summary_line: TLSv1.3 · HSTS
slug: uppercase
tags:
- Company
- Consumer
- Travel
- Luggage
- Backpacks
- E-Commerce
- Retail
- Sustainability
- Agentic Commerce
website: https://uppercase.co.in/
---
