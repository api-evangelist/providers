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
  href: https://artifacts.apis.io/sparkschools/plans/sparkschools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkschools-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sparkschools/hosts/sparkschools-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sparkschools-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkschools/vendors/sparkschools-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sparkschools-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.sparkschools.co.za/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.workable.com/developers/partner-program/hris-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://developer.workable.com/
- group: auth
  href: https://artifacts.apis.io/sparkschools/security/sparkschools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkschools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkschools.co.za/
- group: company
  title: ''
  type: Blog
  url: https://www.sparkschools.co.za/spark-schools-blog-posts-news
- group: operate
  title: ''
  type: Support
  url: https://www.sparkschools.co.za/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sparkschools.co.za/tuition-fees
- group: start
  title: ''
  type: SignUp
  url: https://www.sparkschools.co.za/apply
- group: company
  title: ''
  type: Careers
  url: https://apply.workable.com/sparkschools/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/6703af5097c43447fde54ce5/671f12e1c6ee9f529d1971fb_Privacy_Policy_SPARK_Schools_v1.0_29_06_2021.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/6703af5097c43447fde54ce5/671f130b3a2a9305124c2c9d_Website_Terms_x_Conditions_V1_-_28_06_2021.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spark-schools/
- group: other
  title: ''
  type: X
  url: https://x.com/sparkschools
coverage:
  checked: '2026-12-24'
  detail: SPARK Schools is a South African private school network whose site (www.sparkschools.co.za, 40KB sitemap of school and blog pages) publishes no API, developer docs or contract; portal.sparkschools.co.za is a FileMaker WebDirect parent login and support.sparkschools.co.za a bare directory listing.
  evidence:
  - status: 200
    url: https://www.sparkschools.co.za/
  - status: 200
    url: https://www.sparkschools.co.za/sitemap.xml
  - status: 200
    url: https://portal.sparkschools.co.za/
  - status: 200
    url: https://support.sparkschools.co.za/
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: SPARK Schools is a network of private primary and high schools in Gauteng and the Western Cape, South Africa, offering accessible, globally competitive, tech-enabled education. Its blended learning model combines direct classroom instruction with technology-based, data-driven learning, built around the core values of Service, Persistence, Achievement, Responsibility and Kindness. No public developer API or documentation is published; the parent portal at portal.sparkschools.co.za is a FileMaker WebDirect login application.
image: https://cdn.prod.website-files.com/6703af5097c43447fde54ce5/6703ba74f566666d2241ed35_uploaded-images_75-66fd3c5223bf296f5274891c.webp
layout: provider
modified: '2026-12-24'
name: SPARK Schools
nav: Providers
network: true
overview: 'SPARK Schools is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, K-12, Private Schools, and Blended Learning.


  SPARK Schools'' developer surface includes getting-started guide, documentation, engineering blog, support, pricing, signup flow, and 11 more developer resources.'
plans:
- name: SPARK Schools Plans Pricing
  plan_count: 6
  slug: sparkschools-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: SPARK Schools Rate Limits
  slug: sparkschools-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 24.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SPARK Schools Domain Security
  slug: sparkschools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparkschools
tags:
- Company
- Education
- K-12
- Private Schools
- Blended Learning
- EdTech
- South Africa
website: https://www.sparkschools.co.za/
---
