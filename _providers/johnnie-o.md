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
  - rate-limits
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
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anonymous, fully introspectable GraphQL endpoint served from Johnnie-O's own Hydrogen storefront host. This is the Shopify Storefront API for merchant tenant 22750137; the Hydrogen app proxies the req
  name: Johnnie-O Storefront GraphQL API
  slug: storefront-graphql
- description: Live remote MCP server implementing the Universal Commerce Protocol shopping service (version 2026-04-08) on Johnnie-O's Shopify-served primary domain. An anonymous JSON-RPC tools/list returns thirtee
  name: Johnnie-O UCP Commerce MCP Endpoint
  slug: ucp-mcp
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/johnnie-o/security/johnnie-o-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/johnnie-o-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.johnnie-o.com/
- group: docs
  href: https://artifacts.apis.io/johnnie-o/graphql/johnnie-o-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/johnnie-o-storefront.graphql
- group: agent
  href: https://artifacts.apis.io/johnnie-o/mcp/johnnie-o-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/johnnie-o-mcp.yml
- group: build
  href: https://artifacts.apis.io/johnnie-o/mcp/johnnie-o-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/johnnie-o-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/johnnie-o/llms/johnnie-o-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/johnnie-o-llms.txt
- group: agent
  href: https://artifacts.apis.io/johnnie-o/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/johnnie-o/well-known/johnnie-o-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/johnnie-o-well-known.yml
- group: auth
  href: https://artifacts.apis.io/johnnie-o/authentication/johnnie-o-authentication.yml
  title: ''
  type: Authentication
  url: authentication/johnnie-o-authentication.yml
- group: auth
  href: https://artifacts.apis.io/johnnie-o/scopes/johnnie-o-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/johnnie-o-scopes.yml
- group: design
  href: https://artifacts.apis.io/johnnie-o/conformance/johnnie-o-conformance.yml
  title: ''
  type: Conformance
  url: conformance/johnnie-o-conformance.yml
- group: design
  href: https://artifacts.apis.io/johnnie-o/conventions/johnnie-o-conventions.yml
  title: ''
  type: Conventions
  url: conventions/johnnie-o-conventions.yml
- group: design
  href: https://artifacts.apis.io/johnnie-o/lifecycle/johnnie-o-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/johnnie-o-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/johnnie-o/errors/johnnie-o-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/johnnie-o-problem-types.yml
- group: design
  href: https://artifacts.apis.io/johnnie-o/data-model/johnnie-o-data-model.yml
  title: ''
  type: DataModel
  url: data-model/johnnie-o-data-model.yml
- group: operate
  href: https://artifacts.apis.io/johnnie-o/rate-limits/johnnie-o-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/johnnie-o-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/johnnie-o/plans/johnnie-o-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/johnnie-o-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/johnnie-o/packages/johnnie-o-packages.yml
  title: ''
  type: Packages
  url: packages/johnnie-o-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://checkout.johnnie-o.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.johnnie-o.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.johnnie-o.com/pages/faqs-new-icon
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.johnnie-o.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.johnnie-o.com/pages/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.johnnie-o.com/account/login
- group: commercial
  href: https://artifacts.apis.io/johnnie-o/terms/johnnie-o-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/johnnie-o-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/johnnie-o/privacy/johnnie-o-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/johnnie-o-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/johnnie-o/eligibility/johnnie-o-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/johnnie-o-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/johnnie-o/ai-preferences/johnnie-o-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/johnnie-o-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/johnnie-o/data-license/johnnie-o-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/johnnie-o-data-license.yml
created: '2026-08-23'
description: 'Johnnie-O is a Los Angeles based men''s, women''s and boys'' apparel brand founded in 2005 by John O''Donnell, blending East Coast prep with West Coast casual across polos, performance golf shirts, outerwear, shorts and collegiate Game Day licensed product, sold direct through johnnie-o.com, its own retail stores, wholesale and green-grass golf accounts. It is an apparel company, not a software vendor, and it operates no developer program, publishes no API documentation, ships no SDK and has no GitHub organization. It does, however, expose two real anonymous machine-readable surfaces through the Shopify Hydrogen storefront it runs: an introspectable Storefront GraphQL endpoint on its own domain, and a live Universal Commerce Protocol (UCP) MCP endpoint on its Shopify-served primary domain that publishes thirteen agent tools for catalog search, cart, checkout and order lookup. The store also serves its own llms.txt and agents.md agent instructions. Those surfaces are Shopify
  platform infrastructure running under Johnnie-O''s tenant and on hosts Johnnie-O controls; they are profiled here as Johnnie-O''s agent surface, not as Johnnie-O-authored API design.'
image: https://johnnie-o-prod.s3.us-west-2.amazonaws.com/media/_190x190_crop_center-center_none/logo-200x200.png
layout: provider
mcp_servers:
- description: Remote MCP server at checkout.johnnie-o.com over HTTP; 13 tools listed.
  name: Johnnie-O MCP Server
  slug: johnnie-o-ucp-shopping
modified: '2026-08-23'
name: Johnnie-O
nav: Providers
network: true
overview: 'Johnnie-O is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Retail, E-Commerce, and Direct to Consumer.


  Johnnie-O''s developer surface includes authentication, documentation, support, signup flow, and 25 more developer resources.'
plans:
- name: Johnnie-O Plans Pricing
  plan_count: 0
  slug: johnnie-o-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Johnnie-O Rate Limits
  slug: johnnie-o-rate-limits
scopes:
- name: Johnnie-O Scopes
  scope_count: 4
  slug: johnnie-o-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 26.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 10.7
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 28.6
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
screenshot: https://apis.io/screenshots/johnnie-o/johnnie-o-2026-09-02T145957.png
security:
- kind: authentication
  name: Johnnie-O Authentication
  slug: johnnie-o-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Johnnie-O Domain Security
  slug: johnnie-o-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: johnnie-o-agentic-checkout
  slug: johnnie-o-agentic-checkout
  url: https://artifacts.apis.io/johnnie-o/skills/johnnie-o-agentic-checkout.md
- name: johnnie-o-browse-catalog
  slug: johnnie-o-browse-catalog
  url: https://artifacts.apis.io/johnnie-o/skills/johnnie-o-browse-catalog.md
slug: johnnie-o
tags:
- Company
- Apparel
- Retail
- E-Commerce
- Direct to Consumer
- Golf
- Fashion
- Consumer Goods
- Shopify
- Agentic Commerce
website: https://www.johnnie-o.com/
---
