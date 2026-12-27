---
access_model:
  confidence: low
  label: Enterprise (free trial)
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/plans/dealls-jobs-and-mentoring-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealls-jobs-and-mentoring-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/security/dealls-jobs-and-mentoring-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dealls-jobs-and-mentoring-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/llms/dealls-jobs-and-mentoring-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealls-jobs-and-mentoring-llms.txt
- group: auth
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/well-known/dealls-jobs-and-mentoring-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dealls-jobs-and-mentoring-security.txt
- group: auth
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/well-known/dealls-jobs-and-mentoring-employer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dealls-jobs-and-mentoring-employer-security.txt
- group: agent
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/well-known/dealls-jobs-and-mentoring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dealls-jobs-and-mentoring-well-known.yml
- group: other
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/hosts/dealls-jobs-and-mentoring-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dealls-jobs-and-mentoring-hosts.yml
- group: other
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/vendors/dealls-jobs-and-mentoring-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dealls-jobs-and-mentoring-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://dealls.com
- group: company
  title: ''
  type: Blog
  url: https://dealls.com/pengembangan-karir
- group: commercial
  title: ''
  type: Pricing
  url: https://dealls.com/pasang-loker-gratis/pricing
- group: start
  title: ''
  type: SignUp
  url: https://employer.dealls.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealls.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dealls.com/privacy-policies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dealls/
- group: other
  title: ''
  type: X
  url: https://twitter.com/DeallsJobs/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/dealls.jobs/
- group: auth
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/security/dealls-jobs-and-mentoring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dealls-jobs-and-mentoring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dealls-jobs-and-mentoring/security/dealls-jobs-and-mentoring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealls-jobs-and-mentoring-domain-security.yml
created: '2026-12-15'
description: Dealls (branded in its mobile apps as Dealls Jobs & Mentoring) is an Indonesian online employment and career development platform founded in 2020 under PT SejutaCita Anak Muda Indonesia and backed by Y Combinator (W22). It connects job seekers with vacancies from Indonesian employers, offers free one-on-one career mentoring with vetted professionals and a CV reviewer, and lets employers post jobs and manage candidates through its employer dashboard. No public developer API or API documentation is published on dealls.com.
image: https://dealls.com/favicon-192.png
layout: provider
modified: '2026-12-15'
name: Dealls
nav: Providers
network: true
overview: 'Dealls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Career Mentoring, and Job Board.


  Dealls'' developer surface includes engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Dealls Plans Pricing
  plan_count: 1
  slug: dealls-jobs-and-mentoring-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Dealls Rate Limits
  slug: dealls-jobs-and-mentoring-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.8
      score: 21.3
      weight: 0.15
    base: 17.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.7
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dealls Domain Security
  slug: dealls-jobs-and-mentoring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dealls Vulnerability Disclosure
  slug: dealls-jobs-and-mentoring-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dealls-jobs-and-mentoring
tags:
- Company
- Job
- Recruiting
- Career Mentoring
- Job Board
- Human Resources
- Indonesia
website: https://dealls.com
---
