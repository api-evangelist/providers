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
  band: agent-native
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Rael's agent-facing commerce interface. The store implements the Universal Commerce Protocol (UCP) 2026-04-08 and exposes it over MCP at https://www.getrael.com/api/ucp/mcp. An anonymous tools/list re
  name: Rael UCP Commerce MCP
  slug: rael-ucp-mcp
- description: The Shopify Storefront GraphQL API as served on Rael's own domain, anonymous and fully introspectable. A live IntrospectionQuery returned 422 types with QueryRoot (34 query fields) and Mutation (41 mu
  name: Rael Storefront GraphQL API
  slug: rael-storefront-graphql
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.getrael.com/
- group: agent
  href: https://artifacts.apis.io/rael/llms/rael-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rael-llms.txt
- group: agent
  href: https://artifacts.apis.io/rael/mcp/rael-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rael-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rael/well-known/rael-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rael-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rael/authentication/rael-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rael-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rael/scopes/rael-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rael-scopes.yml
- group: design
  href: https://artifacts.apis.io/rael/conformance/rael-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rael-conformance.yml
- group: design
  href: https://artifacts.apis.io/rael/conventions/rael-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rael-conventions.yml
- group: design
  href: https://artifacts.apis.io/rael/errors/rael-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rael-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rael/lifecycle/rael-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rael-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rael/rate-limits/rael-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rael-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rael/plans/rael-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rael-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rael/data-model/rael-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rael-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rael/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rael/security/rael-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rael-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.getrael.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.getrael.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://www.getrael.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.getrael.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrael.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrael.com/policies/privacy-policy
- group: docs
  href: https://artifacts.apis.io/rael/graphql/rael-storefront.graphql
  title: ''
  type: GraphQL
  url: graphql/rael-storefront.graphql
- group: build
  href: https://artifacts.apis.io/rael/mcp/rael-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rael-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/rael/conventions/rael-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rael-conventions.yml
- group: build
  href: https://artifacts.apis.io/rael/packages/rael-packages.yml
  title: ''
  type: Packages
  url: packages/rael-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.getrael.com/agents.md
- group: commercial
  href: https://artifacts.apis.io/rael/terms/rael-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rael-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rael/privacy/rael-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rael-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rael/eligibility/rael-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rael-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rael/ai-preferences/rael-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rael-ai-preferences.yml
created: '2026-08-26'
description: 'Rael is a holistic personal-care brand founded in 2017 by three Korean-American women and led by co-founder and CEO Yanghee Paik, selling organic-cotton period care, intimate care, skincare and cycle supplements direct to consumers at getrael.com and through Target, Amazon, Walmart and Thrive Market. Rael runs no developer program, publishes no OpenAPI and ships no SDK — but its storefront serves two live, anonymous, machine-readable contracts on its own domain. The first is an agentic commerce surface Rael documents itself: a hand-written llms.txt and agents.md, a Universal Commerce Protocol merchant profile at /.well-known/ucp declaring UCP 2026-04-08, and an MCP endpoint at /api/ucp/mcp that answers tools/list with thirteen catalog, cart, checkout and order tools carrying full JSON Schema inputs and a required idempotency key on checkout completion. The second is the Shopify Storefront GraphQL API at /api/graphql, fully introspectable without a credential — 422 types, 34
  queries and 41 mutations resolving against Rael''s own catalog.'
image: https://www.getrael.com/cdn/shop/files/Rael_Logo_Forest-Green.png?height=628&pad_color=fff&v=1682534336&width=1200
layout: provider
mcp_servers:
- description: Rael's storefront exposes a live, anonymous MCP server implementing the Universal Commerce Protocol (UCP) shopping service. An unauthenticated POST of {"jsonrpc":"2.0","id":1, "method":"tools/list"} r
  name: Rael UCP Commerce MCP Server
  slug: rael-ucp-commerce-mcp-server
modified: '2026-08-26'
name: Rael
nav: Providers
network: true
overview: 'Rael is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Goods, and Health and Wellness.


  Rael''s developer surface includes authentication, support, engineering blog, signup flow, documentation, and 25 more developer resources.'
plans:
- name: Rael Plans Pricing
  plan_count: 0
  slug: rael-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Rael Rate Limits
  slug: rael-rate-limits
scopes:
- name: Rael Scopes
  scope_count: 4
  slug: rael-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 26.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 28.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rael/rael-2026-09-02T152824.png
security:
- kind: authentication
  name: Rael Authentication
  slug: rael-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rael Domain Security
  slug: rael-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: rael-agent-purchase
  slug: rael-agent-purchase
  url: https://artifacts.apis.io/rael/skills/rael-agent-purchase.md
- name: rael-catalog-lookup
  slug: rael-catalog-lookup
  url: https://artifacts.apis.io/rael/skills/rael-catalog-lookup.md
slug: rael
tags:
- Company
- Retail
- E-Commerce
- Consumer Goods
- Health and Wellness
- Personal Care
- Agentic Commerce
- MCP
- Universal Commerce Protocol
- Shopify
website: https://www.getrael.com/
---
