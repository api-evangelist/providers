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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Crexi Exchange API is Crexi's partner-facing REST API, documented in a Theneo-published portal at api-docs.crexi.com (password protected) and fronted by a Swagger UI gateway at exchange.crexi.com.
  name: Crexi Exchange API
  slug: crexi-exchange-api
- description: The api.crexi.com host is the platform API backing the Crexi web and mobile applications. It anonymously publishes OpenID Connect discovery (/.well-known/openid-configuration) and OAuth 2.0 authorizat
  name: Crexi Platform API
  slug: crexi-platform-api
- description: 'The Crexi Listing API is a one-way data sync that lets qualifying organizations — MLSs and Realtor Boards, large brokerages and franchise networks, and real estate data providers — automatically push '
  name: Crexi Listing API
  slug: crexi-listing-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/crexi/mcp/crexi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crexi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crexi/security/crexi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crexi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crexi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.crexi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.crexi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.crexi.com/listing-api-overview-crexi-help-center
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.crexi.com/crexi-basics
- group: operate
  title: ''
  type: Support
  url: https://learn.crexi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.crexi.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crexi-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crexi.com/broker-plans
- group: start
  title: ''
  type: SignUp
  url: https://www.crexi.com/signup
- group: start
  title: ''
  type: Login
  url: https://admin.crexi.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crexi.com/msa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crexi.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crexi.com/
- group: design
  href: https://artifacts.apis.io/crexi/lifecycle/crexi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crexi-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/crexi/authentication/crexi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crexi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crexi/scopes/crexi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crexi-scopes.yml
- group: agent
  href: https://artifacts.apis.io/crexi/well-known/crexi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crexi-well-known.yml
- group: design
  href: https://artifacts.apis.io/crexi/conformance/crexi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crexi-conformance.yml
- group: design
  href: https://artifacts.apis.io/crexi/conventions/crexi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crexi-conventions.yml
- group: build
  href: https://artifacts.apis.io/crexi/packages/crexi-packages.yml
  title: ''
  type: Packages
  url: packages/crexi-packages.yml
- group: agent
  href: https://artifacts.apis.io/crexi/llms/crexi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crexi-llms.txt
- group: other
  title: ''
  type: Research
  url: https://research.crexi.com/
- group: other
  title: ''
  type: Podcast
  url: https://podcast.crexi.com/
- group: commercial
  href: https://artifacts.apis.io/crexi/terms/crexi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crexi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crexi/privacy/crexi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crexi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crexi/eligibility/crexi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crexi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crexi/ai-preferences/crexi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crexi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crexi/data-license/crexi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crexi-data-license.yml
created: '2026-08-01'
description: 'CREXi (Commercial Real Estate Exchange, Inc.) is a Los Angeles-based commercial real estate marketplace and data platform founded in 2015, operating a sales marketplace, lease marketplace, auction platform, Broker PRO tools and the Crexi Intelligence property-records product. Its API surface is partner-gated rather than self-serve: the Crexi Listing API is a one-way syndication feed that lets MLSs, Realtor Boards, brokerages and data providers push listings into the marketplace (RESO, RETS, WebAPI and XML feeds, synced daily, with Crexi stating 100% compliance with the RESO Data Dictionary and 100+ partner organizations), while the Crexi Exchange API is documented in a password-protected Theneo portal at api-docs.crexi.com and fronted by an API-key-gated Swagger UI at exchange.crexi.com. The platform API host api.crexi.com publishes anonymous OpenID Connect and OAuth 2.0 authorization-server discovery documents.'
image: https://learn.crexi.com/hubfs/crexi%20logo%20navy%20text.svg
layout: provider
mcp_servers:
- description: ''
  name: CREXi MCP Server
  slug: crexi-mcp-yml
modified: '2026-08-01'
name: CREXi
nav: Providers
network: true
overview: 'CREXi is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Commercial Real Estate, Marketplace, Property Data, and Listings.


  CREXi''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 24 more developer resources.'
random_paper: 19
scopes:
- name: CREXi Scopes
  scope_count: 2
  slug: crexi-scopes
  summary_line: 2 scopes · password/refresh_token/switch_user/single_use_token_exchange
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 29.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 69.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.0
  provenance:
    conformance: first-party
    mcp: derived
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
screenshot: https://apis.io/screenshots/crexi/crexi-2026-08-07T163841.png
security:
- kind: authentication
  name: CREXi Authentication
  slug: crexi-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: CREXi Domain Security
  slug: crexi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crexi
tags:
- Real Estate
- Commercial Real Estate
- Marketplace
- Property Data
- Listings
- Auctions
- Market Intelligence
- Data Syndication
- RESO
- Company
website: https://www.crexi.com/
---
