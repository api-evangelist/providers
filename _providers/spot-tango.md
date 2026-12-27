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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/spot-tango/plans/spot-tango-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spot-tango-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/spot-tango/llms/spot-tango-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spot-tango-llms.txt
- group: other
  href: https://artifacts.apis.io/spot-tango/hosts/spot-tango-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spot-tango-hosts.yml
- group: other
  href: https://artifacts.apis.io/spot-tango/vendors/spot-tango-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spot-tango-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.spotandtango.com/faq?a=How-do-I-contact-customer-support---id--IKoHhdLiR3SYrMUbeS90EQ
- group: docs
  title: ''
  type: Documentation
  url: https://dev.spotandtango.com/
- group: auth
  href: https://artifacts.apis.io/spot-tango/security/spot-tango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spot-tango-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotandtango.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spotandtango.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.spotandtango.com/faq
- group: start
  title: ''
  type: Login
  url: https://shop.spotandtango.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotandtango.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotandtango.com/privacy-policy
created: '2026-12-22'
description: Spot & Tango is a direct-to-consumer fresh dog food delivery service. Customers build a personalized meal plan for their dog and receive human-grade fresh meals and its freeze-dried 'UnKibble' recipes made from real ingredients, shipped on a subscription basis. The company runs its storefront and customer accounts at spotandtango.com; it publishes no public developer API or developer documentation.
image: https://cdn.spotandtango.com/Social/snt-og.gif
layout: provider
modified: '2026-12-24'
name: Spot & Tango
nav: Providers
network: true
overview: 'Spot & Tango is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Food, Dog Food, Direct to Consumer, and Subscription.


  Spot & Tango''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Spot & Tango Plans Pricing
  plan_count: 3
  slug: spot-tango-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spot & Tango Domain Security
  slug: spot-tango-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spot-tango
tags:
- Company
- Pet Food
- Dog Food
- Direct to Consumer
- Subscription
- E-Commerce
- Consumer Goods
website: https://www.spotandtango.com/
---
