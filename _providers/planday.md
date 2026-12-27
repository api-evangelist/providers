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
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Planday's REST API secured by OAuth2 bearer tokens, separated into domains (HR, Absence, Pay, Payroll, Portal, Punchclock, Reports, Revenue, Schedule, Contract Rules, Security Group Membership). Reque
  name: Planday API
  slug: planday-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.planday.com/
- group: auth
  href: https://artifacts.apis.io/planday/security/planday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planday-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openapi.planday.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openapi.planday.com/gettingstarted/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.planday.com/api/absence/
- group: start
  title: ''
  type: GettingStarted
  url: https://openapi.planday.com/gettingstarted/overview/
- group: operate
  title: ''
  type: Support
  url: https://help.planday.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.planday.com/
- group: company
  title: ''
  type: Blog
  url: https://www.planday.com/resources/articles/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.planday.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.planday.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signup.planday.com/
- group: start
  title: ''
  type: Login
  url: https://id.planday.com/findCompanyUrl
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planday.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planday.com/legal/
- group: agent
  href: https://artifacts.apis.io/planday/well-known/planday-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planday-well-known.yml
- group: auth
  href: https://artifacts.apis.io/planday/authentication/planday-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planday-authentication.yml
- group: auth
  href: https://artifacts.apis.io/planday/scopes/planday-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/planday-scopes.yml
- group: design
  href: https://artifacts.apis.io/planday/conformance/planday-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planday-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.planday.com/
- group: design
  href: https://artifacts.apis.io/planday/lifecycle/planday-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planday-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planday/conventions/planday-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planday-conventions.yml
- group: design
  href: https://artifacts.apis.io/planday/data-model/planday-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planday-data-model.yml
- group: agent
  href: https://artifacts.apis.io/planday/mcp/planday-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/planday-mcp.yml
- group: agent
  href: https://artifacts.apis.io/planday/llms/planday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planday-llms.txt
- group: other
  href: https://artifacts.apis.io/planday/compliance/planday-compliance.yml
  title: ''
  type: Attestations
  url: compliance/planday-compliance.yml
created: '2026-07-17'
description: Planday is a workforce management platform for shift-based businesses in hospitality, retail, healthcare, hotels, entertainment, and fitness, offering employee scheduling, time tracking and punch clock, absence and leave management, payroll reporting, staff communication, and HR. Planday (part of Xero) publishes a public REST/OAuth2 developer API at openapi.planday.com, organized into domains such as HR, Absence, Pay, Payroll, Portal, Punchclock, Reports, Revenue, Schedule, Contract Rules, and Security Group Membership, so partners and customers can sync employees, shifts, timesheets, pay rates, and cost data with external systems.
image: https://www.planday.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Planday
nav: Providers
network: true
overview: 'Planday is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Workforce Management, Scheduling, and Time Tracking.


  Planday''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
random_paper: 25
scopes:
- name: Planday Scopes
  scope_count: 78
  slug: planday-scopes
  summary_line: 78 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 18.8
      score: 32.6
      weight: 0.15
    base: 31.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 34.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planday/planday-2026-09-02T151402.png
security:
- kind: authentication
  name: Planday Authentication
  slug: planday-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Planday Domain Security
  slug: planday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planday
tags:
- Company
- Software-as-a-Service
- Workforce Management
- Scheduling
- Time Tracking
- Payroll
- Human Resources
- Hospitality
- Retail
- REST
- OAuth
- Authentication
website: https://www.planday.com/
---
