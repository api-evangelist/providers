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
  href: https://artifacts.apis.io/zoomcare/plans/zoomcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoomcare-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zoomcare/llms/zoomcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoomcare-llms.txt
- group: other
  href: https://artifacts.apis.io/zoomcare/hosts/zoomcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoomcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/zoomcare/vendors/zoomcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoomcare-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zoomcare/security/zoomcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoomcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoomcare.com/
- group: company
  title: ''
  type: About
  url: https://www.zoomcare.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.zoomcare.com/blog
- group: company
  title: ''
  type: News
  url: https://www.zoomcare.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoomcare.com/healthcare-pricing
- group: operate
  title: ''
  type: Support
  url: https://www.zoomcare.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.zoomcare.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.zoomcare.com/schedule
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoomcare.com/info/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoomcare.com/info/privacy-statement
- group: company
  title: ''
  type: Careers
  url: https://careers.zoomcare.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zoomcare
- group: company
  title: ''
  type: Twitter
  url: https://x.com/zoomcare
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zoomcare
created: '2026-12-01'
description: ZoomCare is a Pacific Northwest healthcare provider offering urgent care, primary care, specialty care and emergency care on demand through neighborhood clinics in Oregon (Portland, Salem, Eugene) and Washington (Seattle, Vancouver), plus video visits, same-day online scheduling, a patient portal and mobile apps, with published transparent pricing. No public developer API or developer portal was found on its website.
image: https://cdn.prod.website-files.com/5edaa80e81168beb57896d2f/609024c7caa7e2294313508a_img-graph.jpg
layout: provider
modified: '2026-12-01'
name: ZoomCare
nav: Providers
network: true
overview: 'ZoomCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Urgent Care, Primary Care, and Telehealth.


  ZoomCare''s developer surface includes engineering blog, product news, pricing, support, signup flow, and 14 more developer resources.'
plans:
- name: ZoomCare Plans Pricing
  plan_count: 12
  slug: zoomcare-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: ZoomCare Rate Limits
  slug: zoomcare-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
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
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZoomCare Domain Security
  slug: zoomcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zoomcare
tags:
- Company
- Healthcare
- Urgent Care
- Primary Care
- Telehealth
- Patient Scheduling
website: https://www.zoomcare.com/
---
