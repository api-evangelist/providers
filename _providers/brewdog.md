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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BrewDog's Universal Commerce Protocol shopping service, exposed over MCP at https://brewdog.com/api/ucp/mcp and advertised by the store's own /.well-known/ucp merchant profile and /agents.md. Supports
  name: BrewDog Agentic Commerce (UCP over MCP)
  slug: brewdog-agentic-commerce-ucp-over-mcp
- description: 'The unauthenticated, read-only product and collection JSON surface of the brewdog.com Shopify storefront, documented by BrewDog for agents in /llms.txt and /agents.md: GET /products.json, GET /product'
  name: BrewDog Storefront Product JSON
  slug: brewdog-storefront-product-json
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://brewdog.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/brewdog/security/brewdog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brewdog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brewdog.com/
- group: docs
  title: ''
  type: Documentation
  url: https://brewdog.com/agents.md
- group: agent
  href: https://artifacts.apis.io/brewdog/llms/brewdog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brewdog-llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://brewdog.com/account
- group: start
  title: ''
  type: Login
  url: https://brewdog.com/account
- group: operate
  title: ''
  type: Support
  url: https://brewdog.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://brewdog-ijnwidpa3ld.gorgias.help/en-GB
- group: company
  title: ''
  type: Blog
  url: https://brewdog.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brewdog.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brewdog.com/pages/cookie-and-privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.brewdog.com/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/brewdog
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/BrewDogBeer
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/brewdogofficial
- group: agent
  href: https://artifacts.apis.io/brewdog/mcp/brewdog-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brewdog-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brewdog/well-known/brewdog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brewdog-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brewdog/authentication/brewdog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brewdog-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brewdog/scopes/brewdog-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brewdog-scopes.yml
- group: other
  href: https://artifacts.apis.io/brewdog/well-known/brewdog-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/brewdog-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/brewdog/conventions/brewdog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brewdog-conventions.yml
- group: design
  href: https://artifacts.apis.io/brewdog/conformance/brewdog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brewdog-conformance.yml
- group: design
  href: https://artifacts.apis.io/brewdog/errors/brewdog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brewdog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brewdog/lifecycle/brewdog-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brewdog-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brewdog/data-model/brewdog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brewdog-data-model.yml
- group: build
  href: https://artifacts.apis.io/brewdog/examples/brewdog-products-json.json
  title: ''
  type: Examples
  url: examples/brewdog-products-json.json
- group: build
  href: https://artifacts.apis.io/brewdog/packages/brewdog-packages.yml
  title: ''
  type: Packages
  url: packages/brewdog-packages.yml
- group: agent
  href: https://artifacts.apis.io/brewdog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/brewdog/terms/brewdog-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brewdog-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brewdog/privacy/brewdog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brewdog-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brewdog/eligibility/brewdog-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brewdog-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brewdog/data-license/brewdog-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brewdog-data-license.yml
created: '2026-08-02'
description: 'BrewDog PLC (company no. SC311560) is a Scottish craft brewer, bar and hotel operator headquartered at Balmacassie Commercial Park, Ellon, Aberdeenshire, known for Punk IPA, Hazy Jane and Lost Lager, its Equity for Punks crowdfunding rounds, and its openly published DIY Dog recipe archive. BrewDog does not run a conventional developer program, but its direct-to-consumer store at brewdog.com is a Shopify storefront that ships a real agent-facing API surface: a published /llms.txt and /agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a UCP-over-MCP endpoint at /api/ucp/mcp, Shopify Customer Account OpenID Connect discovery at /.well-known/openid-configuration, and unauthenticated read-only storefront product JSON endpoints that BrewDog documents for agents itself.'
examples:
- key_count: 1
  name: BrewDog Products Json
  slug: brewdog-products-json
image: https://cdn.shopify.com/s/files/1/0822/7281/3382/files/BrewDogLogo.png?v=1724795739
layout: provider
mcp_servers:
- description: Remote MCP server at brewdog.com over HTTP; 13 tools listed.
  name: BrewDog MCP Server
  slug: brewdog-ucp-shopping
modified: '2026-10-06'
name: BrewDog
nav: Providers
network: true
overview: 'BrewDog is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Beer, Brewing, and Retail.


  BrewDog''s developer surface includes documentation, signup flow, support, engineering blog, YouTube channel, authentication, code examples, and 26 more developer resources.'
random_paper: 26
scopes:
- name: BrewDog Scopes
  scope_count: 4
  slug: brewdog-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.09
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 27.1
  provenance:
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
screenshot: https://apis.io/screenshots/brewdog/brewdog-2026-08-07T162802.png
security:
- kind: authentication
  name: BrewDog Authentication
  slug: brewdog-authentication
  summary_line: openIdConnect/oauth2/none · 3 schemes
- kind: domain-security
  name: BrewDog Domain Security
  slug: brewdog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Buy from BrewDog as an agent (UCP over MCP)
  slug: brewdog-agentic-purchase
  url: https://artifacts.apis.io/brewdog/skills/brewdog-agentic-purchase.md
- name: Read the BrewDog catalog without authentication
  slug: brewdog-catalog-read
  url: https://artifacts.apis.io/brewdog/skills/brewdog-catalog-read.md
slug: brewdog
tags:
- Company
- Food and Beverage
- Beer
- Brewing
- Retail
- E-Commerce
- Consumer Packaged Goods
- Hospitality
- Agentic Commerce
- Shopify
website: https://www.brewdog.com/
---
