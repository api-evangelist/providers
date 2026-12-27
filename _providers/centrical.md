---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/centrical/security/centrical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centrical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centrical.com/
- group: operate
  title: ''
  type: Support
  url: https://support.centrical.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://centrical.com/resources/?_cat=blog
- group: commercial
  title: ''
  type: Pricing
  url: https://centrical.com/get-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://centrical.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://centrical.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://centrical.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gameffective
- group: design
  href: https://artifacts.apis.io/centrical/conformance/centrical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centrical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/centrical/conformance/centrical-conformance.yml
  title: ''
  type: Compliance
  url: conformance/centrical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/centrical/security/centrical-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/centrical-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://centrical.statuspage.io/
- group: design
  href: https://artifacts.apis.io/centrical/lifecycle/centrical-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/centrical-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/centrical/plans/centrical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/centrical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/centrical/rate-limits/centrical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/centrical-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/centrical/llms/centrical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/centrical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/centrical/terms/centrical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centrical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centrical/privacy/centrical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centrical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centrical/compliance/centrical-compliance.yml
  title: ''
  type: Attestations
  url: compliance/centrical-compliance.yml
- group: other
  href: https://artifacts.apis.io/centrical/eligibility/centrical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centrical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/centrical/ai-preferences/centrical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/centrical-ai-preferences.yml
coverage:
  checked: '2026-08-10'
  detail: 'Centrical runs a real production API — api.centrical.me is a live AWS API Gateway custom domain that rejects every anonymous request with its own ForbiddenException, and Centrical''s status page lists a "Core Api" component in all three regions plus a "Management API" — but not one byte of it is documented publicly: the integration reference sits inside the Zendesk help center, whose anonymous Help Center API returns 401 and whose web UI returns 403, and centrical.com''s 197-page sitemap contains no developer, API or docs page at all.'
  evidence:
  - status: 403
    url: https://api.centrical.me/openapi.json
  - status: 401
    url: https://support.centrical.com/api/v2/help_center/en-us/articles.json
  - status: 403
    url: https://support.centrical.com/hc/en-us
  - status: 404
    url: https://centrical.com/openapi.json
  - status: 200
    url: https://centrical.statuspage.io/api/v2/summary.json
  reason: customer-only-docs
  state: gated
created: '2026-08-09'
description: 'Centrical (legally Biz-Effective Ltd., founded in Israel in 2013 and known as GamEffective until its 2019 rebrand) sells a performance-experience platform for frontline and contact-center employees. The product combines advanced gamification, personalized microlearning, real-time performance management, AI-assisted coaching, quality management and voice-of-the-employee surveys into a single agent-facing experience, and is used by Microsoft, Verizon Cellular Sales, Teleperformance, Hilton and Synchrony among others. Centrical is integration-heavy rather than developer-facing: it ingests KPI and activity data from CRM, POS, telephony, WFM, VoC and contact-center systems (including a packaged Amazon Connect / Contact Lens integration, a Salesforce AppExchange listing and a Microsoft Teams app) over API, SFTP and email. That data and integration API is documented for contracted customers only — Centrical publishes no public developer portal, API reference, or machine-readable contract.
  The API itself is demonstrably real and entirely gated: api.centrical.me is a live AWS API Gateway host that rejects anonymous callers, and Centrical''s public status page lists a "Core Api" component in its North America, Europe and APAC regions alongside a "Management API".'
image: https://centrical.com/wp-content/themes/centrical-master/assets/img/favicon/apple-touch-icon.png
layout: provider
modified: '2026-08-10'
name: Centrical
nav: Providers
network: true
overview: 'Centrical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Engagement, Performance Management, Gamification, and Microlearning.


  Centrical''s developer surface includes support, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Centrical Plans Pricing
  plan_count: 1
  slug: centrical-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Centrical Rate Limits
  slug: centrical-rate-limits
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 18.8
      score: 20.0
      weight: 0.15
    base: 27.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 27.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/centrical/centrical-2026-09-02T145029.png
security:
- kind: authentication
  name: Centrical Authentication
  slug: centrical-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Centrical Domain Security
  slug: centrical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Centrical Trust Center
  slug: centrical-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, SOC 2 Type II, Cloud Security Alliance STAR Registry, EU General Data Protection Regulation, California Consumer Privacy Act
slug: centrical
tags:
- Company
- Employee Engagement
- Performance Management
- Gamification
- Microlearning
- Contact Center
- Workforce Engagement Management
- Coaching
- Quality Management
- Human Resources
- Software-as-a-Service
website: https://centrical.com/
---
