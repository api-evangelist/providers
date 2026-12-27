---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hotplate/plans/hotplate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotplate-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hotplate/well-known/hotplate-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hotplate-help-security.txt
- group: agent
  href: https://artifacts.apis.io/hotplate/well-known/hotplate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotplate-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotplate/hosts/hotplate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotplate-hosts.yml
- group: build
  href: https://artifacts.apis.io/hotplate/integrations/hotplate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hotplate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hotplate/vendors/hotplate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotplate-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.hotplate.com/en/collections/18465761-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hotplate.com/
- group: auth
  href: https://artifacts.apis.io/hotplate/security/hotplate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotplate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hotplate.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hotplate.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.blog.hotplate.com/
- group: operate
  title: ''
  type: Support
  url: https://help.hotplate.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://portal.hotplate.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://portal.hotplate.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hotplate.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hotplate.com/privacypolicy
created: '2026-12-16'
description: Hotplate (Hotplate.com, Inc., San Francisco, California; Y Combinator-backed) is a website builder and order-management backend for independent chefs and home cooks selling food to local customers. Its platform covers online ordering drops, pickup and delivery scheduling, payments, and customer tools such as text and email notifications. Hotplate does not publish a public developer API or API documentation; chefs work through its web portal.
image: https://framerusercontent.com/images/mXOEkLAlrYl4yqvlmqISjHcMGU.png
layout: provider
modified: '2026-12-16'
name: Hotplate
nav: Providers
network: true
overview: 'Hotplate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Restaurant, Online Ordering, and E-Commerce.


  Hotplate''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, signup flow, and 11 more developer resources.'
plans:
- name: Hotplate Plans Pricing
  plan_count: 1
  slug: hotplate-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Hotplate Rate Limits
  slug: hotplate-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hotplate Domain Security
  slug: hotplate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotplate
tags:
- Company
- Food
- Restaurant
- Online Ordering
- E-Commerce
- Chefs
- Small Business
- Y Combinator
website: https://www.hotplate.com/
---
