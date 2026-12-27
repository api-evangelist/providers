---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API-first REST API powering leave and accommodations case management, employee data, employer configuration, and communications. OpenAPI 3.1, OAuth2 (password and client credentials flows), HTTPS-only
  name: AbsenceSoft REST API
  slug: absencesoft-rest-api
artifact_total: 5
asyncapis:
- description: ''
  name: Absencesoft Webhooks
  slug: absencesoft-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://absencesoft.com/resources-category/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://absencesoft.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://absencesoft.stoplight.io/docs/api-specs/46b38f624d360-welcome-to-the-absence-soft-api
- group: docs
  title: ''
  type: Documentation
  url: https://absencesoft.com/apis/
- group: docs
  title: ''
  type: APIReference
  url: https://absencesoft.stoplight.io/docs/api-specs/46b38f624d360-welcome-to-the-absence-soft-api
- group: build
  title: ''
  type: Integrations
  url: https://absencesoft.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://absencesoft.com/resources-category/blog/
- group: operate
  title: ''
  type: Support
  url: https://absencesoft.my.site.com/support/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://absencesoft.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://absencetracker.com/Login
- group: auth
  title: ''
  type: Compliance
  url: https://absencesoft.com/security-and-trust/
- group: auth
  href: https://artifacts.apis.io/absencesoft/authentication/absencesoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/absencesoft-authentication.yml
- group: design
  href: https://artifacts.apis.io/absencesoft/conventions/absencesoft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/absencesoft-conventions.yml
- group: design
  href: https://artifacts.apis.io/absencesoft/asyncapi/absencesoft-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/absencesoft-webhooks.yml
- group: design
  href: https://artifacts.apis.io/absencesoft/conformance/absencesoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/absencesoft-conformance.yml
- group: design
  href: https://artifacts.apis.io/absencesoft/lifecycle/absencesoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/absencesoft-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/absencesoft/security/absencesoft-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/absencesoft-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/absencesoft/security/absencesoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absencesoft-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/absencesoft/llms/absencesoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/absencesoft-llms.txt
- group: other
  href: https://artifacts.apis.io/absencesoft/privacy/absencesoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/absencesoft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/absencesoft/compliance/absencesoft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/absencesoft-compliance.yml
created: '2026-07-17'
description: 'AbsenceSoft is a leave and accommodations management SaaS platform that automates and streamlines the administration of employee absences and workplace accommodations. Its Compliance Engine calculates employee eligibility across 200+ federal, state, and territorial leave laws including FMLA, ADA, and PWFA, with intelligent workflow automation, ACE communication packet generation, interactive accommodations tracking, dashboards, and an employee self-service portal. AbsenceSoft is API-first: it exposes an open, system-agnostic REST API (OpenAPI 3.1, OAuth2) plus webhooks and file-based batch sync so HR, payroll, and HRIS teams can build integrations independently. It serves 400+ large enterprises across healthcare, higher education, K-12, banking and finance, TPAs, and PEOs, supporting more than 7 million lives.'
image: https://absencesoft.com/wp-content/uploads/2023/01/absencesoft-logo.png
layout: provider
modified: '2026-10-06'
name: AbsenceSoft
nav: Providers
network: true
overview: 'AbsenceSoft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Leave Management, Absence Management, Human Resources, and Compliance.


  The AbsenceSoft catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  AbsenceSoft''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 15 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 18.8
      score: 20.7
      weight: 0.15
    base: 37.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 37.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/absencesoft/absencesoft-2026-07-25T181408.png
security:
- kind: authentication
  name: AbsenceSoft Authentication
  slug: absencesoft-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: AbsenceSoft Domain Security
  slug: absencesoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AbsenceSoft Trust Center
  slug: absencesoft-trust-center
  summary_line: SOC 2 Type 2
slug: absencesoft
tags:
- Company
- Leave Management
- Absence Management
- Human Resources
- Compliance
- FMLA
- ADA Compliance
- Workplace Accommodations
website: https://absencesoft.com
---
