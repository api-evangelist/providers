---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/sparrow/plans/sparrow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparrow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sparrow/rate-limits/sparrow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sparrow-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/security/sparrow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparrow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparrow.com/
- group: company
  title: ''
  type: Blog
  url: https://sparrow.com/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://sparrow.com/faq/
- group: start
  title: ''
  type: SignUp
  url: https://app.trysparrow.com/start/
- group: start
  title: ''
  type: Login
  url: https://app.sparrow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparrow.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparrow.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trysparrow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sparrowinc/
- group: company
  title: ''
  type: Careers
  url: https://sparrow.com/careers/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trysparrow.com/
- group: design
  href: https://artifacts.apis.io/sparrow/lifecycle/sparrow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sparrow-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/security/sparrow-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sparrow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/security/sparrow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sparrow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/security/sparrow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sparrow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/security/sparrow-trust-center.yml
  title: ''
  type: Compliance
  url: security/sparrow-trust-center.yml
- group: design
  href: https://artifacts.apis.io/sparrow/conformance/sparrow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparrow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sparrow/llms/sparrow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparrow-llms.txt
- group: agent
  href: https://artifacts.apis.io/sparrow/well-known/sparrow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparrow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/authentication/sparrow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sparrow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sparrow/scopes/sparrow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sparrow-scopes.yml
- group: design
  href: https://artifacts.apis.io/sparrow/conventions/sparrow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sparrow-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/sparrow/terms/sparrow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sparrow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sparrow/privacy/sparrow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sparrow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sparrow/eligibility/sparrow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sparrow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sparrow/data-license/sparrow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sparrow-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: 'Sparrow ships leave management only as an end-user web application: its own FAQ answers the integration question with "Sparrow can integrate with your HRIS via file feed", there is no developer portal, and the backend its SPA calls (api.trysparrow.com, named in the app.trysparrow.com Content-Security-Policy) returns a bare 404 to every anonymous path including /openapi.json and every /.well-known/ location.'
  evidence:
  - status: 404
    url: https://api.trysparrow.com/openapi.json
  - status: 200
    url: https://sparrow.com/faq/
  - status: 404
    url: https://sparrow.com/openapi.json
  - status: 200
    url: https://github.com/trysparrow
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: Sparrow is an end-to-end employee leave management platform for employers in the United States and Canada, pairing software with a team of leave specialists to administer FMLA, CFRA, parental, medical and state paid-leave programs. The platform automates employee intake, files the associated insurance claims, coordinates with medical providers, delivers required notices, builds a personalized leave and financial plan for each employee, and reconciles leave pay back into payroll. Sparrow connects to customer HRIS and payroll systems — Workday, BambooHR, Gusto and ADP among them — by file feed rather than through a public developer API, and it publishes no developer portal, OpenAPI or SDK. The company was founded in 2018 in San Francisco by Deborah Hanus and Samarth Keshava, has raised roughly $64M across Series A and Series B rounds, and its shares are quoted on secondary marketplaces such as Forge Global.
image: https://images.ctfassets.net/xtppkev0deqn/wKGxeLeF2NiRU2VbwufDO/2b4373da7eb50e8252d6874221bbb2fe/Sparrow_Preview_Card_Static.png
layout: provider
modified: '2026-08-28'
name: Sparrow
nav: Providers
network: true
overview: 'Sparrow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Leave Management, Human Resources, Payroll, and Compliance.


  Sparrow''s developer surface includes engineering blog, FAQ, signup flow, authentication, and 25 more developer resources.'
plans:
- name: Sparrow Plans Pricing
  plan_count: 0
  slug: sparrow-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Sparrow Rate Limits
  slug: sparrow-rate-limits
scopes:
- name: Sparrow Scopes
  scope_count: 14
  slug: sparrow-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 18.8
      score: 53.3
      weight: 0.15
    base: 22.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 27.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sparrow/sparrow-2026-09-02T160337.png
security:
- kind: authentication
  name: Sparrow Authentication
  slug: sparrow-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sparrow Domain Security
  slug: sparrow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sparrow Vulnerability Disclosure
  slug: sparrow-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Sparrow Trust Center
  slug: sparrow-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27001 Statement of Applicability, ISO/IEC 27701, ISO 22301, GDPR, CCPA, PIPEDA
slug: sparrow
tags:
- Company
- Leave Management
- Human Resources
- Payroll
- Compliance
- Employee Benefits
- Absence Management
- Software-as-a-Service
website: https://sparrow.com/
---
