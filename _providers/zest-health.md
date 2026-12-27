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
  href: https://artifacts.apis.io/zest-health/plans/zest-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zest-health-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zest-health/hosts/zest-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zest-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/zest-health/vendors/zest-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zest-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.zesthealth.com/press/eczema-and-ckd-is-there-a-link
- group: docs
  title: ''
  type: Documentation
  url: https://www.zesthealth.com/guides/adbry-mg
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zesthealth.com/categories/getting-started-with-zest
- group: auth
  href: https://artifacts.apis.io/zest-health/security/zest-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zest-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zesthealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zesthealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.zesthealth.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zesthealth.com/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zesthealth.com/
- group: start
  title: ''
  type: Login
  url: https://member.joinzest.com/account/welcome/
- group: company
  title: ''
  type: About
  url: https://www.zesthealth.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.zesthealth.com/careers
- group: company
  title: ''
  type: Partners
  url: https://www.zesthealth.com/partners
created: '2026-12-02'
description: Zest Health (legal entity Zest Dermatology, Inc.) is a virtual dermatology provider that focuses only on psoriasis and eczema. Patients get next-day virtual appointments, 24/7 support and personalized, remission-focused care from dermatology clinicians. Zest also partners with employers and health plans to deliver value-based specialty dermatology that helps manage rising pharmacy and biologic costs. It runs a member portal and a public trust center. No public developer API or developer portal was found on its site. The record came from a secondary-market (Nasdaq Private Market) listing.
image: https://cdn.prod.website-files.com/677ee1765e5a55f75e3c20f5/6afb4251dda9cf400942af51_b8ee0ea3d568418ee4e3b30a26d5347f_zest-health-og.svg
layout: provider
modified: '2026-12-02'
name: Zest Health
nav: Providers
network: true
overview: 'Zest Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dermatology, Telehealth, and Virtual Care.


  Zest Health''s developer surface includes documentation, getting-started guide, engineering blog, support, and 12 more developer resources.'
plans:
- name: Zest Health Plans Pricing
  plan_count: 1
  slug: zest-health-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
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
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zest Health Domain Security
  slug: zest-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zest-health
tags:
- Company
- Healthcare
- Dermatology
- Telehealth
- Virtual Care
- Psoriasis
- Eczema
- Value-Based Care
website: https://www.zesthealth.com/
---
