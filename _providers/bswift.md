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
- description: bswift's partner-facing REST API, served from an AWS API Gateway at api.bswift.com. bswift publicly describes API coverage for demographics and employment data, with lifecycle domains (plan, rate, enr
  name: bswift Partner API
  slug: bswift-partner-api
artifact_total: 4
common:
- group: other
  title: Aetna
  type: ParentCompany
  url: https://apis.io/providers/aetna/
- group: company
  title: ''
  type: Website
  url: https://www.bswift.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bswift.com/research-insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bswift.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.bswift.com/bswift-vulnerability-disclosure-program/
- group: auth
  href: https://artifacts.apis.io/bswift/security/bswift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bswift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bswift/security/bswift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bswift-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bswift.com/
- group: auth
  href: https://artifacts.apis.io/bswift/security/bswift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bswift-domain-security.yml
- group: design
  href: https://artifacts.apis.io/bswift/conformance/bswift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bswift-conformance.yml
- group: operate
  href: https://artifacts.apis.io/bswift/changelog/bswift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bswift-changelog.yml
- group: operate
  title: bswift Product Updates
  type: ChangeLog
  url: https://www.bswift.com/research-insights/product-updates/
- group: agent
  href: https://artifacts.apis.io/bswift/llms/bswift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bswift-llms.txt
- group: company
  title: bswift Connectivity Hub
  type: Partners
  url: https://www.bswift.com/connectivity-hub/
- group: other
  href: https://artifacts.apis.io/bswift/privacy/bswift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bswift-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bswift/compliance/bswift-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bswift-compliance.yml
coverage:
  checked: '2026-08-06'
  detail: api.bswift.com is a live AWS API Gateway whose /ping route returns 200 "healthy", but every functional route answers MISSING_AUTHENTICATION_TOKEN and the only public path to the OpenAPI specs, sandbox and webhook topics bswift says it ships is the Partnership Opportunities contact form — bswift runs no developer portal, docs host or API reference anywhere on bswift.com.
  evidence:
  - status: 200
    url: https://api.bswift.com/ping
  - status: 400
    url: https://api.bswift.com/openapi.json
  - status: 403
    url: https://api.bswift.com/v1/openapi.json
  - status: 200
    url: https://www.bswift.com/connectivity-hub/
  reason: sales-gate
  state: gated
created: '2026-08-06'
description: 'bswift is a benefits administration platform used by employers, brokers and channel partners to run health and welfare benefits — eligibility, annual enrollment, life events, COBRA, billing and ACA compliance — with an AI assistant (Emma) layered over the employee experience. Founded in Chicago in 2000, bswift was acquired by Aetna in 2014, moved into CVS Health, and has operated as an independent company backed by Francisco Partners since the 2022 carve-out. It runs a large connectivity estate: 450+ active carrier file feeds, 300+ pre-built and API integrations, and 150+ API and SSO connections into HCM and payroll platforms including ADP, UKG, Paylocity and Workday. Its production API gateway is live at api.bswift.com, but the REST contract — along with the OpenAPI specs, sandbox environments and webhook event topics bswift describes publicly — is issued only to alliance, integration and channel partners; there is no public developer portal or API reference.'
image: https://www.bswift.com/wp-content/uploads/2024/10/header-logo.svg
layout: provider
modified: '2026-08-06'
name: bswift
nav: Providers
network: true
overview: 'bswift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits Administration, Human Resources, Insurance, and Health Insurance.


  bswift''s developer surface includes engineering blog, changelog, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 16.6
      score: 28.7
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bswift/bswift-2026-10-11T183915.png
security:
- kind: domain-security
  name: bswift Domain Security
  slug: bswift-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: bswift Vulnerability Disclosure
  slug: bswift-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: bswift Trust Center
  slug: bswift-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, SOC 3, HIPAA, HITRUST
slug: bswift
tags:
- Company
- Benefits Administration
- Human Resources
- Insurance
- Health Insurance
- Employee Benefits
- HR Technology
- COBRA
- Enrollment
- Payroll
- Health & Welfare
- Compliance
website: https://www.bswift.com/
---
