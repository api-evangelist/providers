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
    agentic_access: true
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fnatic Agentic Access
  operation_count: 8
  slug: fnatic-agentic-access
  summary_line: 8 operations
api_count: 2
apis:
- description: 'The Shopify Storefront GraphQL API as served from Fnatic''s own shop domain. Introspection is anonymous — the full schema (416 types, 35 query fields, 41 mutations, 28 Relay connections) was retrieved '
  name: Fnatic Shop Storefront GraphQL API
  slug: storefront-graphql
- description: A Universal Commerce Protocol shopping service exposed over MCP (JSON-RPC 2.0) on Fnatic's own shop host, advertised in Fnatic's /.well-known/ucp merchant profile and in its own /agents.md. The profil
  name: Fnatic Shop UCP Commerce MCP Endpoint
  slug: ucp-mcp
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/fnatic/security/fnatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fnatic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fnatic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.fnatic.com/agents.md
- group: agent
  href: https://artifacts.apis.io/fnatic/llms/fnatic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fnatic-llms.txt
- group: agent
  href: https://artifacts.apis.io/fnatic/well-known/fnatic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fnatic-well-known.yml
- group: docs
  href: https://artifacts.apis.io/fnatic/graphql/fnatic-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/fnatic-storefront.graphql
- group: agent
  href: https://artifacts.apis.io/fnatic/mcp/fnatic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fnatic-mcp.yml
- group: build
  href: https://artifacts.apis.io/fnatic/mcp/fnatic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fnatic-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/fnatic/authentication/fnatic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fnatic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fnatic/scopes/fnatic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fnatic-scopes.yml
- group: design
  href: https://artifacts.apis.io/fnatic/conventions/fnatic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fnatic-conventions.yml
- group: design
  href: https://artifacts.apis.io/fnatic/conventions/fnatic-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fnatic-conventions.yml
- group: design
  href: https://artifacts.apis.io/fnatic/errors/fnatic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fnatic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fnatic/lifecycle/fnatic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fnatic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fnatic/conformance/fnatic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fnatic-conformance.yml
- group: design
  href: https://artifacts.apis.io/fnatic/data-model/fnatic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fnatic-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fnatic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fnatic/agentic-access/fnatic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fnatic-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/fnatic/packages/fnatic-packages.yml
  title: ''
  type: Packages
  url: packages/fnatic-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FNATIC
- group: operate
  title: ''
  type: Support
  url: https://help.fnatic.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fnatic.com/
- group: company
  title: ''
  type: Blog
  url: https://fnatic.com/news
- group: company
  title: ''
  type: About
  url: https://fnatic.com/about
- group: company
  title: ''
  type: Careers
  url: https://fnatic.com/careers
- group: company
  title: ''
  type: Partners
  url: https://fnatic.com/partners
- group: other
  title: ''
  type: Brand
  url: https://fnatic.com/brand
- group: operate
  title: ''
  type: Community
  url: https://fnatic.com/community
- group: start
  title: ''
  type: SignUp
  url: https://fnatic.com/account/register
- group: start
  title: ''
  type: Login
  url: https://fnatic.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fnatic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fnatic.com/privacy
- group: other
  title: ''
  type: Shop
  url: https://shop.fnatic.com/
- group: other
  title: ''
  type: RefundPolicy
  url: https://shop.fnatic.com/policies/refund-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fnatic
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/fnatic/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/fnatic
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/fnatic
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@fnatic
- group: other
  title: ''
  type: Twitch
  url: https://www.twitch.tv/fnatic
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/fnatic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fnatic/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Fnatic
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/fnatic_stock/
- group: commercial
  href: https://artifacts.apis.io/fnatic/terms/fnatic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fnatic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fnatic/privacy/fnatic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fnatic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fnatic/eligibility/fnatic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fnatic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fnatic/ai-preferences/fnatic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fnatic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fnatic/data-license/fnatic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fnatic-data-license.yml
created: '2026-08-04'
description: 'Fnatic is a London-headquartered global esports performance brand founded in 2004, fielding 20+ professional players across five game titles, operating four offices and facilities in London, Berlin, Belgrade and Tokyo with 100+ staff, and claiming $16m+ in prize money, 33m+ social followers and $55m raised from institutional investors. Beyond competition it runs two commercial businesses: Fnatic Gear, an award-winning esports hardware line (mice, keyboards, headsets and pads) launched in 2016, and an apparel and merchandise store. Fnatic operates no developer program and publishes no OpenAPI, no developer portal and no API documentation — fnatic.com is a Next.js front end over a Sanity CMS with a first-party member-account system ("Fnatic ID") that exposes no discovery document. Its one machine-readable surface is the Shopify-hosted store at shop.fnatic.com, which serves an anonymously introspectable Storefront GraphQL API, a Universal Commerce Protocol merchant profile with
  a UCP MCP commerce endpoint, OpenID Connect and RFC 8414/9728 discovery for customer accounts, and a provider-authored /agents.md (mirrored at /llms.txt) that tells AI agents which surface to use and requires explicit buyer approval before any agent completes a payment.'
image: https://cdn.sanity.io/images/5gii1snx/production/a1e70e04e9186899208f8b42117b105a1126ce16-1200x630.png
layout: provider
mcp_servers:
- description: 'Fnatic serves one live MCP endpoint from its own shop host: the Universal Commerce Protocol (UCP) shopping service at https://shop.fnatic.com/api/ucp/mcp. It is advertised in Fnatic''s own /agents.md a'
  name: Fnatic MCP Server
  slug: fnatic-mcp-yml
modified: '2026-08-04'
name: Fnatic
nav: Providers
network: true
overview: 'Fnatic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Esports, Gaming, Entertainment, and Sports.


  Fnatic''s developer surface includes documentation, authentication, support, engineering blog, signup flow, YouTube channel, and 43 more developer resources.'
random_paper: 29
scopes:
- name: Fnatic Scopes
  scope_count: 4
  slug: fnatic-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 29.8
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fnatic/fnatic-2026-08-07T165400.png
security:
- kind: authentication
  name: Fnatic Authentication
  slug: fnatic-authentication
  summary_line: none/openIdConnect/oauth2/other · 5 schemes
- kind: domain-security
  name: Fnatic Domain Security
  slug: fnatic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Answer a Fnatic Shop policy or content question
  slug: fnatic-answer-store-policy
  url: https://artifacts.apis.io/fnatic/skills/fnatic-answer-store-policy.md
- name: Build a Fnatic Shop cart and hand off to checkout
  slug: fnatic-build-cart-and-checkout
  url: https://artifacts.apis.io/fnatic/skills/fnatic-build-cart-and-checkout.md
- name: Authenticate a Fnatic Shop customer and read their orders
  slug: fnatic-customer-account
  url: https://artifacts.apis.io/fnatic/skills/fnatic-customer-account.md
- name: Find Fnatic gear, apparel and merch
  slug: fnatic-find-gear
  url: https://artifacts.apis.io/fnatic/skills/fnatic-find-gear.md
slug: fnatic
tags:
- Company
- Esports
- Gaming
- Entertainment
- Sports
- Consumer Electronics
- Gaming Hardware
- Apparel
- E-Commerce
- Direct to Consumer
- Agentic Commerce
- Shopify
- GraphQL
- Universal Commerce Protocol
- MCP
- United Kingdom
website: https://fnatic.com/
---
