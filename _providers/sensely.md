---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The AWS API Gateway surface behind the Sensely conversational SDKs. Observed public operations cover partner authentication and token refresh, member self-service password reset, program-code verifica
  name: Sensely Platform API
  slug: sensely-platform-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sensely/security/sensely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sensely.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.mediktor.com/
- group: other
  title: ''
  type: Solutions
  url: https://sensely.com/solutions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sensely
- group: company
  title: ''
  type: Blog
  url: https://sensely.com/news/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sense.ly/
- group: start
  title: ''
  type: Login
  url: https://sensely.com/customer-portal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sensely.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sensely.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/sensely/packages/sensely-packages.yml
  title: ''
  type: SDKs
  url: packages/sensely-packages.yml
- group: build
  href: https://artifacts.apis.io/sensely/packages/sensely-packages.yml
  title: ''
  type: Packages
  url: packages/sensely-packages.yml
- group: design
  href: https://artifacts.apis.io/sensely/components/sensely-components.yml
  title: ''
  type: Components
  url: components/sensely-components.yml
- group: agent
  href: https://artifacts.apis.io/sensely/llms/sensely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensely-llms.txt
- group: design
  href: https://artifacts.apis.io/sensely/conventions/sensely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sensely-conventions.yml
- group: design
  href: https://artifacts.apis.io/sensely/conformance/sensely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sensely-conformance.yml
- group: design
  href: https://artifacts.apis.io/sensely/lifecycle/sensely-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sensely-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sensely/changelog/sensely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sensely-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/sensely/plans/sensely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sensely-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sensely/rate-limits/sensely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sensely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sensely/terms/sensely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sensely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sensely/privacy/sensely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sensely/eligibility/sensely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sensely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sensely/ai-preferences/sensely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sensely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sensely/data-license/sensely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sensely-data-license.yml
created: '2026-08-26'
description: Sensely is a San Francisco conversational-AI company whose empathy-driven avatar assistant guides health-plan members and patients through symptom assessment, care navigation, mental-health check-ins, enrollment and onboarding, and chronic-condition management. The platform is licensed to payers, providers, pharmaceutical companies and employers, and is embedded by partners through first-party iOS, Android and Web/JavaScript conversational SDKs backed by an AWS-hosted platform API at apis.sensely.com. Clinical content is licensed from Mayo Clinic and the NHS, and the assistant is deployed across the Sensely app, web, SMS, WhatsApp, Facebook Messenger, WeChat, Line and Telegram. Sensely was acquired by Spanish AI-triage company Mediktor, announced 5 June 2024.
image: https://assets.sense.ly/images/senselyLogoWhite.png
layout: provider
modified: '2026-08-26'
name: Sensely
nav: Providers
network: true
overview: 'Sensely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Conversational AI, and Virtual Assistant.


  Sensely''s developer surface includes engineering blog, changelog, and 23 more developer resources.'
plans:
- name: Sensely Plans Pricing
  plan_count: 0
  slug: sensely-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Sensely Rate Limits
  slug: sensely-rate-limits
scopes:
- name: Sensely Scopes
  scope_count: 4
  slug: sensely-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 12.1
      score: 21.6
      weight: 0.15
    base: 25.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.25
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensely/sensely-2026-09-02T154858.png
security:
- kind: authentication
  name: Sensely Authentication
  slug: sensely-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Sensely Domain Security
  slug: sensely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sensely
tags:
- Company
- Healthcare
- Digital Health
- Conversational AI
- Virtual Assistant
- Symptom Checker
- Patient Engagement
- Health Insurance
- Mental Health
- SDK
website: https://sensely.com/
---
