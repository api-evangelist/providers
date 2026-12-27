---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/winnie/plans/winnie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/winnie-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/winnie/hosts/winnie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/winnie-hosts.yml
- group: other
  href: https://artifacts.apis.io/winnie/vendors/winnie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/winnie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/winnie/security/winnie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winnie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://winnie.com
- group: operate
  title: ''
  type: Support
  url: https://support.winnie.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winnie.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winnie.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://support.winnie.com/what-is-winnie-pro
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://support.winnie.com/how-do-i-exercise-my-rights-under-the-california-consumer-privacy-act-ccpa
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://winnie.com/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://support.winnie.com/learn-about-moderation
coverage:
  checked: '2026-12-24'
  detail: Winnie's readable surfaces (the full support.winnie.com help center, its enterprise section on market and pacing reports, and the privacy, terms and copyright pages) describe a consumer child care marketplace with no API, developer docs, SDK or integration listing, while the winnie.com homepage and product pages answer every automated client, including a headless browser, with a DataDome 403 challenge.
  evidence:
  - status: 200
    url: https://support.winnie.com/sitemap.xml
  - status: 200
    url: https://support.winnie.com/for-enterprise-customers
  - status: 200
    url: https://winnie.com/terms
  - status: 403
    url: https://winnie.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Winnie (Winnie, Inc., San Mateo, California) runs a child care marketplace on the web and iPhone that helps parents discover daycares, preschools and other local programs, with descriptions, photos, tuition, licensing status and availability, while child care providers use it to fill open spaces, build wait lists and buy promotion through the Winnie Pro subscription. Winnie publishes no public developer API.
layout: provider
modified: '2026-12-24'
name: Winnie
nav: Providers
network: true
overview: 'Winnie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Marketplace, Parenting, and Education.


  Winnie''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: Winnie Plans Pricing
  plan_count: 1
  slug: winnie-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 13.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Winnie Domain Security
  slug: winnie-domain-security
  summary_line: TLSv1.2 · DMARC
slug: winnie
tags:
- Company
- Childcare
- Marketplace
- Parenting
- Education
- Consumer
website: https://winnie.com
---
