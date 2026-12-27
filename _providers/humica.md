---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    event_surface_described: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Employment Hero platform (behind humi.ca) — employees, organisations, payroll, leave, timesheets, rostering, documents, and webhooks. OAuth 2.0 authorization-code with PKCE; Bearer to
  name: Employment Hero API
  slug: employment-hero-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://employmenthero.com/en-ca/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://employmenthero.com/en-ca/feed/
- group: auth
  href: https://artifacts.apis.io/humica/security/humica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/humica-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://employmenthero.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/humica/security/humica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://employmenthero.com/en-ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.employmenthero.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.employmenthero.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.employmenthero.com/api-references
- group: auth
  href: https://artifacts.apis.io/humica/authentication/humica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humica-authentication.yml
- group: auth
  href: https://artifacts.apis.io/humica/scopes/humica-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/humica-scopes.yml
- group: design
  href: https://artifacts.apis.io/humica/conventions/humica-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humica-conventions.yml
- group: design
  href: https://artifacts.apis.io/humica/lifecycle/humica-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humica-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.employmenthero.com
- group: operate
  href: https://artifacts.apis.io/humica/changelog/humica-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/humica-changelog.yml
- group: design
  href: https://artifacts.apis.io/humica/conformance/humica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humica-conformance.yml
- group: design
  href: https://artifacts.apis.io/humica/data-model/humica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humica-data-model.yml
- group: agent
  href: https://artifacts.apis.io/humica/mcp/humica-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/humica-mcp.yml
- group: design
  href: https://artifacts.apis.io/humica/data-model/humica-data-model.yml
  title: ''
  type: Webhooks
  url: data-model/humica-data-model.yml
- group: agent
  href: https://artifacts.apis.io/humica/well-known/humica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humica-well-known.yml
- group: auth
  href: https://artifacts.apis.io/humica/well-known/humica-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humica-security.txt
- group: agent
  href: https://artifacts.apis.io/humica/llms/humica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humica-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://employmenthero.com/en-ca/integrations/
- group: operate
  title: ''
  type: Support
  url: https://help.employmenthero.info/hc/en-ca/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.humi.ca/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://employmenthero.com/en-ca/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://employmenthero.com/en-ca/legals/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://employmenthero.com/en-ca/legals/privacy-policy/
created: '2026-07-17'
description: humi.ca is the Canadian HR, payroll, benefits, and hiring platform originally built as Humi and now operating as Employment Hero Canada (humi.ca redirects to employmenthero.com/en-ca). The platform is an all-in-one Employment Operating System covering HR management, payroll processing, applicant tracking (ATS), employee experience, learning, and Employer-of-Record hiring across 180+ countries. Employment Hero exposes a public REST API at api.employmenthero.com, secured with OAuth 2.0 authorization-code plus PKCE (mandatory from 2026-09-14), with documented resources spanning employees, organisations, payroll, leave, timesheets, rostering, documents, and webhooks, plus a partner integration marketplace (Xero, QuickBooks, Slack, Google Workspace, Microsoft 365, Square, Indeed, LinkedIn and more).
image: https://employmenthero.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: humi.ca
nav: Providers
network: true
overview: 'humi.ca is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Payroll, Benefits, and Applicant Tracking.


  humi.ca''s developer surface includes engineering blog, documentation, API reference, authentication, changelog, support, and 22 more developer resources.'
random_paper: 31
scopes:
- name: humi.ca Scopes
  scope_count: 2
  slug: humica-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 18.8
      score: 40.2
      weight: 0.15
    base: 27.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humica/humica-2026-07-25T221713.png
security:
- kind: authentication
  name: humi.ca Authentication
  slug: humica-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: humi.ca Domain Security
  slug: humica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: humi.ca Vulnerability Disclosure
  slug: humica-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: humica
tags:
- Company
- Human Resources
- Payroll
- Benefits
- Applicant Tracking
- Employer of Record
- Canada
- Software-as-a-Service
- Employee Benefits
website: https://employmenthero.com/en-ca/
---
