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
api_count: 1
apis:
- description: The Universal Commerce Protocol (UCP) shopping service for the Rad Power Bikes online store, exposed over MCP. Anonymous tools/list returns 13 tools covering catalog search and lookup, product detail,
  name: Rad Power Bikes UCP Commerce MCP
  slug: rad-power-bikes-ucp-commerce-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/rad-power-bikes/rate-limits/rad-power-bikes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rad-power-bikes-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.radpowerbikes.com/blogs/the-scenic-route.atom
- group: company
  title: ''
  type: Website
  url: https://www.radpowerbikes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.radpowerbikes.com/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.radpowerbikes.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.radpowerbikes.com/pages/support
- group: company
  title: ''
  type: Blog
  url: https://www.radpowerbikes.com/blogs/the-scenic-route
- group: start
  title: ''
  type: SignUp
  url: https://www.radpowerbikes.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.radpowerbikes.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.radpowerbikes.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/rad-power-bikes/well-known/rad-power-bikes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rad-power-bikes-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/rad-power-bikes/plans/rad-power-bikes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rad-power-bikes-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rad-power-bikes/lifecycle/rad-power-bikes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rad-power-bikes-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/rad-power-bikes/security/rad-power-bikes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rad-power-bikes-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rad-power-bikes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rad-power-bikes/terms/rad-power-bikes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rad-power-bikes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rad-power-bikes/privacy/rad-power-bikes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rad-power-bikes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rad-power-bikes/eligibility/rad-power-bikes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rad-power-bikes-eligibility.yml
created: '2026-08-26'
description: 'Rad Power Bikes is a Seattle-based direct-to-consumer electric bicycle maker, selling cargo, utility, commuter and off-road ebikes plus parts, accessories and service plans through its own online store and a small network of RadRetail locations. The company filed for Chapter 11 in December 2025 and its assets were acquired by Life Electric Vehicles Holdings in March 2026; the store continues to operate at radpowerbikes.com. Rad Power Bikes publishes no developer program, no public REST OpenAPI and no partner API portal. It does, however, expose a real, anonymous, machine-readable agent commerce surface on its own domain: a Universal Commerce Protocol (UCP) discovery document at /.well-known/ucp, agent instructions at /agents.md and /llms.txt, and a live MCP endpoint at /api/ucp/mcp that answers tools/list without credentials with 13 catalog, cart, checkout and order tools. That surface is Shopify platform infrastructure, provisioned per-store and served from the merchant''s
  own hosts.'
image: https://cdn.shopify.com/s/files/1/0799/9645/files/RPB-logo-US_1af3a809-34a2-4783-bb7f-12074e8c0357.png?v=1626972856
layout: provider
mcp_servers:
- description: Rad Power Bikes serves a live, anonymous MCP endpoint on its own domain implementing the Universal Commerce Protocol (UCP) shopping service. An unauthenticated POST of {"jsonrpc":"2.0","id":1,"method"
  name: Rad Power Bikes UCP Commerce MCP
  slug: rad-power-bikes-ucp-commerce-mcp
modified: '2026-10-06'
name: Rad Power Bikes
nav: Providers
network: true
overview: 'Rad Power Bikes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Bikes, Micromobility, E-Commerce, and Retail.


  Rad Power Bikes'' developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: Rad Power Bikes Plans Pricing
  plan_count: 0
  slug: rad-power-bikes-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Rad Power Bikes Rate Limits
  slug: rad-power-bikes-rate-limits
scopes:
- name: Rad Power Bikes Scopes
  scope_count: 4
  slug: rad-power-bikes-scopes
  summary_line: 4 scopes · authorization_code/refresh_token
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.7
  coverage:
    artifact_dirs: 25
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
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.7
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
screenshot: https://apis.io/screenshots/rad-power-bikes/rad-power-bikes-2026-09-02T152746.png
security:
- kind: authentication
  name: Rad Power Bikes Authentication
  slug: rad-power-bikes-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rad Power Bikes Domain Security
  slug: rad-power-bikes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: rad-power-bikes-catalog-research
  slug: rad-power-bikes-catalog-research
  url: https://artifacts.apis.io/rad-power-bikes/skills/rad-power-bikes-catalog-research.md
- name: rad-power-bikes-guided-purchase
  slug: rad-power-bikes-guided-purchase
  url: https://artifacts.apis.io/rad-power-bikes/skills/rad-power-bikes-guided-purchase.md
slug: rad-power-bikes
tags:
- Company
- Electric Bikes
- Micromobility
- E-Commerce
- Retail
- Consumer Products
- Agentic Commerce
- Shopify
- MCP
- Universal Commerce Protocol
website: https://www.radpowerbikes.com/
---
