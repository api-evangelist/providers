---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: Advertised API for connecting a Scotch account to other tools and apps with secure access to store inventory and customer data. Scotch publishes no public reference, base URL or contract; access is ar
  name: Scotch API
  slug: scotch-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/scotch/well-known/scotch-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scotch-help-security.txt
- group: commercial
  href: https://artifacts.apis.io/scotch/plans/scotch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scotch-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/scotch/well-known/scotch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scotch-well-known.yml
- group: other
  href: https://artifacts.apis.io/scotch/hosts/scotch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scotch-hosts.yml
- group: build
  href: https://artifacts.apis.io/scotch/integrations/scotch-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scotch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scotch/vendors/scotch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scotch-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.scotchpos.com/
- group: auth
  href: https://artifacts.apis.io/scotch/security/scotch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scotch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scotchpos.com/
- group: company
  title: ''
  type: Blog
  url: https://scotchpos.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.scotchpos.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://scotchpos.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.scotchpos.com/en/
- group: build
  title: ''
  type: Integrations
  url: https://scotchpos.com/integrations/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scotchpos.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scotchpos.com/terms-and-conditions/
- group: company
  title: ''
  type: About
  url: https://scotchpos.com/about/
coverage:
  checked: '2026-12-23'
  detail: scotchpos.com/integrations advertises a "Scotch API" for inventory and customer data with no link, and neither the site, its sitemap nor the 130-article Intercom help center publishes a reference; the only app host (app.scotchpos.com) redirects to a merchant sign-in.
  evidence:
  - status: 200
    url: https://scotchpos.com/integrations/
  - status: 302
    url: https://app.scotchpos.com/
  - status: 200
    url: https://help.scotchpos.com/en/collections/19724215-integrations
  - status: 200
    url: https://api.scotchpos.com/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Scotch (scotchpos.com) is a point-of-sale and back-office operating system built exclusively for independent liquor retailers, combining checkout, card processing, inventory, AI-assisted ordering, automated invoice receiving and analytics. It syncs real-time inventory and pricing to delivery apps and e-commerce platforms such as DoorDash, Uber Eats, BottleCapps and City Hive, exports sales to QuickBooks, and advertises a Scotch API for custom connections to inventory and customer data, though no public API reference is published. Backed by First Round Capital; Series A led by VMG Partners.
image: https://scotchwp.wpenginepowered.com/wp-content/uploads/2025/04/OpenGraph-1.jpg
layout: provider
modified: '2026-12-23'
name: Scotch
nav: Providers
network: true
overview: 'Scotch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, Retail, Liquor Stores, Inventory, and Payments.


  Scotch''s developer surface includes documentation, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Scotch Plans Pricing
  plan_count: 1
  slug: scotch-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Scotch Rate Limits
  slug: scotch-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scotch Domain Security
  slug: scotch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scotch
tags:
- Point-of-Sale
- Retail
- Liquor Stores
- Inventory
- Payments
- Integration
- Company
website: https://scotchpos.com/
---
