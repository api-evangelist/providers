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
- group: agent
  href: https://artifacts.apis.io/getprospa-com/llms/getprospa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getprospa-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getprospa-com/hosts/getprospa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getprospa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getprospa-com/vendors/getprospa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getprospa-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getprospa-com/security/getprospa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getprospa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getprospa.com/
- group: company
  title: ''
  type: AboutUs
  url: https://getprospa.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://getprospa.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.getprospa.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.getprospa.com/signin
- group: operate
  title: ''
  type: Support
  url: mailto:help@getprospa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getprospa.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getprospa.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prospabank
- group: other
  title: ''
  type: X
  url: https://x.com/ProspaHQ
created: '2026-12-16'
description: Prospa is a fintech that provides business banking for small and medium-sized businesses, primarily in Nigeria. Businesses can open a business account online, access business loans and invoice financing, issue expense cards, manage spending, send invoices and make investments through its web app and mobile apps. Prospa describes itself as a global fintech offering its services through licensed and regulated institutions in each jurisdiction where it operates. It is backed by Y Combinator.
image: https://getprospa.com/wp-content/uploads/2023/11/favicon.png
layout: provider
modified: '2026-12-16'
name: Prospa
nav: Providers
network: true
overview: 'Prospa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Business Banking, Loans, and Expense Cards.


  Prospa''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
plans:
- name: Prospa Plans Pricing
  plan_count: 0
  slug: getprospa-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Prospa Rate Limits
  slug: getprospa-com-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prospa Domain Security
  slug: getprospa-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getprospa-com
tags:
- Company
- Fintech
- Business Banking
- Loans
- Expense Cards
- Spend Management
- Invoicing
- Nigeria
- Payments
website: https://getprospa.com/
---
