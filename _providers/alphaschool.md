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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/alphaschool/plans/alphaschool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphaschool-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/alphaschool/llms/alphaschool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphaschool-llms.txt
- group: agent
  href: https://artifacts.apis.io/alphaschool/well-known/alphaschool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphaschool-well-known.yml
- group: other
  href: https://artifacts.apis.io/alphaschool/hosts/alphaschool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alphaschool-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphaschool/vendors/alphaschool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alphaschool-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://support.alpha.school/section/2125-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.community.alpha.school/
- group: company
  title: ''
  type: Website
  url: https://alpha.school/
- group: company
  title: ''
  type: Blog
  url: https://alpha.school/blog/
- group: company
  title: ''
  type: News
  url: https://alpha.school/news/
- group: operate
  title: ''
  type: HelpCenter
  url: https://alpha.school/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alpha.school/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alpha.school/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/alphaschool/security/alphaschool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphaschool-domain-security.yml
created: '2026-12-09'
description: Alpha School is a private K-12 school network headquartered in Austin, Texas, founded in 2014 by MacKenzie Price and Joe Liemandt. Its "2 Hour Learning" model has students complete core academics through AI-powered, adaptive personalized learning software in about two hours a day, then spend the rest of the day on life-skills workshops, projects and personal passions. It runs campuses in many US cities and publishes an llms.txt index of its site. Not to be confused with Alpha School of Jackson, New Jersey (alphaschool.com), an unrelated special-needs school.
image: https://alpha.school/wp-content/uploads/2024/12/7.webp
layout: provider
modified: '2026-12-09'
name: Alpha School
nav: Providers
network: true
overview: 'Alpha School is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, K-12, Private Schools, and Personalized Learning.


  Alpha School''s developer surface includes getting-started guide, documentation, engineering blog, product news, and 10 more developer resources.'
plans:
- name: Alpha School Plans Pricing
  plan_count: 1
  slug: alphaschool-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 18.4
      score: 15.9
      weight: 0.15
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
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
    regime: Education & Research
    regime_id: education
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alpha School Domain Security
  slug: alphaschool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alphaschool
tags:
- Company
- Education
- K-12
- Private Schools
- Personalized Learning
- Artificial Intelligence
- EdTech
website: https://alpha.school/
---
