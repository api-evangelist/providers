---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getflex-com/llms/getflex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getflex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getflex-com/hosts/getflex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getflex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getflex-com/vendors/getflex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getflex-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getflex.com/legal/terms-referral-program
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getflex.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getflex.com/legal/pricing-updates-faq
- group: company
  title: ''
  type: Newsroom
  url: https://getflex.com/blog-page/newsroom
- group: company
  title: ''
  type: Blog
  url: https://getflex.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.getflex.com/
- group: auth
  href: https://artifacts.apis.io/getflex-com/security/getflex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getflex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getflex.com
coverage:
  checked: '2026-10-22'
  detail: No public API documentation or machine‑readable contract was found on getflex.com.
  evidence:
  - status: 404
    url: https://getflex.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-10-22'
description: Flex is a financial‑technology bill‑payment app that lets consumers split rent, mortgage, car payments and everyday bills such as utilities, phone, internet and insurance. Users choose a second payment date while Flex pays the biller the full amount up‑front. The service includes a monthly membership fee, processing and split fees, and can report on‑time rent payments to the major credit bureaus.
image: https://cdn.prod.website-files.com/69a1b0e50ebde6e2633ccfc5/69cd3d7f3d608d02b4a2858a_logo-seo%20(1)%201.svg
layout: provider
modified: '2026-10-22'
name: Flex
nav: Providers
network: true
overview: 'Flex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bill Splitting, Rent Payments, Mortgage Payments, Car Payments, and Utilities.


  Flex''s developer surface includes pricing, engineering blog, documentation, and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getflex-com/getflex-com-2026-11-03T132714.png
security:
- kind: domain-security
  name: Flex Domain Security
  slug: getflex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getflex-com
tags:
- Bill Splitting
- Rent Payments
- Mortgage Payments
- Car Payments
- Utilities
- Financial Technology
- Credit Reporting
website: https://www.getflex.com
---
