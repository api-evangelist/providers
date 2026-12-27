---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: other
  href: https://artifacts.apis.io/uwill/hosts/uwill-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uwill-hosts.yml
- group: other
  href: https://artifacts.apis.io/uwill/vendors/uwill-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uwill-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://uwill.com/news/
- group: auth
  href: https://artifacts.apis.io/uwill/security/uwill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uwill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uwill.com/
- group: company
  title: ''
  type: Blog
  url: https://uwill.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://uwill.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.uwill.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uwill.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uwill.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uwilltech/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/uwilltech
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/uwill
created: '2026-12-24'
description: Uwill is a mental health and wellness platform for colleges, universities and K-12 school districts. It matches students with licensed therapists based on preferences and availability, offering teletherapy counseling, 24/7/365 crisis support (uHelp), psychiatric care, wellness programming and basic-needs assistance. Its mission is to expand mental health access and services to schools through technology-enabled care models. Uwill has no publicly documented developer API.
image: https://uwill.com/wp-content/uploads/2024/03/weblogo.svg
layout: provider
modified: '2026-12-24'
name: Uwill
nav: Providers
network: true
overview: 'Uwill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Teletherapy, Higher Education, and K-12 Education.


  Uwill''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Uwill Plans Pricing
  plan_count: 0
  slug: uwill-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Uwill Rate Limits
  slug: uwill-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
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
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uwill Domain Security
  slug: uwill-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uwill
tags:
- Company
- Mental Health
- Teletherapy
- Higher Education
- K-12 Education
- Student Wellness
- Healthcare
website: https://uwill.com/
---
