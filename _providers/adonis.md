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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Adonis platform API for revenue cycle management, including real-time patient eligibility and benefits verification, patient and appointment data retrieval from partner EHR/PM systems, claims, and pay
  name: Adonis API
  slug: adonis-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/adonis/hosts/adonis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adonis-hosts.yml
- group: other
  href: https://artifacts.apis.io/adonis/vendors/adonis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adonis-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.adonis.io/
- group: company
  title: ''
  type: Newsroom
  url: https://adonis.io/news/adonis-launch
- group: company
  title: ''
  type: Blog
  url: https://adonis.io/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://adonis.io/resources/rss.xml
- group: company
  title: ''
  type: Website
  url: https://adonis.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adonis.io/platform
- group: start
  title: ''
  type: SignUp
  url: https://app.adonis.io/
- group: start
  title: ''
  type: Login
  url: https://app.adonis.io/
- group: company
  title: ''
  type: Blog
  url: https://adonis.io/blog
- group: operate
  title: ''
  type: Support
  url: https://adonis.io/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adonis.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://adonis.io/privacy-and-security
- group: agent
  href: https://artifacts.apis.io/adonis/well-known/adonis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adonis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adonis/authentication/adonis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adonis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adonis/scopes/adonis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adonis-scopes.yml
- group: design
  href: https://artifacts.apis.io/adonis/conformance/adonis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adonis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adonis/security/adonis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adonis-domain-security.yml
- group: other
  href: https://artifacts.apis.io/adonis/privacy/adonis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adonis-privacy-policy.yml
- group: docs
  title: ''
  type: Documentation
  url: https://adonis.io/platform
- group: docs
  title: ''
  type: APIReference
  url: https://adonis.io/platform
coverage:
  checked: '2026-12-07'
  detail: The provider's platform page provides only HTML documentation with no publicly available OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://adonis.io/platform
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Adonis is a healthcare Revenue Cycle Management (RCM) technology company that helps physician groups, hospitals, health systems, digital health organizations, and practice management services maximize revenue and reduce the cost and time of collections. Founded in 2022 and headquartered at 3 World Trade Center in New York, Adonis pairs an AI orchestration platform (Adonis AI Agents, Adonis Intelligence, and Adonis Orchestration) with real-time patient eligibility and benefits verification, denial prevention, claims and payment automation, and revenue analytics. The platform integrates with electronic health record and practice management systems including Epic, athenahealth, eClinicalWorks, AdvancedMD, NextGen, DrChrono, Canvas, Healthie, Office Ally, Change Healthcare, and Availity, and exposes API access (for example Patient Verification) for building patient onboarding and intake experiences. Adonis is a General Catalyst portfolio company and has raised over $95M across Series
  A through Series C from General Catalyst, Quadrille Capital, Bling Capital, Max Ventures, and Homebrew.
image: https://adonis.io/favicon.ico
layout: provider
modified: '2026-10-06'
name: Adonis
nav: Providers
network: true
overview: 'Adonis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Billing, and Health IT.


  Adonis'' developer surface includes engineering blog, signup flow, support, authentication, documentation, API reference, and 16 more developer resources.'
random_paper: 38
scopes:
- name: Adonis Scopes
  scope_count: 14
  slug: adonis-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adonis/adonis-2026-07-25T181659.png
security:
- kind: authentication
  name: Adonis Authentication
  slug: adonis-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Adonis Domain Security
  slug: adonis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adonis
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Health IT
- Eligibility Verification
- Claims
- Payments
- Artificial Intelligence
- Automation
- Health Tech
- Software-as-a-Service
website: https://adonis.io/
---
