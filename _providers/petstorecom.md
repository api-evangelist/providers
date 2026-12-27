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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-facing commerce endpoint for the Petstore.com Shopify store, implemented via the Universal Commerce Protocol (UCP) over MCP — catalog search, cart, and buyer-approved checkout.
  name: Petstore.com Commerce (UCP/MCP)
  slug: petstorecom-commerce-ucpmcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/petstorecom/security/petstorecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petstorecom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://petstore.com
- group: docs
  title: ''
  type: Documentation
  url: https://petstore.com/agents.md
- group: agent
  href: https://artifacts.apis.io/petstorecom/mcp/petstorecom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/petstorecom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/petstorecom/well-known/petstorecom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petstorecom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/petstorecom/llms/petstorecom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petstorecom-llms.txt
- group: auth
  href: https://artifacts.apis.io/petstorecom/authentication/petstorecom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/petstorecom-authentication.yml
- group: other
  href: https://artifacts.apis.io/petstorecom/well-known/petstorecom-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/petstorecom-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/petstorecom/scopes/petstorecom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/petstorecom-scopes.yml
- group: design
  href: https://artifacts.apis.io/petstorecom/conventions/petstorecom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/petstorecom-conventions.yml
- group: design
  href: https://artifacts.apis.io/petstorecom/conformance/petstorecom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/petstorecom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/petstorecom/skills/petstorecom-agentic-checkout.md
  title: ''
  type: AgentSkill
  url: skills/petstorecom-agentic-checkout.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petstore.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petstore.com/policies/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://petstore.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://petstore.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://petstore.com/account/register
- group: start
  title: ''
  type: Login
  url: https://petstore.com/account/login
- group: commercial
  href: https://artifacts.apis.io/petstorecom/terms/petstorecom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/petstorecom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/petstorecom/privacy/petstorecom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/petstorecom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/petstorecom/eligibility/petstorecom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/petstorecom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/petstorecom/ai-preferences/petstorecom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/petstorecom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/petstorecom/data-license/petstorecom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/petstorecom-data-license.yml
created: '2026-07-17'
description: Petstore.com is an online pet-supplies store built on Shopify that exposes a first-class agent commerce surface. Alongside the human storefront it implements the Universal Commerce Protocol (UCP) over the Model Context Protocol (MCP) at /api/ucp/mcp, publishes a /.well-known/ucp merchant profile and a /agents.md (mirrored as /llms.txt) describing how AI agents can search the catalog, build a cart, and drive a buyer-approved checkout. Buyer identity uses Shopify Customer Account OpenID Connect, payment is handled by Google Pay and Shopify card handlers, and every checkout requires contemporaneous human approval. Read-only storefront browsing (products, collections, search, sitemap) needs no auth. Added to the API Evangelist network as a Battery Ventures portfolio lead; enriched from the store's live agent-facing surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petstorecom.png
layout: provider
mcp_servers:
- description: Petstore.com's agent-facing commerce endpoint, implemented via the Universal Commerce Protocol (UCP) over MCP. Lets agents search the catalog, build a cart, and drive a buyer-approved checkout on this
  name: Petstore.com MCP Server
  slug: petstorecom-ucp
modified: '2026-07-20'
name: Petstore.com
nav: Providers
network: true
overview: 'Petstore.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and Pet Supplies.


  Petstore.com''s developer surface includes documentation, authentication, support, engineering blog, signup flow, and 18 more developer resources.'
random_paper: 5
scopes:
- name: Petstore.com Scopes
  scope_count: 4
  slug: petstorecom-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.24
  coverage:
    artifact_dirs: 19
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
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 26.2
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/petstorecom/petstorecom-2026-09-02T151120.png
security:
- kind: authentication
  name: Petstore.com Authentication
  slug: petstorecom-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Petstore.com Domain Security
  slug: petstorecom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Petstore.com agent-driven shopping and checkout
  slug: petstorecom-agentic-checkout
  url: https://artifacts.apis.io/petstorecom/skills/petstorecom-agentic-checkout.md
slug: petstorecom
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Pet Supplies
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://petstore.com
---
