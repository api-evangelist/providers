---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    markdown_negotiation: na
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dukesell/plans/dukesell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dukesell-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dukesell/hosts/dukesell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dukesell-hosts.yml
- group: build
  href: https://artifacts.apis.io/dukesell/integrations/dukesell-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dukesell-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dukesell/vendors/dukesell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dukesell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dukesell/security/dukesell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dukesell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dukesell.com
- group: commercial
  title: ''
  type: Pricing
  url: https://dukesell.com/#pricing
- group: company
  title: ''
  type: Blog
  url: https://dukesell.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.dukesell.com/start
- group: start
  title: ''
  type: Login
  url: https://app.dukesell.com/start/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dukesell.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dukesell.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://dukesell.com/integrations
- group: other
  title: ''
  type: Email
  url: mailto:hello@dukesell.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duke-sell-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/DukesellAI
created: '2026-12-15'
description: DukeSell (DukeSell, Inc., Y Combinator-backed) is a no-code commerce platform that creates an online store for a business, connects its products, payments and fulfilment, and adds Duke, an AI shopping assistant customers can talk to, type to or shop with normally. It supports voice shopping in many languages (including Twi, Pidgin, Yoruba, Hausa, Igbo and Swahili), chat checkout, point of sale, bookings, subscriptions, multi-currency payments, inventory, shipping and a Shopify integration.
image: https://dukesell.com/duke-mark-512.png
layout: provider
modified: '2026-12-15'
name: DukeSell
nav: Providers
network: true
overview: 'DukeSell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Online Store, and Voice Commerce.


  DukeSell''s developer surface includes pricing, engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: DukeSell Plans Pricing
  plan_count: 3
  slug: dukesell-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: DukeSell Rate Limits
  slug: dukesell-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DukeSell Domain Security
  slug: dukesell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dukesell
tags:
- Company
- Commerce
- E-Commerce
- Online Store
- Voice Commerce
- AI Shopping Assistant
- Conversational Commerce
- Point-of-Sale
website: https://dukesell.com
---
