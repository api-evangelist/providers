---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The agent-facing commerce surface of Oatside''s Singapore direct-to-consumer storefront. Implements the Universal Commerce Protocol (UCP) 2026-04-08 over MCP: an anonymous tools/list returns 13 tools c'
  name: Oatside SG Storefront UCP / MCP
  slug: oatside-sg-storefront-ucp-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/oatside/rate-limits/oatside-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oatside-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://oatside.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shop.oatside.com/agents.md
- group: agent
  href: https://artifacts.apis.io/oatside/llms/oatside-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oatside-llms.txt
- group: agent
  href: https://artifacts.apis.io/oatside/well-known/oatside-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oatside-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oatside.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oatside.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://oatside.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://oatside.com/the-oatside-of-life/
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.oatside.com/
- group: commercial
  href: https://artifacts.apis.io/oatside/plans/oatside-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oatside-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/oatside/security/oatside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oatside-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oatside/terms/oatside-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oatside-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oatside/privacy/oatside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oatside-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oatside/eligibility/oatside-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oatside-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oatside/data-license/oatside-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oatside-data-license.yml
created: '2026-08-26'
description: 'Oatside is a Southeast Asian oat milk brand founded in Singapore in 2020 by Benedict Lim, operating as one of Asia''s only "full-stack" plant-milk companies — it controls sourcing, R&D and manufacturing from its own facility in Java, Indonesia, using Australian oats. Its barista-oriented range (Barista Blend, Espresso Roast, Caffe Latte, Chocolate, Chocolate Malt, Matcha, Caramel Macchiato) is sold through independent cafes and retail across Singapore, Hong Kong, Indonesia, Vietnam, Thailand, Cambodia, the Philippines, Malaysia, Taiwan, India, the Middle East and Australia. Oatside is a consumer packaged goods company and publishes no developer program, but its direct-to-consumer Shopify storefront exposes a live, anonymous, agent-callable commerce surface: a Universal Commerce Protocol (UCP) merchant profile and an MCP endpoint serving 13 catalog, cart and checkout tools, plus a published agents.md and llms.txt.'
image: https://oatside.com/wp-content/uploads/2026/07/oatside-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at shop.oatside.com; 13 tools listed.
  name: Oatside SG Storefront UCP/MCP Server
  slug: oatside-sg-storefront-ucp-mcp-server
modified: '2026-08-26'
name: Oatside
nav: Providers
network: true
overview: 'Oatside is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Oat Milk, and Plant-Based.


  Oatside''s developer surface includes documentation, support, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Oatside Plans Pricing
  plan_count: 0
  slug: oatside-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Oatside Rate Limits
  slug: oatside-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oatside/oatside-2026-09-02T150820.png
security:
- kind: authentication
  name: Oatside Authentication
  slug: oatside-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Oatside Domain Security
  slug: oatside-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oatside
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Oat Milk
- Plant-Based
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Retail
- Singapore
- Southeast Asia
website: https://oatside.com/
---
