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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 21.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Apollo Server GraphQL API that backs premierlacrosseleague.com and stats.premierlacrosseleague.com (teams, players, games, standings, stats). Undocumented and unadvertised: there is no developer porta'
  name: Premier Lacrosse League Web GraphQL API
  slug: premier-lacrosse-league-web-graphql-api
- description: The league's Shopify-hosted merchandise store exposes a public, unauthenticated product/collection JSON surface, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, an MCP endpoi
  name: Premier Lacrosse League Shop Storefront and Agent Commerce API
  slug: premier-lacrosse-league-shop-storefront-and-agent-commerce-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/premier-lacrosse-league/security/premier-lacrosse-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premier-lacrosse-league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://premierlacrosseleague.com/
- group: company
  title: ''
  type: Blog
  url: https://premierlacrosseleague.com/articles
- group: operate
  title: ''
  type: Support
  url: https://premierlacrosseleague.com/contact-page
- group: commercial
  title: ''
  type: TermsOfService
  url: https://premierlacrosseleague.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://premierlacrosseleague.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://shop.premierlacrosseleague.com/account/register
- group: start
  title: ''
  type: Login
  url: https://shop.premierlacrosseleague.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Premier-Lacrosse-League
- group: agent
  href: https://artifacts.apis.io/premier-lacrosse-league/well-known/premier-lacrosse-league-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/premier-lacrosse-league-well-known.yml
- group: agent
  href: https://artifacts.apis.io/premier-lacrosse-league/llms/premier-lacrosse-league-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/premier-lacrosse-league-llms.txt
- group: agent
  href: https://artifacts.apis.io/premier-lacrosse-league/mcp/premier-lacrosse-league-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/premier-lacrosse-league-mcp.yml
- group: agent
  href: https://artifacts.apis.io/premier-lacrosse-league/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/premier-lacrosse-league/authentication/premier-lacrosse-league-authentication.yml
  title: ''
  type: Authentication
  url: authentication/premier-lacrosse-league-authentication.yml
- group: auth
  href: https://artifacts.apis.io/premier-lacrosse-league/scopes/premier-lacrosse-league-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/premier-lacrosse-league-scopes.yml
- group: design
  href: https://artifacts.apis.io/premier-lacrosse-league/errors/premier-lacrosse-league-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/premier-lacrosse-league-problem-types.yml
- group: design
  href: https://artifacts.apis.io/premier-lacrosse-league/conventions/premier-lacrosse-league-conventions.yml
  title: ''
  type: Conventions
  url: conventions/premier-lacrosse-league-conventions.yml
- group: design
  href: https://artifacts.apis.io/premier-lacrosse-league/conformance/premier-lacrosse-league-conformance.yml
  title: ''
  type: Conformance
  url: conformance/premier-lacrosse-league-conformance.yml
- group: design
  href: https://artifacts.apis.io/premier-lacrosse-league/lifecycle/premier-lacrosse-league-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/premier-lacrosse-league-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/premier-lacrosse-league/data-model/premier-lacrosse-league-data-model.yml
  title: ''
  type: DataModel
  url: data-model/premier-lacrosse-league-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/premier-lacrosse-league/terms/premier-lacrosse-league-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/premier-lacrosse-league-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/premier-lacrosse-league/privacy/premier-lacrosse-league-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/premier-lacrosse-league-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/premier-lacrosse-league/eligibility/premier-lacrosse-league-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/premier-lacrosse-league-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/premier-lacrosse-league/ai-preferences/premier-lacrosse-league-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/premier-lacrosse-league-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/premier-lacrosse-league/data-license/premier-lacrosse-league-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/premier-lacrosse-league-data-license.yml
created: '2026-08-02'
description: The Premier Lacrosse League (PLL) is the professional field lacrosse league of North America, founded in 2018 by brothers Paul and Mike Rabil and headquartered in El Segundo, California. It played its inaugural season in 2019 as a tour-based league, absorbed Major League Lacrosse in December 2020, and now fields eight city-affiliated clubs across an Eastern and a Western conference. Games are carried by ESPN, ESPN2, ABC and ESPN+, and investors include The Chernin Group, The Raine Group, Arctos Partners and ESPN itself. Digitally the league runs a Next.js web property with an Apollo GraphQL API behind it (premierlacrosseleague.com/api/graphql), a dedicated stats site, iOS and Android apps, and a Shopify-hosted merchandise store that publishes an llms.txt, a Universal Commerce Protocol (UCP) profile and an MCP endpoint for agent-driven commerce. The league publishes no developer portal, no OpenAPI and no public API documentation; every machine-readable surface below was discovered
  by probing.
image: https://premierlacrosseleague.com/wp-content/uploads/2019/03/PLL__Square_Logo_Social.png
layout: provider
mcp_servers:
- description: Remote MCP server at shop.premierlacrosseleague.com over HTTP; 5 tools listed.
  name: Premier Lacrosse League MCP Server
  slug: premier-lacrosse-league-shop
modified: '2026-08-02'
name: Premier Lacrosse League
nav: Providers
network: true
overview: 'Premier Lacrosse League is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Lacrosse, Professional Sports League, and Sports Statistics.


  Premier Lacrosse League''s developer surface includes engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 13
scopes:
- name: Premier Lacrosse League Scopes
  scope_count: 4
  slug: premier-lacrosse-league-scopes
  summary_line: 4 scopes · authorizationCode/refreshToken/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.53
  coverage:
    artifact_dirs: 22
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
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 24.5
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
screenshot: https://apis.io/screenshots/premier-lacrosse-league/premier-lacrosse-league-2026-09-02T151931.png
security:
- kind: authentication
  name: Premier Lacrosse League Authentication
  slug: premier-lacrosse-league-authentication
  summary_line: none/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Premier Lacrosse League Domain Security
  slug: premier-lacrosse-league-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy Premier Lacrosse League merchandise as an agent
  slug: premier-lacrosse-league-shop-agent-commerce
  url: https://artifacts.apis.io/premier-lacrosse-league/skills/premier-lacrosse-league-shop-agent-commerce.md
slug: premier-lacrosse-league
tags:
- Company
- Sports
- Lacrosse
- Professional Sports League
- Sports Statistics
- Media and Entertainment
- E-Commerce
- Agentic Commerce
- GraphQL
- Fantasy Sports
website: https://premierlacrosseleague.com/
---
