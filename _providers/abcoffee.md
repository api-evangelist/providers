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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce surface of the abcoffee online store. Implemented as Shopify's native Universal Commerce Protocol (UCP) service and exposed over MCP at abcoffee's own domain, it offers 13 to
  name: abcoffee Agentic Commerce (UCP over MCP)
  slug: abcoffee-agentic-commerce-ucp-over-mcp
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/abcoffee/packages/abcoffee-packages.yml
  title: ''
  type: Packages
  url: packages/abcoffee-packages.yml
- group: auth
  href: https://artifacts.apis.io/abcoffee/security/abcoffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abcoffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abcoffee.in
- group: docs
  title: ''
  type: Documentation
  url: https://abcoffee.in/agents.md
- group: agent
  href: https://artifacts.apis.io/abcoffee/llms/abcoffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abcoffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/abcoffee/mcp/abcoffee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abcoffee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/abcoffee/well-known/abcoffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abcoffee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/abcoffee/authentication/abcoffee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abcoffee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/abcoffee/scopes/abcoffee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/abcoffee-scopes.yml
- group: design
  href: https://artifacts.apis.io/abcoffee/conformance/abcoffee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abcoffee-conformance.yml
- group: design
  href: https://artifacts.apis.io/abcoffee/conventions/abcoffee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abcoffee-conventions.yml
- group: design
  href: https://artifacts.apis.io/abcoffee/conventions/abcoffee-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/abcoffee-conventions.yml
- group: design
  href: https://artifacts.apis.io/abcoffee/errors/abcoffee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abcoffee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abcoffee/lifecycle/abcoffee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abcoffee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/abcoffee/data-model/abcoffee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abcoffee-data-model.yml
- group: operate
  href: https://artifacts.apis.io/abcoffee/rate-limits/abcoffee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abcoffee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abcoffee/plans/abcoffee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abcoffee-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/abcoffee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://abcoffee.in/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://abcoffee.in/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://abcoffee.in/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abcoffee.in/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abcoffee.in/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/abcoffee/terms/abcoffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abcoffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abcoffee/privacy/abcoffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abcoffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abcoffee/eligibility/abcoffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abcoffee-eligibility.yml
created: '2026-09-05'
description: abcoffee (abCoffee, legally AB Coffee India) is a Mumbai-founded, tech-enabled grab-and-go specialty coffee chain operating 90+ kiosk, high-street and corporate outlets across Mumbai, Delhi-NCR and Bengaluru. Founded in 2022 by Abhijeet Anand, the company sources beans directly from Indian growing regions such as Chikmagalur and sells through its own takeaway mobile app and subscription ecosystem alongside its stores. Its public machine-readable surface is not a developer API program but an agentic-commerce one - the abcoffee.in storefront runs on Shopify and publishes an llms.txt/agents.md agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, OpenID Connect and OAuth 2.0 discovery metadata for Shopify Customer Accounts, and a live, anonymously-listable MCP endpoint at /api/ucp/mcp exposing 13 catalog, cart, checkout and order tools.
image: https://abcoffee.in/cdn/shop/t/24/assets/favicon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at abcoffee.in over HTTP; 13 tools listed.
  name: Abcoffee MCP Server
  slug: universal-commerce
modified: '2026-09-05'
name: Abcoffee
nav: Providers
network: true
overview: 'Abcoffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Food and Beverage, Retail, and Commerce.


  Abcoffee''s developer surface includes documentation, authentication, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Abcoffee Plans Pricing
  plan_count: 0
  slug: abcoffee-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Abcoffee Rate Limits
  slug: abcoffee-rate-limits
scopes:
- name: Abcoffee Scopes
  scope_count: 4
  slug: abcoffee-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 25.4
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
screenshot: https://apis.io/screenshots/abcoffee/abcoffee-2026-10-11T092408.png
security:
- kind: authentication
  name: Abcoffee Authentication
  slug: abcoffee-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: Abcoffee Domain Security
  slug: abcoffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Read the abcoffee catalog without transacting
  slug: abcoffee-catalog-readonly
  url: https://artifacts.apis.io/abcoffee/skills/abcoffee-catalog-readonly.md
- name: Search the abcoffee catalog and place an order
  slug: abcoffee-search-and-buy
  url: https://artifacts.apis.io/abcoffee/skills/abcoffee-search-and-buy.md
slug: abcoffee
tags:
- Company
- Coffee
- Food and Beverage
- Retail
- Commerce
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
- India
- Subscription
website: https://abcoffee.in
---
