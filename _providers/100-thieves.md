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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: 100 Thieves Agentic Access
  operation_count: 13
  slug: 100-thieves-agentic-access
  summary_line: 13 operations · 7 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: An anonymous Model Context Protocol endpoint implementing the Universal Commerce Protocol (UCP) shopping service for the 100 Thieves online store. Exposes thirteen tools covering catalog search and lo
  name: 100 Thieves UCP Commerce MCP API
  slug: 100-thieves-ucp-commerce-mcp
- description: The Shopify Storefront GraphQL API as deployed on the 100 Thieves domain, version 2024-04. Schema introspection is open to anonymous callers and returns 414 types, 35 query root fields and 41 mutation
  name: 100 Thieves Storefront GraphQL API
  slug: 100-thieves-storefront-graphql
- description: The read-only JSON surface the store documents for agents that only need to browse catalog data without transacting - product JSON by handle, collection product listings, and product search. No authen
  name: 100 Thieves Storefront JSON Endpoints
  slug: 100-thieves-storefront-json
artifact_total: 11
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://100thieves.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/100-thieves/security/100-thieves-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/100-thieves-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://100thieves.com/
- group: docs
  title: ''
  type: Documentation
  url: https://100thieves.com/agents.md
- group: agent
  href: https://artifacts.apis.io/100-thieves/llms/100-thieves-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/100-thieves-llms.txt
- group: agent
  href: https://artifacts.apis.io/100-thieves/well-known/100-thieves-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/100-thieves-well-known.yml
- group: auth
  href: https://artifacts.apis.io/100-thieves/authentication/100-thieves-authentication.yml
  title: ''
  type: Authentication
  url: authentication/100-thieves-authentication.yml
- group: auth
  href: https://artifacts.apis.io/100-thieves/scopes/100-thieves-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/100-thieves-scopes.yml
- group: other
  href: https://artifacts.apis.io/100-thieves/well-known/100-thieves-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/100-thieves-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/100-thieves/conventions/100-thieves-conventions.yml
  title: ''
  type: Conventions
  url: conventions/100-thieves-conventions.yml
- group: design
  href: https://artifacts.apis.io/100-thieves/conformance/100-thieves-conformance.yml
  title: ''
  type: Conformance
  url: conformance/100-thieves-conformance.yml
- group: design
  href: https://artifacts.apis.io/100-thieves/errors/100-thieves-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/100-thieves-problem-types.yml
- group: design
  href: https://artifacts.apis.io/100-thieves/lifecycle/100-thieves-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/100-thieves-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/100-thieves/data-model/100-thieves-data-model.yml
  title: ''
  type: DataModel
  url: data-model/100-thieves-data-model.yml
- group: agent
  href: https://artifacts.apis.io/100-thieves/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/100-thieves/agentic-access/100-thieves-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/100-thieves-agentic-access.yml
- group: company
  title: ''
  type: Blog
  url: https://100thieves.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://100thieves.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://100thieves.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://100thieves.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://100thieves.com/policies/privacy-policy
- group: other
  href: https://artifacts.apis.io/100-thieves/privacy/100-thieves-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/100-thieves-privacy-policy.yml
created: '2026-08-05'
description: '100 Thieves is an American lifestyle brand and gaming organization founded in 2017 by Call of Duty World Champion Matthew "Nadeshot" Haag, headquartered in Los Angeles, California. The company operates championship esports franchises in League of Legends, VALORANT and Call of Duty, a roster of content creators, and a premium streetwear apparel line sold through its own direct-to-consumer online store. Its public machine-readable surface is that storefront: a Shopify-hosted commerce platform that publishes agent-facing instructions at /agents.md and /llms.txt, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an anonymous Model Context Protocol endpoint exposing thirteen catalog, cart, checkout and order tools, and a Storefront GraphQL API whose schema is openly introspectable. 100 Thieves publishes no developer portal, API reference, or SDKs of its own.'
image: https://100thieves.com/cdn/shop/files/100-Thieves-arcade.jpg?v=1710263463
layout: provider
mcp_servers:
- description: Remote MCP server at 100thieves.com over HTTP; 13 tools listed.
  name: 100 Thieves MCP Server
  slug: 100-thieves-ucp-shopping
modified: '2026-10-06'
name: 100 Thieves
nav: Providers
network: true
overview: '100 Thieves is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Esports, Gaming, Apparel, and Retail.


  100 Thieves'' developer surface includes documentation, authentication, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 30
scopes:
- name: 100 Thieves Scopes
  scope_count: 4
  slug: 100-thieves-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 24.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.9
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/100-thieves/100-thieves-2026-08-07T160646.png
security:
- kind: authentication
  name: 100 Thieves Authentication
  slug: 100-thieves-authentication
  summary_line: none/oauth2/openIdConnect · 6 schemes
- kind: domain-security
  name: 100 Thieves Domain Security
  slug: 100-thieves-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse the 100 Thieves catalog
  slug: 100-thieves-browse-catalog
  url: https://artifacts.apis.io/100-thieves/skills/100-thieves-browse-catalog.md
- name: Build and maintain a 100 Thieves cart
  slug: 100-thieves-build-cart
  url: https://artifacts.apis.io/100-thieves/skills/100-thieves-build-cart.md
- name: Complete a 100 Thieves checkout with buyer approval
  slug: 100-thieves-checkout-with-buyer-approval
  url: https://artifacts.apis.io/100-thieves/skills/100-thieves-checkout-with-buyer-approval.md
slug: 100-thieves
tags:
- Company
- Esports
- Gaming
- Apparel
- Retail
- E-Commerce
- Entertainment
- Media
- Direct to Consumer
- Agentic Commerce
website: https://100thieves.com/
---
