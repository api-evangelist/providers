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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/brightplan/security/brightplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightplan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightplan.com/
- group: company
  title: ''
  type: Blog
  url: https://www.brightplan.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brightplan.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.brightplan.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightplan.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightplan.com/privacy-notice/
- group: start
  title: ''
  type: Login
  url: https://my.brightplan.com/
- group: agent
  href: https://artifacts.apis.io/brightplan/llms/brightplan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightplan-llms.txt
- group: commercial
  href: https://artifacts.apis.io/brightplan/terms/brightplan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightplan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightplan/privacy/brightplan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightplan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightplan/eligibility/brightplan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightplan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightplan/ai-preferences/brightplan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightplan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightplan/data-license/brightplan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightplan-data-license.yml
coverage:
  checked: '2026-08-08'
  detail: BrightPlan sells an employer-sponsored financial wellness benefit, not a platform — the only live API is the undocumented backend behind its own employee app at my.brightplan.com/api, which answers every specification path with a structured JSON 404 ("API url GET /api/openapi.json is invalid"), and no developer portal, API reference, SDK, package or GitHub organization exists anywhere.
  evidence:
  - status: 404
    url: https://www.brightplan.com/developers
  - status: 404
    url: https://my.brightplan.com/api/openapi.json
  - status: 404
    url: https://www.brightplan.com/.well-known/agent-card.json
  - status: 200
    url: https://www.brightplan.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: BrightPlan is a San Jose, California based financial wellness company that sells a Total Financial Wellness platform to enterprise HR and benefits teams, combining a self-service digital financial planning application, an AI-powered financial wellness coach, and access to human CFP fiduciary advisors. BrightPlan LLC is an SEC-registered investment adviser, and the product is delivered to employees as an employer-sponsored benefit rather than as a self-serve consumer subscription. The employee experience runs at my.brightplan.com and web.brightplan.com with iOS and Android apps; employer value is framed around benefits engagement, retention, and measurable financial wellbeing. BrightPlan markets HRIS and benefits-system integration to employers but publishes no public developer program, API reference, or machine-readable specification of any kind.
image: https://www.brightplan.com/wp-content/uploads/favicon.png
layout: provider
modified: '2026-08-08'
name: BrightPlan
nav: Providers
network: true
overview: 'BrightPlan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Wellness, Financial Planning, Employee Benefits, Human Resources, and Wealth Management.


  BrightPlan''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightplan/brightplan-2026-09-02T144950.png
security:
- kind: domain-security
  name: BrightPlan Domain Security
  slug: brightplan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brightplan
tags:
- Financial Wellness
- Financial Planning
- Employee Benefits
- Human Resources
- Wealth Management
- Financial Services
- Retirement
- Investment-Advice
- Company
website: https://www.brightplan.com/
---
