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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The agent-facing commerce surface for the UrbanStems store, implementing the Universal Commerce Protocol (dev.ucp.shopping) over MCP. Thirteen tools cover catalog search and lookup, product detail, ca
  name: UrbanStems Commerce MCP API
  slug: urbanstems-commerce-mcp-api
- description: The read-only storefront JSON endpoints UrbanStems documents for agents in its own /llms.txt and /agents.md — product JSON at /products/{handle}.json, collection product listings at /collections/{hand
  name: UrbanStems Storefront JSON API
  slug: urbanstems-storefront-json-api
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/urbanstems/security/urbanstems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbanstems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urbanstems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://urbanstems.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://help.urbanstems.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://urbanstems.com/blogs/news
- group: company
  title: ''
  type: BlogRSS
  url: https://urbanstems.com/blogs/news.atom
- group: start
  title: ''
  type: SignUp
  url: https://urbanstems.com/account/register
- group: start
  title: ''
  type: Login
  url: https://urbanstems.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urbanstems.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urbanstems.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbanstems
- group: agent
  href: https://artifacts.apis.io/urbanstems/mcp/urbanstems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urbanstems-mcp.yml
- group: build
  href: https://artifacts.apis.io/urbanstems/mcp/urbanstems-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/urbanstems-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/urbanstems/llms/urbanstems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urbanstems-llms.txt
- group: agent
  href: https://artifacts.apis.io/urbanstems/well-known/urbanstems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urbanstems-well-known.yml
- group: auth
  href: https://artifacts.apis.io/urbanstems/authentication/urbanstems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urbanstems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/urbanstems/scopes/urbanstems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/urbanstems-scopes.yml
- group: design
  href: https://artifacts.apis.io/urbanstems/conventions/urbanstems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/urbanstems-conventions.yml
- group: design
  href: https://artifacts.apis.io/urbanstems/conventions/urbanstems-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/urbanstems-conventions.yml
- group: design
  href: https://artifacts.apis.io/urbanstems/errors/urbanstems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/urbanstems-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/urbanstems/rate-limits/urbanstems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/urbanstems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/urbanstems/plans/urbanstems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urbanstems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/urbanstems/lifecycle/urbanstems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/urbanstems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/urbanstems/conformance/urbanstems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urbanstems-conformance.yml
- group: design
  href: https://artifacts.apis.io/urbanstems/data-model/urbanstems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/urbanstems-data-model.yml
- group: agent
  href: https://artifacts.apis.io/urbanstems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/urbanstems/packages/urbanstems-packages.yml
  title: ''
  type: Packages
  url: packages/urbanstems-packages.yml
- group: commercial
  href: https://artifacts.apis.io/urbanstems/terms/urbanstems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urbanstems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urbanstems/privacy/urbanstems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urbanstems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urbanstems/eligibility/urbanstems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urbanstems-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/urbanstems/ai-preferences/urbanstems-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/urbanstems-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/urbanstems/data-license/urbanstems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/urbanstems-data-license.yml
created: '2026-09-02'
description: 'UrbanStems is a direct-to-consumer flower and gifting company founded on Valentine''s Day 2014 in Washington, DC, selling modern bouquets, plants, gifts and centerpieces with same-day delivery in major US cities and next-day delivery nationwide, sourced through a vertically integrated supply chain that buys direct from Rainforest Alliance Certified farms. Its storefront runs on Shopify at urbanstems.com, and the company exposes a genuine agent-facing commerce surface rather than a developer API program: a published /llms.txt and /agents.md, a /.well-known/ucp merchant profile implementing the Universal Commerce Protocol (UCP 2026-08-25), and a live unauthenticated Model Context Protocol endpoint offering thirteen catalog, cart, checkout and order tools that lets an agent search the catalog and drive a buyer-approved purchase end to end.'
image: https://urbanstems.com/cdn/shop/t/637/assets/organization-image_large.png?v=133620255960512887901788204824
layout: provider
mcp_servers:
- description: Remote MCP server at 274513-24.myshopify.com.
  name: UrbanStems Model Context Protocol servers
  slug: urbanstems-model-context-protocol-servers
modified: '2026-09-02'
name: UrbanStems
nav: Providers
network: true
overview: 'UrbanStems is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and Flowers.


  UrbanStems'' developer surface includes documentation, support, engineering blog, signup flow, authentication, and 27 more developer resources.'
plans:
- name: UrbanStems Plans Pricing
  plan_count: 0
  slug: urbanstems-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: UrbanStems Rate Limits
  slug: urbanstems-rate-limits
scopes:
- name: UrbanStems Scopes
  scope_count: 4
  slug: urbanstems-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 26.2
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
screenshot: https://apis.io/screenshots/urbanstems/urbanstems-2026-10-11T131535.png
security:
- kind: authentication
  name: UrbanStems Authentication
  slug: urbanstems-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: UrbanStems Domain Security
  slug: urbanstems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: urbanstems-build-a-gift-order
  slug: urbanstems-build-a-gift-order
  url: https://artifacts.apis.io/urbanstems/skills/urbanstems-build-a-gift-order.md
- name: urbanstems-complete-purchase-safely
  slug: urbanstems-complete-purchase-safely
  url: https://artifacts.apis.io/urbanstems/skills/urbanstems-complete-purchase-safely.md
- name: urbanstems-find-flowers
  slug: urbanstems-find-flowers
  url: https://artifacts.apis.io/urbanstems/skills/urbanstems-find-flowers.md
slug: urbanstems
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Flowers
- Gifting
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Direct to Consumer
website: https://urbanstems.com/
---
