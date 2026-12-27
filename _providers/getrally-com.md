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
  href: https://artifacts.apis.io/getrally-com/plans/getrally-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getrally-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/getrally-com/hosts/getrally-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrally-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getrally-com/vendors/getrally-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getrally-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getrally.com/
- group: auth
  href: https://artifacts.apis.io/getrally-com/security/getrally-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrally-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getrally.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getrally.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.getrally.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getrally.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.getrally.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.getrally.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrally.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrally.com/privacy-policy
created: '2026-12-16'
description: Rally (operated by Rally Europe B.V., Y Combinator backed, Berlin) offers prepaid Visa business cards, virtual cards and fleet fuel cards with built-in expense management for European teams. Employees and drivers send receipts over WhatsApp or email, and Rally's AI AutoMatch reads them, matches them to card transactions, captures VAT and exports to DATEV, CSV, Excel or JSON. No public developer API, API documentation or developer portal was found on getrally.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-12-16'
name: Rally
nav: Providers
network: true
overview: 'Rally is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Cards, Expense Management, Fintech, and Fuel Cards.


  Rally''s developer surface includes documentation, pricing, engineering blog, support, signup flow, and 8 more developer resources.'
plans:
- name: Rally Plans Pricing
  plan_count: 7
  slug: getrally-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rally Domain Security
  slug: getrally-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getrally-com
tags:
- Company
- Business Cards
- Expense Management
- Fintech
- Fuel Cards
- Payments
- Fleet Management
website: https://www.getrally.com/
---
