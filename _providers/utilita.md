---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://status.utilita.co.uk/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The individual Utilita services tracked on the status page.
  name: Utilita Components API
  slug: utilita-components-api
- baseURL: https://status.utilita.co.uk/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Unplanned service incidents and their update timeline.
  name: Utilita Incidents API
  slug: utilita-incidents-api
- baseURL: https://status.utilita.co.uk/api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Planned maintenance windows.
  name: Utilita Scheduled Maintenance API
  slug: utilita-scheduled-maintenance-api
- baseURL: https://status.utilita.co.uk/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Overall page status and rolled-up summary.
  name: Utilita Status API
  slug: utilita-status-api
artifact_total: 16
asyncapis:
- description: ''
  name: Utilita Status Webhooks
  slug: utilita-status-webhooks
collections:
- collection_type: open
  name: Utilita Status API
  slug: open-utilita-status
common:
- group: agent
  href: https://artifacts.apis.io/utilita/skills/utilita-check-service-status.md
  title: ''
  type: AgentSkill
  url: skills/utilita-check-service-status.md
- group: company
  title: ''
  type: Website
  url: https://utilita.co.uk/
- group: company
  title: ''
  type: About
  url: https://utilita.co.uk/about-us
- group: docs
  title: ''
  type: Documentation
  url: https://status.utilita.co.uk/api
- group: docs
  title: ''
  type: APIReference
  url: https://status.utilita.co.uk/api
- group: operate
  title: ''
  type: StatusPage
  url: https://status.utilita.co.uk/
- group: docs
  href: https://artifacts.apis.io/utilita/openapi/_original/utilita-status-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/utilita-status-openapi.yml
- group: build
  href: https://artifacts.apis.io/utilita/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/utilita/asyncapi/utilita-status-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/utilita-status-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/utilita/authentication/utilita-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utilita-authentication.yml
- group: design
  href: https://artifacts.apis.io/utilita/conventions/utilita-conventions.yml
  title: ''
  type: Conventions
  url: conventions/utilita-conventions.yml
- group: design
  href: https://artifacts.apis.io/utilita/errors/utilita-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/utilita-problem-types.yml
- group: design
  href: https://artifacts.apis.io/utilita/data-model/utilita-data-model.yml
  title: ''
  type: DataModel
  url: data-model/utilita-data-model.yml
- group: design
  href: https://artifacts.apis.io/utilita/lifecycle/utilita-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/utilita-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/utilita/conformance/utilita-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utilita-conformance.yml
- group: auth
  href: https://artifacts.apis.io/utilita/security/utilita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utilita-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/utilita/well-known/utilita-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/utilita-well-known.yml
- group: agent
  href: https://artifacts.apis.io/utilita/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/utilita/llms/utilita-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utilita-llms.txt
- group: start
  title: ''
  type: CustomerPortal
  url: https://my.utilita.co.uk/login
- group: start
  title: ''
  type: SignUp
  url: https://join.utilita.co.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://utilita.co.uk/tariffs
- group: operate
  title: ''
  type: Help
  url: https://utilita.co.uk/help
- group: operate
  title: ''
  type: Support
  url: https://utilita.co.uk/contact
- group: operate
  title: ''
  type: Community
  url: https://community.utilita.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://utilita.co.uk/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utilita.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utilita.co.uk/privacy-notice
- group: other
  title: ''
  type: CookiePolicy
  url: https://utilita.co.uk/cookie-policy
- group: company
  title: ''
  type: Careers
  url: https://utilita.co.uk/careers
- group: company
  title: ''
  type: Press
  url: https://www.luxion.group/utilita-press-corner
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/utilita-energy
- group: commercial
  href: https://artifacts.apis.io/utilita/terms/utilita-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/utilita-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/utilita/eligibility/utilita-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/utilita-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/utilita/ai-preferences/utilita-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/utilita-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/utilita/data-license/utilita-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/utilita-data-license.yml
created: '2026-07-27'
description: 'Utilita Energy is a United Kingdom household electricity and gas supplier founded in 2003 and headquartered in Eastleigh, Hampshire, specialising in smart Pay As You Go (prepayment) energy for roughly 800,000 mostly lower-income homes. It sits at the retail end of the GB energy value chain — buying wholesale, holding an Ofgem supply licence, and acceding to the Smart Energy Code as a DCC user — and it was the first company in Great Britain to install a residential smart electricity meter (2005) and a combined smart gas and electricity system (2008). Its ENERGY DATA posture is closed on every axis. Britain mandated the smart-meter INFRASTRUCTURE (the Smart DCC, the Smart Energy Code, SMETS1/SMETS2 devices) rather than a consumer data right, so no CDR- or Green-Button-style obligation compels Utilita to publish a customer data API, and it publishes none: no developer portal, no customer usage API, and no open market or grid data — developer., developers., api., docs. and data.utilita.co.uk
  do not resolve, and /developers, /api, /docs, /data and /openapi.json all return 404. Customer usage and top-up data reaches people only through the My Utilita web portal and mobile app behind an account login; third parties reach GB smart-meter data through the DCC "Other User" route under the Data Access and Privacy Framework, not through Utilita. Utilita does, however, run one genuine public API: the anonymous, CORS-open, documented Utilita Status API at status.utilita.co.uk/api/v2, which reports the live health of 21 tracked components — SMETS1/SMETS2 smart meters, Guest Payments, Open Banking, PayPoint and PayZone top-up channels, the My Utilita app and web portal, Power-up, the websites, the contact centre, smart meter installations and the smart metering network — along with incident and scheduled-maintenance history and self-serve webhook, RSS and Atom notifications. Recorded here as an honest closed-supplier baseline for the UK energy sector, with an operational-transparency surface
  that is real and usable.'
examples:
- key_count: 2
  name: Utilita Status Active Maintenances
  slug: utilita-status-active-maintenances
- key_count: 2
  name: Utilita Status Components
  slug: utilita-status-components
- key_count: 2
  name: Utilita Status Status
  slug: utilita-status-status
- key_count: 5
  name: Utilita Status Summary
  slug: utilita-status-summary
- key_count: 2
  name: Utilita Status Unresolved Incidents
  slug: utilita-status-unresolved-incidents
- key_count: 2
  name: Utilita Status Upcoming Maintenances
  slug: utilita-status-upcoming-maintenances
image: https://utilita.co.uk/favicon.ico
layout: provider
modified: '2026-09-16'
name: Utilita
nav: Providers
network: true
overview: 'Utilita publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Components API, Incidents API, Scheduled Maintenance API, and 1 more. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  The Utilita catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Utilita''s developer surface includes documentation, API reference, code examples, authentication, signup flow, pricing, support, and 29 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Utilita API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: utilita-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 13.2
      score: 29.2
      weight: 0.15
    base: 45.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 36.6
    discoverability: 67.9
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 47.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: GB
      standard: smart-energy-code
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/utilita/utilita-2026-08-17T082702.png
security:
- kind: authentication
  name: Utilita Authentication
  slug: utilita-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Utilita Domain Security
  slug: utilita-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Check Utilita service status
  slug: utilita-check-service-status
  url: https://artifacts.apis.io/utilita/skills/utilita-check-service-status.md
slug: utilita
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Smart Metering
- Prepayment
- Energy Retail
- Status
- Operational Transparency
website: https://utilita.co.uk/
---
