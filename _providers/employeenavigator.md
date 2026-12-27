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
api_count: 2
apis:
- description: The Employee Navigator OpenID Connect / OAuth 2.0 authorization server that fronts every Employee Navigator API service. Its discovery document is served anonymously and advertises authorization code,
  name: Employee Navigator Identity (OpenID Connect)
  slug: employee-navigator-identity-openid-connect
- description: 'The Employee Navigator partner REST API program — the Company Integration API and the Company Benefit Details API announced in 2022 — used by insurance carriers, benefit providers, payroll companies, '
  name: Employee Navigator Partner API
  slug: employee-navigator-partner-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.employeenavigator.com/
- group: company
  title: ''
  type: Blog
  url: https://www.employeenavigator.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.employeenavigator.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.employeenavigator.com/benefits/Account/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.employeenavigator.com/master-terms
- group: operate
  title: ''
  type: Support
  url: https://support.employeenavigator.com/hc/en-us
- group: auth
  title: ''
  type: Compliance
  url: https://www.employeenavigator.com/security/
- group: auth
  href: https://artifacts.apis.io/employeenavigator/security/employeenavigator-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/employeenavigator-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/employeenavigator/security/employeenavigator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/employeenavigator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/employeenavigator/authentication/employeenavigator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/employeenavigator-authentication.yml
- group: auth
  href: https://artifacts.apis.io/employeenavigator/scopes/employeenavigator-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/employeenavigator-scopes.yml
- group: agent
  href: https://artifacts.apis.io/employeenavigator/well-known/employeenavigator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/employeenavigator-well-known.yml
- group: design
  href: https://artifacts.apis.io/employeenavigator/conformance/employeenavigator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/employeenavigator-conformance.yml
- group: design
  href: https://artifacts.apis.io/employeenavigator/conventions/employeenavigator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/employeenavigator-conventions.yml
- group: agent
  href: https://artifacts.apis.io/employeenavigator/llms/employeenavigator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/employeenavigator-llms.txt
- group: commercial
  href: https://artifacts.apis.io/employeenavigator/terms/employeenavigator-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/employeenavigator-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/employeenavigator/compliance/employeenavigator-compliance.yml
  title: ''
  type: Attestations
  url: compliance/employeenavigator-compliance.yml
- group: other
  href: https://artifacts.apis.io/employeenavigator/eligibility/employeenavigator-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/employeenavigator-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/employeenavigator/ai-preferences/employeenavigator-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/employeenavigator-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/employeenavigator/data-license/employeenavigator-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/employeenavigator-data-license.yml
created: '2026-08-06'
description: Employee Navigator is a Bethesda, Maryland benefits administration and HR software platform used by insurance brokers, agencies and employers to run open enrollment, new hire onboarding, ACA reporting, HR management, PTO tracking and integrated payroll. Its integration layer connects employer benefit data to more than 600 insurance carriers, payroll providers, TPAs and agency management systems through EDI ANSI 834 files, data-exchange feeds and a partner REST API program. Employee Navigator published a Company Integration API and a Company Benefit Details API for carriers and benefit providers, secured by an OpenID Connect / OAuth 2.0 authorization server that publicly advertises a per-service scope surface covering company integration, plan configuration and management, employee profile, payroll, quoting, agency management, evidence of insurability, COBRA, data audit, data sync, notifications and webhooks. The API reference itself is partner-gated; the platform runs on Microsoft
  Azure and is audited annually for SOC 2 Type II, HITRUST, NIST, GDPR, CCPA and 23 NYCRR 500.
image: https://www.employeenavigator.com/uploads/2021/10/OG-image-employee-navigator.png
layout: provider
modified: '2026-08-06'
name: Employee Navigator
nav: Providers
network: true
overview: 'Employee Navigator is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits Administration, Human Resources, Insurance, and Employee Benefits.


  Employee Navigator''s developer surface includes engineering blog, pricing, support, authentication, and 16 more developer resources.'
random_paper: 35
scopes:
- name: Employee Navigator Scopes
  scope_count: 66
  slug: employeenavigator-scopes
  summary_line: 66 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 16.6
      score: 27.0
      weight: 0.15
    base: 24.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/employeenavigator/employeenavigator-2026-08-07T164835.png
security:
- kind: authentication
  name: Employee Navigator Authentication
  slug: employeenavigator-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Employee Navigator Domain Security
  slug: employeenavigator-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Employee Navigator Trust Center
  slug: employeenavigator-trust-center
  summary_line: SOC 2 Type II, HITRUST, HIPAA, GDPR, CCPA, 23 NYCRR 500 (NYDFS), NIST
slug: employeenavigator
tags:
- Company
- Benefits Administration
- Human Resources
- Insurance
- Employee Benefits
- Payroll
- Health Insurance
- HRIS
- Open Enrollment
- ACA Compliance
- Identity
website: https://www.employeenavigator.com/
---
