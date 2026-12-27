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
    consent_identity: signal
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-native commerce surface for the Ketone-IQ (HVMN) Shopify store: a Universal Commerce Protocol (UCP) merchant profile and live MCP endpoint for catalog search, cart, and buyer-approved checkout, '
  name: Ketone-IQ Agent Commerce (UCP)
  slug: ketone-iq-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://ketone.com/blogs/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ketone.com/blogs/blog.atom
- group: auth
  href: https://artifacts.apis.io/hvmn/security/hvmn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hvmn-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hvmn/llms/hvmn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hvmn-llms.txt
- group: agent
  href: https://artifacts.apis.io/hvmn/mcp/hvmn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hvmn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hvmn/well-known/hvmn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hvmn-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hvmn/authentication/hvmn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hvmn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hvmn/scopes/hvmn-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hvmn-scopes.yml
- group: design
  href: https://artifacts.apis.io/hvmn/conformance/hvmn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hvmn-conformance.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ketone.com/agents.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ketone.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ketone.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://account.ketone.com
- group: commercial
  title: ''
  type: Pricing
  url: https://ketone.com/collections/all
- group: company
  title: ''
  type: Website
  url: https://ketone.com
- group: commercial
  href: https://artifacts.apis.io/hvmn/terms/hvmn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hvmn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hvmn/eligibility/hvmn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hvmn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hvmn/ai-preferences/hvmn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hvmn-ai-preferences.yml
- group: other
  href: https://artifacts.apis.io/hvmn/privacy/hvmn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hvmn-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/hvmn/data-license/hvmn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hvmn-data-license.yml
created: '2026-07-17'
description: 'HVMN (Health Via Modern Nutrition), now operating as Ketone-IQ, is an a16z-backed human-performance nutrition company founded by Geoffrey Woo and Michael Brandt. It pioneered exogenous ketone products, including the Ketone-IQ drinkable ketone shot and ketone ester, sold direct-to-consumer through its Shopify-powered online store at ketone.com (hvmn.com now redirects to ketone.com). The storefront is agent-native: it publishes /llms.txt and /agents.md agent instructions and implements the Universal Commerce Protocol (UCP) with a live MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout, backed by Shopify Customer Account OAuth 2.0 / OpenID Connect authentication.'
image: https://ketone.com/cdn/shop/files/OG_Home_Page_1200x1200.jpg?v=1781009088
layout: provider
mcp_servers:
- description: Remote MCP server at ketone.com over HTTP; 5 tools listed.
  name: HVMN MCP Server
  slug: hvmn-ketone-ucp
modified: '2026-10-06'
name: HVMN
nav: Providers
network: true
overview: 'HVMN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Nutrition, Ketones, and Supplements.


  HVMN''s developer surface includes engineering blog, authentication, documentation, pricing, and 16 more developer resources.'
random_paper: 1
scopes:
- name: HVMN Scopes
  scope_count: 4
  slug: hvmn-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 12.1
      score: 25.2
      weight: 0.15
    base: 22.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 24.1
  provenance:
    conformance: derived
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hvmn/hvmn-2026-08-07T170422.png
security:
- kind: authentication
  name: HVMN Authentication
  slug: hvmn-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: HVMN Domain Security
  slug: hvmn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hvmn
tags:
- Company
- Health
- Nutrition
- Ketones
- Supplements
- E-Commerce
- Shopify
- Agentic Commerce
- Consumer
- MCP
website: https://ketone.com
---
