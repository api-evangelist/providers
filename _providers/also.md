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
    agentic_access: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Also Agentic Access
  operation_count: 6
  slug: also-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: 'The Shopify Storefront GraphQL API served on ALSO''s own domain. Open, unauthenticated introspection was confirmed; 35 root queries (products, collections, cart, search, blogs, shop, localization) and '
  name: ALSO Storefront GraphQL API
  slug: also-storefront-graphql-api
- description: ALSO's Universal Commerce Protocol (UCP) endpoint, advertised in its own /.well-known/ucp discovery profile and /agents.md. Exposes the dev.ucp.shopping service over MCP transport for agent-driven cat
  name: ALSO UCP Commerce MCP API
  slug: also-ucp-commerce-mcp-api
artifact_total: 11
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://ridealso.com/blogs/all.atom
- group: other
  href: https://artifacts.apis.io/also/overlays/also-storefront-json-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/also-storefront-json-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/also/agentic-access/also-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/also-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://ridealso.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ridealso.com/agents.md
- group: docs
  title: ''
  type: Documentation
  url: https://ridealso.com/agents.md
- group: docs
  title: ''
  type: APIReference
  url: https://shopify.dev/docs/api/storefront
- group: start
  title: ''
  type: GettingStarted
  url: https://ridealso.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://ridealso.com/pages/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://ridealso.com/pages/help-center
- group: company
  title: ''
  type: Blog
  url: https://ridealso.com/blogs/all
- group: company
  title: ''
  type: About
  url: https://ridealso.com/pages/company
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/Ridealso
- group: commercial
  title: ''
  type: Pricing
  url: https://ridealso.com/products/tm-b
- group: start
  title: ''
  type: SignUp
  url: https://ridealso.com/account/login
- group: start
  title: ''
  type: Login
  url: https://ridealso.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ridealso.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridealso.com/pages/privacy
- group: agent
  href: https://artifacts.apis.io/also/llms/also-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/also-llms.txt
- group: other
  href: https://artifacts.apis.io/also/llms/also-agents.md
  title: ''
  type: AgentsMD
  url: llms/also-agents.md
- group: agent
  href: https://artifacts.apis.io/also/well-known/also-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/also-well-known.yml
- group: auth
  href: https://artifacts.apis.io/also/authentication/also-authentication.yml
  title: ''
  type: Authentication
  url: authentication/also-authentication.yml
- group: auth
  href: https://artifacts.apis.io/also/scopes/also-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/also-scopes.yml
- group: other
  href: https://artifacts.apis.io/also/well-known/also-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/also-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/also/conventions/also-conventions.yml
  title: ''
  type: Conventions
  url: conventions/also-conventions.yml
- group: design
  href: https://artifacts.apis.io/also/conventions/also-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/also-conventions.yml
- group: operate
  href: https://artifacts.apis.io/also/rate-limits/also-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/also-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/also/conformance/also-conformance.yml
  title: ''
  type: Conformance
  url: conformance/also-conformance.yml
- group: design
  href: https://artifacts.apis.io/also/lifecycle/also-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/also-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/also/components/also-components.yml
  title: ''
  type: Components
  url: components/also-components.yml
- group: agent
  href: https://artifacts.apis.io/also/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/also/security/also-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/also-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ridealso
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ride_also
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ridealso
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@ridealso
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/also_stock/
- group: commercial
  href: https://artifacts.apis.io/also/terms/also-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/also-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/also/privacy/also-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/also-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/also/eligibility/also-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/also-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/also/ai-preferences/also-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/also-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/also/data-license/also-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/also-data-license.yml
created: '2026-08-02'
description: ALSO (Also, Inc.) is a Palo Alto, California electric micromobility company spun out of Rivian in March 2025, building small electric vehicles for moving people and goods, both driven and autonomous. Its flagship product is the TM-B, a modular Class 3 electric bike with a swappable top frame and the in-house DreamRide software-defined drive system, alongside a delivery quad for logistics fleets and the Alpha Wave helmet. ALSO reached a $1B valuation in 2026 on a $200M round led by Greenoaks and announced an autonomous-delivery partnership with DoorDash. Its public digital surface is a Shopify-hosted commerce platform at ridealso.com that exposes an open Storefront GraphQL API (35 queries / 41 mutations), the Shopify JSON storefront endpoints, and a Universal Commerce Protocol (UCP) MCP endpoint for agent-driven shopping and checkout, all advertised in the company's own published agents.md / llms.txt.
image: https://cdn.shopify.com/s/files/1/0747/5878/3200/files/Social_Share.jpg?v=1760978876
layout: provider
mcp_servers:
- description: Remote MCP server at ridealso.com over HTTP; 13 tools listed.
  name: Also MCP Server
  slug: also-ucp-shopping
modified: '2026-10-06'
name: Also
nav: Providers
network: true
overview: 'Also publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Micromobility, Electric Vehicles, Transportation, and E-Commerce.


  Also''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 0
  name: Also Rate Limits
  slug: also-rate-limits
scopes:
- name: Also Scopes
  scope_count: 5
  slug: also-scopes
  summary_line: 5 scopes · authorizationCode/refreshToken/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 32.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.56
  coverage:
    artifact_dirs: 30
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 10.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/also/also-2026-08-07T161241.png
security:
- kind: authentication
  name: Also Authentication
  slug: also-authentication
  summary_line: none/oauth2/openIdConnect/apiKey · 4 schemes
- kind: domain-security
  name: Also Domain Security
  slug: also-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Buy from ALSO as an agent over UCP/MCP
  slug: also-agentic-purchase-ucp
  url: https://artifacts.apis.io/also/skills/also-agentic-purchase-ucp.md
- name: Browse the ALSO catalog
  slug: also-browse-catalog
  url: https://artifacts.apis.io/also/skills/also-browse-catalog.md
- name: Build a cart and hand off to checkout on ALSO
  slug: also-build-cart-and-checkout
  url: https://artifacts.apis.io/also/skills/also-build-cart-and-checkout.md
slug: also
tags:
- Company
- Micromobility
- Electric Vehicles
- Transportation
- E-Commerce
- Consumer Hardware
- Agentic Commerce
- Logistics
- Delivery
website: https://ridealso.com/
---
