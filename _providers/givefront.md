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
  href: https://artifacts.apis.io/givefront/plans/givefront-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/givefront-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/givefront/hosts/givefront-hosts.yml
  title: ''
  type: Hosts
  url: hosts/givefront-hosts.yml
- group: build
  href: https://artifacts.apis.io/givefront/integrations/givefront-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/givefront-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/givefront/vendors/givefront-vendors.yml
  title: ''
  type: Vendors
  url: vendors/givefront-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://givefront.com/blog-tag/developer
- group: auth
  href: https://artifacts.apis.io/givefront/security/givefront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/givefront-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://givefront.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.givefront.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.givefront.com/setup
- group: operate
  title: ''
  type: Support
  url: https://docs.givefront.com/support
- group: company
  title: ''
  type: Blog
  url: https://givefront.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://givefront.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://givefront.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.givefront.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://givefront.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://givefront.com/legal/privacy
created: '2026-12-16'
description: Givefront is nonprofit spend management software operated by Clav Inc. (a Y Combinator-backed company). It issues nonprofit corporate cards with built-in spend controls and approvals, tracks expenses and receipts in real time, manages budgets and grant/program spend, handles bill pay, sales-tax exemption and accounting sync, and keeps organizations audit-ready. Cards are issued through partners CapitalOS and First Internet Bank. Its public documentation is an end-user help center; no public developer API is advertised on its site.
image: https://cdn.prod.website-files.com/67d358319aca5c5c364c81c1/68260ed13a5f0c1bb63afeb9_Screenshot%202025-05-15%20at%208.57.02%E2%80%AFAM.png
layout: provider
modified: '2026-12-16'
name: Givefront
nav: Providers
network: true
overview: 'Givefront is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Spend Management, Corporate Cards, and Expense Management.


  Givefront''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
plans:
- name: Givefront Plans Pricing
  plan_count: 2
  slug: givefront-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 22.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Givefront Domain Security
  slug: givefront-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: givefront
tags:
- Company
- Non-Profit
- Spend Management
- Corporate Cards
- Expense Management
- Fintech
- Payments
website: https://givefront.com
---
