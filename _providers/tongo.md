---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  href: https://artifacts.apis.io/tongo/plans/tongo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tongo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tongo/hosts/tongo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tongo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tongo/vendors/tongo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tongo-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.gettongo.com/signup
- group: docs
  title: ''
  type: Documentation
  url: https://help.gettongo.com/
- group: auth
  href: https://artifacts.apis.io/tongo/security/tongo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tongo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gettongo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gettongo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.gettongo.com/resources/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.gettongo.com/resources/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gettongo.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gettongo.com/data-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tongofinancial
- group: company
  title: ''
  type: Twitter
  url: https://x.com/gettongo
created: '2026-12-23'
description: Tongo is a New York-based financial technology company (not a bank) that builds financial tools for commission-based professionals, primarily real estate agents. Its Tongo Wallet provides accounts, cards and budgeting "pockets" designed around irregular commission income, and its Commission Advance product gives agents early access to eligible pending commissions before a deal closes. Tongo also works with brokerages to automate commission income distribution. The company is privately held and listed on Nasdaq Private Market, which links it to gettongo.com. It does not publish a public developer API or developer documentation.
image: https://cdn.prod.website-files.com/6734f7c8214b4d29d76816f8/676b1274456275e185746e7e_tongologo256.png
layout: provider
modified: '2026-12-25'
name: Tongo
nav: Providers
network: true
overview: 'Tongo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Real Estate, Commission Advance, and Banking.


  Tongo''s developer surface includes signup flow, documentation, engineering blog, support, FAQ, and 9 more developer resources.'
plans:
- name: Tongo Plans Pricing
  plan_count: 2
  slug: tongo-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Tongo Rate Limits
  slug: tongo-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 17.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tongo Domain Security
  slug: tongo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tongo
tags:
- Company
- Fintech
- Real Estate
- Commission Advance
- Banking
- Personal Finance
- Payments
website: https://www.gettongo.com/
---
