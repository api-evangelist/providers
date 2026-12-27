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
- group: auth
  href: https://artifacts.apis.io/earnbetter/security/earnbetter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnbetter-domain-security.yml
- group: other
  title: EarnIn
  type: ParentCompany
  url: https://apis.io/providers/earnin/
- group: company
  title: ''
  type: Website
  url: https://earnbetter.com
- group: start
  title: ''
  type: SignUp
  url: https://jobs.earnin.com/
- group: start
  title: ''
  type: Login
  url: https://earnbetter.com/app/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earnbetter.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earnbetter.com/privacy/
created: '2026-07-17'
description: EarnBetter is a consumer job-search platform that gives workers free AI-powered tools to land better work, including an AI resume builder, cover letter generator, personalized job matching across more than five million listings, and a job-search tracker. The service is positioned as 100% free to job seekers and was acquired by EarnIn, the earned-wage / payroll-access company. EarnBetter surfaces as a portfolio company of a16z and was added to the API Evangelist network as a lead. As of this pass EarnBetter publishes no public developer portal, API documentation, or machine-readable API surface; this profile therefore captures company identity and public link properties only, with no API artifacts to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/earnbetter.png
layout: provider
modified: '2026-07-18'
name: EarnBetter
nav: Providers
network: true
overview: 'EarnBetter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job Search, Recruiting, Resume, and Careers.


  EarnBetter''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earnbetter/earnbetter-2026-07-25T212646.png
security:
- kind: domain-security
  name: EarnBetter Domain Security
  slug: earnbetter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: earnbetter
tags:
- Company
- Job Search
- Recruiting
- Resume
- Careers
- Artificial Intelligence
- Consumer
website: https://earnbetter.com
---
