---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: 'Agent-facing commerce surface for the wanelo.com storefront: a Universal Commerce Protocol (UCP) MCP endpoint for search/cart/checkout, Shopify Customer Account OAuth/OIDC, and unauthenticated Shopify'
  name: Wanelo Commerce (UCP)
  slug: wanelo-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://wanelo.com
- group: agent
  href: https://artifacts.apis.io/wanelo/llms/wanelo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wanelo-llms.txt
- group: agent
  href: https://artifacts.apis.io/wanelo/well-known/wanelo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wanelo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wanelo/mcp/wanelo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wanelo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wanelo/authentication/wanelo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wanelo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wanelo/scopes/wanelo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wanelo-scopes.yml
- group: design
  href: https://artifacts.apis.io/wanelo/conventions/wanelo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wanelo-conventions.yml
- group: design
  href: https://artifacts.apis.io/wanelo/conformance/wanelo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wanelo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wanelo/security/wanelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wanelo-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wanelo.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wanelo.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/wanelo/terms/wanelo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wanelo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wanelo/privacy/wanelo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wanelo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wanelo/eligibility/wanelo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wanelo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wanelo/ai-preferences/wanelo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wanelo-ai-preferences.yml
created: '2026-07-17'
description: wanelo ("The intelligent everything store") is an AI-powered shopping storefront offering natural-language and visual product discovery, personalized recommendations, and a buy-for-me assistant, built on Shopify. It exposes an agent-commerce surface via the Universal Commerce Protocol (UCP, ucp.dev) with a hosted MCP endpoint for catalog search, cart, and buyer-approved checkout, plus Shopify Customer Account OAuth/OpenID Connect and a published /llms.txt (mirroring /agents.md). Originally a social-shopping product backed by Slow Ventures, wanelo.com now operates as an agent-ready commerce store. Read-only catalog browsing (products/collections/search JSON) requires no authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wanelo.png
layout: provider
mcp_servers:
- description: Wanelo's storefront exposes an agent-facing commerce MCP server via the Universal Commerce Protocol (UCP, ucp.dev). The store is built on Shopify; the MCP transport lets buyer agents search the catalo
  name: wanelo MCP Server
  slug: wanelo-ucp-shopping
modified: '2026-07-21'
name: wanelo
nav: Providers
network: true
overview: 'wanelo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopping, E-Commerce, Retail, and Commerce.


  wanelo''s developer surface includes authentication and 14 more developer resources.'
random_paper: 6
scopes:
- name: wanelo Scopes
  scope_count: 4
  slug: wanelo-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wanelo/wanelo-2026-09-02T170427.png
security:
- kind: authentication
  name: wanelo Authentication
  slug: wanelo-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: wanelo Domain Security
  slug: wanelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wanelo
tags:
- Company
- Shopping
- E-Commerce
- Retail
- Commerce
- Agentic Commerce
- MCP
- Shopify
- Artificial Intelligence
website: https://wanelo.com
---
