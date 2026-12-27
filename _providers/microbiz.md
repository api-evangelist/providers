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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MicroBiz provides a cloud point‑of‑sale platform for small businesses.
  name: MicroBiz POS API
  slug: microbiz-pos-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/microbiz/plans/microbiz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microbiz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/microbiz/llms/microbiz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microbiz-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microbiz.com/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://www.microbiz.com/register-for-one-on-one-demo/
- group: auth
  title: ''
  type: Security
  url: https://www.microbiz.com/security/
- group: company
  title: ''
  type: Blog
  url: https://www.microbiz.com/blog/
- group: agent
  href: https://artifacts.apis.io/microbiz/well-known/microbiz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microbiz-well-known.yml
- group: other
  href: https://artifacts.apis.io/microbiz/hosts/microbiz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microbiz-hosts.yml
- group: other
  href: https://artifacts.apis.io/microbiz/vendors/microbiz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/microbiz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/microbiz/security/microbiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microbiz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.microbiz.com
created: '2026-12-15'
description: MicroBiz offers cloud‑based point of sale, order management and inventory management software for independent retailers. The platform supports businesses such as appliance, furniture, feed and farm, nursery and garden, pool and spa, uniform and firearms stores, handling special orders, work orders, layaways, credit accounts/AR, serial numbers and multi‑store inventory. It integrates with QuickBooks Online, WooCommerce and other third‑party apps.
image: https://www.microbiz.com/wp-content/uploads/2026/06/0-d0651daf-4161-41f4-8570-4467b9990bf7-512x512.jpg
layout: provider
modified: '2026-12-15'
name: Microbiz
nav: Providers
network: true
overview: 'Microbiz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, Retail Management, Inventory, Order Management, and Multi Store.


  Microbiz''s developer surface includes signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: Microbiz Plans Pricing
  plan_count: 8
  slug: microbiz-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 17.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.1
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Microbiz Domain Security
  slug: microbiz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microbiz
tags:
- Point-of-Sale
- Retail Management
- Inventory
- Order Management
- Multi Store
- Integration
- Small Business
website: https://www.microbiz.com
---
