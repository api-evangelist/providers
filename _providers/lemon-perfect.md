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
  band_gated_from: agent-native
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
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Shopify Storefront GraphQL API served on lemonperfect.com. Introspection is open anonymously: 428 types, 35 query fields and 41 mutations covering products, collections, search, carts, customer ac'
  name: Lemon Perfect Storefront GraphQL API
  slug: lemon-perfect-storefront-graphql-api
- description: A hosted Model Context Protocol endpoint implementing the Universal Commerce Protocol dev.ucp.shopping service (version 2026-04-08) for agent-driven catalog search, cart, checkout, fulfillment and ord
  name: Lemon Perfect UCP Agentic Commerce (MCP)
  slug: lemon-perfect-ucp-agentic-commerce-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://lemonperfect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lemonperfect.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://lemonperfect.com/.well-known/ucp
- group: start
  title: ''
  type: GettingStarted
  url: https://lemonperfect.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://lemonperfect.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://lemonperfect.com/blogs/news.atom
- group: operate
  title: ''
  type: Support
  url: https://lemonperfect.com/pages/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://lemonperfect.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lemonperfect.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lemonperfect.com/policies/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://lemonperfect.com/policies/refund-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://lemonperfect.com/policies/shipping-policy
- group: agent
  href: https://artifacts.apis.io/lemon-perfect/llms/lemon-perfect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemon-perfect-llms.txt
- group: other
  href: https://artifacts.apis.io/lemon-perfect/llms/lemon-perfect-agents.md
  title: ''
  type: AgentsMd
  url: llms/lemon-perfect-agents.md
- group: agent
  href: https://artifacts.apis.io/lemon-perfect/well-known/lemon-perfect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lemon-perfect-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lemon-perfect/authentication/lemon-perfect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lemon-perfect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lemon-perfect/scopes/lemon-perfect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lemon-perfect-scopes.yml
- group: other
  href: https://artifacts.apis.io/lemon-perfect/well-known/lemon-perfect-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/lemon-perfect-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/lemon-perfect/conventions/lemon-perfect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lemon-perfect-conventions.yml
- group: design
  href: https://artifacts.apis.io/lemon-perfect/conventions/lemon-perfect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lemon-perfect-conventions.yml
- group: operate
  href: https://artifacts.apis.io/lemon-perfect/rate-limits/lemon-perfect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lemon-perfect-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lemon-perfect/conformance/lemon-perfect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemon-perfect-conformance.yml
- group: design
  href: https://artifacts.apis.io/lemon-perfect/lifecycle/lemon-perfect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lemon-perfect-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/lemon-perfect/security/lemon-perfect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemon-perfect-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lemon-perfect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/lemon-perfect/terms/lemon-perfect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lemon-perfect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lemon-perfect/privacy/lemon-perfect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lemon-perfect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lemon-perfect/eligibility/lemon-perfect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lemon-perfect-eligibility.yml
created: '2026-08-04'
description: 'Lemon Perfect is an Atlanta-based beverage company founded in 2017 by Yanni Hufnagel, making organic, zero-sugar flavored lemon water powered by half a squeezed organic lemon per bottle and 100% daily value vitamin C. It sells direct-to-consumer at lemonperfect.com alongside national retail distribution. It is not a software vendor and publishes no developer program, yet its storefront exposes a substantial machine-readable surface on its own apex domain: a Storefront GraphQL API with open introspection, a hosted Model Context Protocol endpoint implementing the Universal Commerce Protocol for agent-driven search, cart and checkout, OpenID Connect and RFC 8414 discovery for customer accounts, and first-party agent instructions at /agents.md and /llms.txt that set an explicit human-approval-before-payment policy.'
image: https://cdn.shopify.com/s/files/1/0032/0520/2020/files/Product_Lineup_52.jpg
layout: provider
mcp_servers:
- description: Lemon Perfect publishes a live, hosted MCP endpoint on its own apex domain as the transport for the Universal Commerce Protocol (UCP) shopping service. The endpoint is advertised in three places the c
  name: Lemon Perfect MCP Server
  slug: lemon-perfect-ucp
modified: '2026-08-04'
name: Lemon Perfect
nav: Providers
network: true
overview: 'Lemon Perfect is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Consumer Packaged Goods, E-Commerce, and Retail.


  Lemon Perfect''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 3
  name: Lemon Perfect Rate Limits
  slug: lemon-perfect-rate-limits
scopes:
- name: Lemon Perfect Scopes
  scope_count: 4
  slug: lemon-perfect-scopes
  summary_line: 4 scopes · authorizationCode/refreshToken/jwtBearer
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 11.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.8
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
screenshot: https://apis.io/screenshots/lemon-perfect/lemon-perfect-2026-08-07T171544.png
security:
- kind: authentication
  name: Lemon Perfect Authentication
  slug: lemon-perfect-authentication
  summary_line: oauth2/openIdConnect/apiKey/agentIdentity · 4 schemes
- kind: domain-security
  name: Lemon Perfect Domain Security
  slug: lemon-perfect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Buy Lemon Perfect on a buyer's behalf (UCP/MCP)
  slug: lemon-perfect-agentic-purchase
  url: https://artifacts.apis.io/lemon-perfect/skills/lemon-perfect-agentic-purchase.md
- name: Browse the Lemon Perfect catalog
  slug: lemon-perfect-browse-catalog
  url: https://artifacts.apis.io/lemon-perfect/skills/lemon-perfect-browse-catalog.md
slug: lemon-perfect
tags:
- Company
- Beverages
- Consumer Packaged Goods
- E-Commerce
- Retail
- Direct to Consumer
- Agentic Commerce
- MCP
- GraphQL
- Universal Commerce Protocol
- Shopify
website: https://lemonperfect.com/
---
