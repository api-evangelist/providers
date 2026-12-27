---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agentic_access: derived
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Glowbar Agentic Access
  operation_count: 13
  slug: glowbar-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- description: The agent-facing commerce interface for the Glowbar online store. A Model Context Protocol (MCP) endpoint implementing the Universal Commerce Protocol (UCP) dev.ucp.shopping service, version 2026-04-0
  name: Glowbar UCP Commerce MCP API
  slug: glowbar-ucp-commerce-mcp-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/glowbar/rate-limits/glowbar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glowbar-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://glowbar.com/
- group: agent
  href: https://artifacts.apis.io/glowbar/llms/glowbar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glowbar-llms.txt
- group: agent
  href: https://artifacts.apis.io/glowbar/well-known/glowbar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glowbar-well-known.yml
- group: design
  href: https://artifacts.apis.io/glowbar/conformance/glowbar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glowbar-conformance.yml
- group: design
  href: https://artifacts.apis.io/glowbar/lifecycle/glowbar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glowbar-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/glowbar/packages/glowbar-packages.yml
  title: ''
  type: Packages
  url: packages/glowbar-packages.yml
- group: commercial
  href: https://artifacts.apis.io/glowbar/plans/glowbar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glowbar-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/glowbar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/glowbar/security/glowbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glowbar-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://glowbar.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://glowbar.com/pages/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://glowbar.com/pages/membership
- group: start
  title: ''
  type: SignUp
  url: https://glowbar.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glowbar.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glowbar.com/policies/privacy-policy
- group: other
  href: https://artifacts.apis.io/glowbar/privacy/glowbar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glowbar-privacy-policy.yml
created: '2026-08-22'
description: 'Glowbar is a New York-founded skincare studio chain offering expert 30-minute customized facials delivered by licensed estheticians across roughly 25 studios, sold through a monthly membership ($65/month for one facial, $120/month for two) alongside an $85 non-member walk-in price and a direct-to-consumer retail storefront of professional skincare products. Glowbar is not a software vendor and publishes no developer program, but its glowbar.com storefront runs on Shopify and therefore exposes a genuine, callable, unauthenticated agent surface: an agents.md / llms.txt agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a live MCP endpoint at /api/ucp/mcp that answers tools/list anonymously with 13 catalog, cart, checkout and order tools carrying full JSON Schema 2020-12 input schemas. Appointment booking itself runs on a third-party platform (Boulevard) at bookings.glowbar.com and publishes no contract.'
image: https://glowbar.com/cdn/shop/files/Face_your_skin._2.png?v=1681760540
layout: provider
mcp_servers:
- description: Remote MCP server at glowbar.com over streamable HTTP; 13 tools listed.
  name: Glowbar UCP Commerce MCP
  slug: glowbar-ucp-commerce-mcp
modified: '2026-08-22'
name: Glowbar
nav: Providers
network: true
overview: 'Glowbar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Retail, and Commerce.


  Glowbar''s developer surface includes engineering blog, support, pricing, signup flow, and 13 more developer resources.'
plans:
- name: Glowbar Plans Pricing
  plan_count: 0
  slug: glowbar-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Glowbar Rate Limits
  slug: glowbar-rate-limits
scopes:
- name: Glowbar Scopes
  scope_count: 4
  slug: glowbar-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.8
  provenance:
    agentic_access: derived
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
screenshot: https://apis.io/screenshots/glowbar/glowbar-2026-09-02T145614.png
security:
- kind: authentication
  name: Glowbar Authentication
  slug: glowbar-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Glowbar Domain Security
  slug: glowbar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: glowbar-cart-and-checkout
  slug: glowbar-cart-and-checkout
  url: https://artifacts.apis.io/glowbar/skills/glowbar-cart-and-checkout.md
- name: glowbar-catalog-search
  slug: glowbar-catalog-search
  url: https://artifacts.apis.io/glowbar/skills/glowbar-catalog-search.md
slug: glowbar
tags:
- Company
- Skincare
- Beauty
- Retail
- Commerce
- E-Commerce
- Consumer Services
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Membership
website: https://glowbar.com/
---
