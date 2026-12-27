---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/superbar/plans/superbar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superbar-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.superbar.ai/security
- group: other
  href: https://artifacts.apis.io/superbar/hosts/superbar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superbar-hosts.yml
- group: build
  href: https://artifacts.apis.io/superbar/integrations/superbar-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/superbar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/superbar/vendors/superbar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superbar-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.superbar.ai/
- group: auth
  href: https://artifacts.apis.io/superbar/security/superbar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superbar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superbar/security/superbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superbar-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.superbar.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superbar.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.superbar.ai
- group: operate
  title: ''
  type: Support
  url: https://www.superbar.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superbar.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.superbar.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.superbar.ai/api/mcp
  - status: 200
    url: http://www.superbar.ai
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Superbar is a New York-founded, Y Combinator-backed ecommerce company that brings a TikTok-style immersive scrolling experience into merchant storefronts: a full-screen vertical shopping feed, Motion Studio for turning product stills into native video and animation with AI, and an algorithmic feed that re-ranks products per shopper from swipe, pause and tap signals. It installs into Shopify, WooCommerce or other stacks via a snippet/SDK and is sold as a managed subscription (Pro and Enterprise); it publishes no public developer API or API documentation.'
image: https://www.superbar.ai/__l5e/og-image/vDg0b8MzdP0fte_JZ_14jnY0Tmz_zMOFJ1c-YTvkJ4M/ece35a79-ead8-4553-8fca-7bd098602268/id-preview-235c494f--6af59eae-f462-416c-9bc3-bd28549870a0.lovable.app-1782002604169.png
layout: provider
modified: '2026-12-24'
name: Superbar
nav: Providers
network: true
overview: 'Superbar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Personalization, product:video, and Shopping Feed.


  Superbar''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: Superbar Plans Pricing
  plan_count: 2
  slug: superbar-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Superbar Rate Limits
  slug: superbar-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superbar Domain Security
  slug: superbar-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Superbar Vulnerability Disclosure
  slug: superbar-vulnerability-disclosure
  summary_line: contact published
slug: superbar
tags:
- Company
- E-Commerce
- Personalization
- product:video
- Shopping Feed
- Artificial Intelligence
- Conversion Optimization
website: https://www.superbar.ai/
---
