---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.breezy.hr
  baseurl_source: declared
  description: The Breezy HR API API from Breezy HR — 1 operation(s) for breezy hr api.
  name: Breezy HR Breezy HR API
  phrasing_intents:
  - id: get_v3_v3id
    intent: Get a company's details
    question: How do I look up a company's details by its v3 ID?
  phrasing_ops: 1
  slug: breezy-hr-breezy-hr-api-api
- baseURL: https://api.breezy.hr
  baseurl_source: declared
  description: The Sign In API from Breezy HR — 1 operation(s) for sign in.
  name: Breezy HR Sign In API
  phrasing_intents:
  - id: post_v3_signin
    intent: Sign in to Breezy HR
    question: How do I authenticate to the Breezy HR API?
  phrasing_ops: 1
  slug: breezy-hr-sign-in-api
artifact_total: 11
asyncapis:
- description: ''
  name: Breezy Hr Webhooks
  slug: breezy-hr-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/breezy-hr/rate-limits/breezy-hr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/breezy-hr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/breezy-hr/plans/breezy-hr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/breezy-hr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/breezy-hr/rules/breezy-hr-rules.yml
  title: ''
  type: Spectral
  url: rules/breezy-hr-rules.yml
- group: design
  href: https://artifacts.apis.io/breezy-hr/asyncapi/breezy-hr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/breezy-hr-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/breezy-hr/changelog/breezy-hr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/breezy-hr-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ltgplc.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/breezy-hr/authentication/breezy-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/breezy-hr-authentication.yml
- group: design
  href: https://artifacts.apis.io/breezy-hr/conformance/breezy-hr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/breezy-hr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/breezy-hr/llms/breezy-hr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breezy-hr-llms.txt
- group: auth
  href: https://artifacts.apis.io/breezy-hr/well-known/breezy-hr-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/breezy-hr-help-security.txt
- group: agent
  href: https://artifacts.apis.io/breezy-hr/well-known/breezy-hr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/breezy-hr-well-known.yml
- group: other
  href: https://artifacts.apis.io/breezy-hr/hosts/breezy-hr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breezy-hr-hosts.yml
- group: other
  href: https://artifacts.apis.io/breezy-hr/vendors/breezy-hr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/breezy-hr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://breezy.hr/policies/terms
- group: operate
  title: ''
  type: Support
  url: https://help.breezy.hr/en/
- group: start
  title: ''
  type: SignUp
  url: https://breezy.hr/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://breezy.hr/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://breezy.hr/pricing
- group: other
  title: ''
  type: Leadership
  url: https://breezy.hr/resources/interview-questions/leadership
- group: company
  title: ''
  type: Blog
  url: https://breezy.hr/blog/hr-memes
- group: start
  title: ''
  type: GettingStarted
  url: https://help.breezy.hr/en/articles/5578138-getting-started-with-breezy
- group: docs
  title: ''
  type: Documentation
  url: https://developer.breezy.hr/
- group: auth
  href: https://artifacts.apis.io/breezy-hr/security/breezy-hr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/breezy-hr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/breezy-hr/security/breezy-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breezy-hr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://breezy.hr
- group: commercial
  href: https://artifacts.apis.io/breezy-hr/terms/breezy-hr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/breezy-hr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/breezy-hr/eligibility/breezy-hr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/breezy-hr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/breezy-hr/ai-preferences/breezy-hr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/breezy-hr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/breezy-hr/data-license/breezy-hr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/breezy-hr-data-license.yml
coverage:
  checked: '2026-10-15'
  detail: Guides page returns 403, preventing access to API documentation.
  evidence:
  - status: 403
    url: https://breezy.hr/resources/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Breezy HR provides modern hiring software and an applicant tracking system designed to streamline recruitment. Their platform offers tools for job advertising, candidate management, automated workflows, interview scheduling, offer management, and HRIS integrations. Breezy HR aims to help companies attract, qualify, and hire talent efficiently, with analytics and reporting features to improve hiring outcomes.
finops:
- has_sources: true
  method: derived
  name: Breezy HR Finops
  primary_unit: seat
  service_category: ''
  slug: breezy-hr-finops
  template: false
image: https://cdn.prod.website-files.com/6127d83f257132e4fe0bddc6/679d163729b14e48b0984a3b_breezyhr-home.webp
layout: provider
modified: '2026-10-14'
name: Breezy HR
nav: Providers
network: true
overview: 'Breezy HR is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Breezy HR API and Sign In API. Tagged areas include Hiring, Applicant Tracking, Recruiting, Software-as-a-Service, and Human Resources.


  The Breezy HR catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Breezy HR''s developer surface includes changelog, authentication, support, signup flow, pricing, engineering blog, getting-started guide, and 22 more developer resources.'
plans:
- name: Breezy HR Plans Pricing
  plan_count: 3
  slug: breezy-hr-plans-pricing
- name: Breezy HR Price Estimates
  plan_count: 0
  slug: breezy-hr-price-estimates
random_paper: 0
rate_limits:
- limit_count: 1
  name: Breezy HR Rate Limits
  slug: breezy-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Breezy HR API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: breezy-hr-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 18.8
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.42
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 21.1
    developer_ergonomics: 34.9
    discoverability: 85.7
    operational_transparency: 50.0
  previous_composite: 50.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/breezy-hr/breezy-hr-2026-11-03T122545.png
security:
- kind: authentication
  name: Breezy HR Authentication
  slug: breezy-hr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Breezy HR Domain Security
  slug: breezy-hr-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Breezy HR Trust Center
  slug: breezy-hr-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: breezy-hr
tags:
- Hiring
- Applicant Tracking
- Recruiting
- Software-as-a-Service
- Human Resources
website: https://breezy.hr
---
