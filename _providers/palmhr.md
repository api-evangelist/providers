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
api_count: 1
apis:
- description: Palm HR REST API surface (api.palm.hr). Customers create API keys with granular permissions to push HR, attendance, and payroll data to ERPs and external tools. No public OpenAPI specification or deve
  name: Palm HR API
  slug: palm-hr-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/palmhr/security/palmhr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/palmhr-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://palmhr.net/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/palmhr/security/palmhr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palmhr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://palmhr.net/en
- group: start
  title: ''
  type: Login
  url: https://palmhr.net/en/login
- group: commercial
  title: ''
  type: Pricing
  url: https://palmhr.net/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palmhr.net/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palmhr.net/en/privacy
- group: operate
  title: ''
  type: HelpCenter
  url: https://palmhr.crisp.help/en/
- group: build
  title: ''
  type: Integrations
  url: https://palmhr.net/en/integrations
- group: auth
  href: https://artifacts.apis.io/palmhr/well-known/palmhr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/palmhr-security.txt
- group: agent
  href: https://artifacts.apis.io/palmhr/well-known/palmhr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/palmhr-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/palmhr/terms/palmhr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palmhr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palmhr/privacy/palmhr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palmhr-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/palmhr/data-license/palmhr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palmhr-data-license.yml
created: '2026-07-17'
description: Palm HR (palm.hr, operating on palmhr.net) is an HR management and payroll platform built specifically for the UAE and broader MENA region, trusted by organizations from startups to enterprises for local labor-law and WPS compliance. The platform spans people management (employee profiles, onboarding and offboarding, document management), attendance and time tracking (mobile check-in/out, timesheets, shift scheduling, project time), payroll automation (WPS-compliant processing, expenses, loans, multi-country and multi-currency), performance management, and recruiting, plus an outsourced-HR service. Palm HR exposes REST APIs with API keys carrying granular permissions so customers can push data to ERPs and external tools, and ships prebuilt integrations with accounting suites (Xero, QuickBooks, Zoho Books, Dynamics 365, NetSuite, Wafeq, Qoyod, Odoo, Tally), biometric devices (ZKTeco, CAMS), and automation platforms (Zapier, Make, Power Automate). The company is a portfolio company
  of Speedinvest. This profile was enriched from public web surfaces; no public OpenAPI specification or developer portal was discovered.
image: https://palmhr.net/apple-touch-icon.png
layout: provider
modified: '2026-07-20'
name: Palm HR
nav: Providers
network: true
overview: 'Palm HR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Payroll, Attendance, and Performance Management.


  Palm HR''s developer surface includes pricing and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 18.8
      score: 21.9
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palmhr/palmhr-2026-08-07T191324.png
security:
- kind: domain-security
  name: Palm HR Domain Security
  slug: palmhr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Palm HR Vulnerability Disclosure
  slug: palmhr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: palmhr
tags:
- Company
- Human Resources
- Payroll
- Attendance
- Performance Management
- Recruiting
- WPS
- United Arab Emirates
- MENA
website: https://palmhr.net/en
---
