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
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Therabody's agent-facing commerce server, implementing the Universal Commerce Protocol (UCP) shopping service over MCP on the Therabody storefront host. Anonymous tools/list returns 13 tools with full
  name: Therabody UCP Commerce MCP
  slug: therabody-ucp-commerce-mcp
- description: The Shopify Storefront GraphQL API served from the Therabody US storefront host. Anonymous introspection is open and returns 416 types across 35 query root fields covering products, collections, carts
  name: Therabody Storefront GraphQL API
  slug: therabody-storefront-graphql
- description: 'Therabody''s customer-account MCP server on account.therabody.com, exposing four post-purchase tools: most-recent order status, order status by order number, store credit balances, and return requests.'
  name: Therabody Customer Account MCP
  slug: therabody-customer-account-mcp
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.therabody.com/
- group: company
  title: ''
  type: Blog
  url: https://www.therabody.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.therabody.com/pages/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.therabody.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.therabody.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://account.therabody.com/
- group: agent
  href: https://artifacts.apis.io/therabody/llms/therabody-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/therabody-llms.txt
- group: agent
  href: https://artifacts.apis.io/therabody/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/therabody/well-known/therabody-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/therabody-well-known.yml
- group: auth
  href: https://artifacts.apis.io/therabody/authentication/therabody-authentication.yml
  title: ''
  type: Authentication
  url: authentication/therabody-authentication.yml
- group: auth
  href: https://artifacts.apis.io/therabody/scopes/therabody-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/therabody-scopes.yml
- group: design
  href: https://artifacts.apis.io/therabody/conventions/therabody-conventions.yml
  title: ''
  type: Conventions
  url: conventions/therabody-conventions.yml
- group: design
  href: https://artifacts.apis.io/therabody/conventions/therabody-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/therabody-conventions.yml
- group: design
  href: https://artifacts.apis.io/therabody/conformance/therabody-conformance.yml
  title: ''
  type: Conformance
  url: conformance/therabody-conformance.yml
- group: design
  href: https://artifacts.apis.io/therabody/lifecycle/therabody-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/therabody-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/therabody/security/therabody-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/therabody-domain-security.yml
- group: design
  href: https://artifacts.apis.io/therabody/errors/therabody-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/therabody-problem-types.yml
- group: build
  href: https://artifacts.apis.io/therabody/errors/therabody-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/therabody-decline-codes.yml
- group: agent
  href: https://artifacts.apis.io/therabody/mcp/therabody-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/therabody-mcp.yml
- group: docs
  href: https://artifacts.apis.io/therabody/graphql/therabody-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/therabody-storefront.graphql
- group: commercial
  href: https://artifacts.apis.io/therabody/terms/therabody-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/therabody-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/therabody/privacy/therabody-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/therabody-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/therabody/eligibility/therabody-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/therabody-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/therabody/ai-preferences/therabody-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/therabody-ai-preferences.yml
created: '2026-08-05'
description: 'Therabody is a Los Angeles-based wellness technology company founded in 2016 by Dr. Jason Wersland, best known for inventing the Theragun percussive therapy device. Its product ecosystem spans percussive therapy (Theragun), pneumatic compression (RecoveryAir), electrical stimulation (PowerDot), vibration therapy (Wave) and the Therabody companion app. Therabody publishes no traditional developer program, but its direct-to-consumer storefront at therabody.com runs on Shopify and exposes a substantial machine-readable commerce surface: an open Storefront GraphQL API, a Universal Commerce Protocol (UCP) MCP server for agent-driven catalog search, cart and checkout, a customer-account MCP server for order status and returns, OAuth 2.0 / OpenID Connect discovery, and published agent instructions at /llms.txt and /agents.md.'
image: https://www.therabody.com/cdn/shop/files/theragun-social-media.jpg?v=1742212493
layout: provider
mcp_servers:
- description: Remote MCP server at www.therabody.com.
  name: Therabody MCP Server
  slug: therabody-mcp-yml
modified: '2026-08-05'
name: Therabody
nav: Providers
network: true
overview: 'Therabody is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Health, Consumer Products, and E-Commerce.


  Therabody''s developer surface includes engineering blog, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 2
scopes:
- name: Therabody Scopes
  scope_count: 4
  slug: therabody-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 23.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 10.7
    developer_ergonomics: 20.3
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.0
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/therabody/therabody-2026-09-02T163514.png
security:
- kind: authentication
  name: Therabody Authentication
  slug: therabody-authentication
  summary_line: oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Therabody Domain Security
  slug: therabody-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Buy a Therabody product as an agent
  slug: therabody-agentic-checkout
  url: https://artifacts.apis.io/therabody/skills/therabody-agentic-checkout.md
- name: Check a Therabody order and request a return
  slug: therabody-order-status-and-returns
  url: https://artifacts.apis.io/therabody/skills/therabody-order-status-and-returns.md
- name: Query the Therabody storefront with GraphQL
  slug: therabody-storefront-graphql
  url: https://artifacts.apis.io/therabody/skills/therabody-storefront-graphql.md
slug: therabody
tags:
- Company
- Wellness
- Health
- Consumer Products
- E-Commerce
- Retail
- Shopify
- Agentic Commerce
- MCP
- GraphQL
- Universal Commerce Protocol
website: https://www.therabody.com/
---
