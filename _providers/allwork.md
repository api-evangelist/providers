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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/allwork/security/allwork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allwork-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://allworknow.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/allwork/security/allwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allworknow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://allworknow.com/how-it-works/
- group: operate
  title: ''
  type: Support
  url: https://allworknow.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://allworknow.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://allworknow.com/feed/
- group: start
  title: ''
  type: Login
  url: https://app.allworknow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allworknow.com/terms-of-use-2/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allworknow.com/privacy-policy-3/
- group: company
  title: ''
  type: Press
  url: https://allworknow.com/press/
- group: operate
  title: ''
  type: FAQ
  url: https://allworknow.com/frequently-asked-questions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allwork
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AllWorkNow
- group: agent
  href: https://artifacts.apis.io/allwork/well-known/allwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allwork-well-known.yml
- group: auth
  href: https://artifacts.apis.io/allwork/well-known/allwork-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allwork-security.txt
- group: other
  href: https://artifacts.apis.io/allwork/well-known/allwork-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/allwork-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/allwork/authentication/allwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allwork-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allwork/scopes/allwork-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allwork-scopes.yml
- group: design
  href: https://artifacts.apis.io/allwork/conformance/allwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allwork-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allwork/llms/allwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allwork-llms.txt
- group: commercial
  href: https://artifacts.apis.io/allwork/terms/allwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allwork/privacy/allwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allwork/eligibility/allwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allwork-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/allwork/data-license/allwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allwork-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: AllWork ships only an end-user SaaS application — api.allworknow.com, developers.allworknow.com and docs.allworknow.com do not resolve in DNS, and the only anonymously readable machine contracts on the domain are the Keycloak OIDC discovery document for the realm that logs users into app.allworknow.com and an RFC 9116 security.txt.
  evidence:
  - status: 404
    url: https://allworknow.com/openapi.json
  - status: 404
    url: https://app.allworknow.com/openapi.json
  - status: 404
    url: https://allworknow.com/.well-known/api-catalog
  - status: 200
    url: https://auth.allworknow.com/realms/AWN1/.well-known/openid-configuration
  - status: 200
    url: https://allworknow.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'AllWork is a New York-based flexible-workforce management and payments platform for contingent labor. It combines onboarding, scheduling, budgeting and planning, time and attendance with GPS-confirmed check-in, timesheet and expense approval, payroll, reporting and analytics, and a manager mobile app into one system, and acts as both Employer of Record (EOR) and Agent of Record (AOR) so a brand can compliantly engage and pay W-2 and 1099 talent across the United States, Canada and internationally. It sells into beauty and luxury, retail, food and beverage, oil and gas, technology and engineering, life sciences and healthcare, financial services, and self-direction programs, handling worker classification, labor-law adherence, and federal, state and local tax filings. AllWork publishes no public developer program: there is no API reference, no SDK, and no machine-readable specification on its site.'
image: https://allworknow.com/wp-content/uploads/2023/07/Favicon-2.png
layout: provider
modified: '2026-08-06'
name: AllWork
nav: Providers
network: true
overview: 'AllWork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Management, Human Resources, Staffing, and Payroll.


  AllWork''s developer surface includes documentation, support, engineering blog, FAQ, authentication, and 21 more developer resources.'
random_paper: 10
scopes:
- name: AllWork Scopes
  scope_count: 10
  slug: allwork-scopes
  summary_line: 10 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 18.8
      score: 40.2
      weight: 0.15
    base: 19.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 28.6
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allwork/allwork-2026-08-07T161234.png
security:
- kind: authentication
  name: AllWork Authentication
  slug: allwork-authentication
  summary_line: openIdConnect/oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: AllWork Domain Security
  slug: allwork-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AllWork Vulnerability Disclosure
  slug: allwork-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: allwork
tags:
- Company
- Workforce Management
- Human Resources
- Staffing
- Payroll
- Employer of Record
- Contingent Workforce
- Gig Economy
- Scheduling
- Time and Attendance
- Compliance
website: https://allworknow.com/
---
