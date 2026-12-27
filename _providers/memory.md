---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Timely's REST API (version 1.1) at api.timelyapp.com, secured with OAuth 2.0, for programmatic access to accounts, projects, clients, users, events (time entries), labels and reports.
  name: Timely API
  slug: timely-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/memory/plans/memory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memory-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.timely.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.timely.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.timely.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.timely.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.timely.com/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.timely.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.timely.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.timely.com/help/
- group: start
  title: ''
  type: SignUp
  url: https://app.timelyapp.com/join
- group: start
  title: ''
  type: Login
  url: https://app.timelyapp.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timely.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.timely.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.timely.com/security/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.timely.com/status/
- group: auth
  href: https://artifacts.apis.io/memory/authentication/memory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memory-authentication.yml
- group: design
  href: https://artifacts.apis.io/memory/conventions/memory-conventions.yml
  title: ''
  type: Conventions
  url: conventions/memory-conventions.yml
- group: design
  href: https://artifacts.apis.io/memory/conformance/memory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memory-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.timely.com/security/
- group: design
  href: https://artifacts.apis.io/memory/lifecycle/memory-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/memory-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/memory/security/memory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memory-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/memory/llms/memory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memory-llms.txt
- group: commercial
  href: https://artifacts.apis.io/memory/terms/memory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/memory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/memory/privacy/memory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/memory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/memory/eligibility/memory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/memory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/memory/ai-preferences/memory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/memory-ai-preferences.yml
created: '2026-07-17'
description: Memory AS (operating as Timely, timely.com) is an Oslo, Norway based software company behind Timely, an AI-powered automatic time tracking and timesheet platform for consultancies, agencies, professional-services firms and SaaS teams. Its Memory tracking engine passively captures work across the apps a person uses and its AutoSheet feature auto-completes timesheets, letting teams auto-capture, auto-allocate and one-click approve time. Timely exposes a REST API at api.timelyapp.com (version 1.1) secured with OAuth 2.0 for building on accounts, projects, clients, users, events (time entries) and reports, and offers 90+ direct integrations with tools such as QuickBooks, Xero, Asana, Jira, GitHub, Slack, Google Calendar and Salesforce. The company is ISO 27001:2022 certified and GDPR-aligned, backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Memory Finops
  primary_unit: user per mo. billed monthly
  service_category: ''
  slug: memory-finops
  template: false
image: https://www.timely.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Memory
nav: Providers
network: true
overview: 'Memory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Tracking, Timesheets, Productivity, and Project Management.


  Memory''s developer surface includes documentation, API reference, pricing, engineering blog, support, signup flow, authentication, and 19 more developer resources.'
plans:
- name: Memory Plans Pricing
  plan_count: 8
  slug: memory-plans-pricing
- name: Memory Price Estimates
  plan_count: 0
  slug: memory-price-estimates
random_paper: 25
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 38.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 40.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memory/memory-2026-08-07T172504.png
security:
- kind: authentication
  name: Memory Authentication
  slug: memory-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Memory Domain Security
  slug: memory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memory
tags:
- Company
- Time Tracking
- Timesheets
- Productivity
- Project Management
- Professional Services
- Reporting
- Automation
- Artificial Intelligence
- Software-as-a-Service
website: https://www.timely.com
---
