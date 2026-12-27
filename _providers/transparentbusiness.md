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
  href: https://artifacts.apis.io/transparentbusiness/security/transparentbusiness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transparentbusiness-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/transparentbusiness/llms/transparentbusiness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transparentbusiness-llms.txt
- group: company
  title: ''
  type: Website
  url: https://transparentbusiness.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://transparentbusiness.com/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://transparentbusiness.com/blog.html
- group: start
  title: ''
  type: SignUp
  url: https://transparentbusiness.com/signup
- group: start
  title: ''
  type: Login
  url: https://transparentbusiness.com/signin
- group: operate
  title: ''
  type: HelpCenter
  url: https://transparentbussiness.zendesk.com/hc/en-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transparentbusiness.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transparentbusiness.com/privacy.html
- group: operate
  title: ''
  type: ContactUs
  url: https://transparentbusiness.com/contact.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transparentbusiness
- group: other
  href: https://artifacts.apis.io/transparentbusiness/privacy/transparentbusiness-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transparentbusiness-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/transparentbusiness/terms/transparentbusiness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transparentbusiness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transparentbusiness/eligibility/transparentbusiness-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transparentbusiness-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/transparentbusiness/ai-preferences/transparentbusiness-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transparentbusiness-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/transparentbusiness/data-license/transparentbusiness-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transparentbusiness-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 'TransparentBusiness ships a hosted timer/timesheet product and nothing else: its own 54-article Zendesk knowledge base returns zero hits for "API", "webhook" and "SDK" against a working control (33 hits for "time"), its site navigation carries no developer or integrations link, and every archived /api* URL was captured as a 404.'
  evidence:
  - status: 200
    url: https://transparentbussiness.zendesk.com/api/v2/help_center/articles/search.json?query=API
  - status: 200
    url: https://transparentbussiness.zendesk.com/api/v2/help_center/en-us/articles.json
  - status: 403
    url: https://www.transparentbusiness.com/llms.txt
  - status: 403
    url: https://www.transparentbusiness.com/openapi.json
  - status: 404
    url: https://transparentbusiness.com/api/
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'TransparentBusiness is a New York based SaaS company, founded in 2012 by Alex Konanykhin and Silvina Moschini, that sells a cloud platform for managing and monitoring remote workforces: a desktop timer, screenshot-based activity verification, timesheets, task assignment, and real-time project cost and progress reporting for distributed teams and contractors. The company also operates the SheWorks! and Yandiki talent marketplaces and the CloudWorking Academy training platform, and was later renamed Unicoin, Inc. The product is delivered as a hosted web application plus downloadable desktop timer clients; the company publishes no public developer program, API reference, SDK, or machine-readable specification.'
image: https://transparentbusiness.com/img/index-slide-bg-1.jpg
layout: provider
modified: '2026-08-05'
name: TransparentBusiness
nav: Providers
network: true
overview: 'TransparentBusiness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Work, Workforce Management, Time Tracking, and Productivity.


  TransparentBusiness'' developer surface includes pricing, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 18.8
      score: 8.5
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transparentbusiness/transparentbusiness-2026-09-02T164133.png
security:
- kind: domain-security
  name: TransparentBusiness Domain Security
  slug: transparentbusiness-domain-security
  summary_line: TLSv1.2 · DMARC
slug: transparentbusiness
tags:
- Company
- Remote Work
- Workforce Management
- Time Tracking
- Productivity
- Project Management
- Human Resources
- Software-as-a-Service
website: https://transparentbusiness.com/
---
