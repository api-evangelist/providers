---
access_model:
  confidence: high
  label: Public spec, gated credentials
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://docs.ritten.io/
  - https://docs.ritten.io/swagger/openapi.yaml
  - https://www.ritten.io/
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: The calendar API from Ritten — 2 operation(s) for calendar.
  name: Ritten Calendar API
  slug: ritten-calendar-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for accessing CRM cases (admissions pipeline).
  name: Ritten Cases API
  slug: ritten-cases-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: The contacts API from Ritten — 3 operation(s) for contacts.
  name: Ritten Contacts API
  slug: ritten-contacts-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for creating clinical encounters (visits) and discovering the encounter types they are created from.
  name: Ritten Encounters API
  slug: ritten-encounters-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for accessing clinic facilities (service locations).
  name: Ritten Facilities API
  slug: ritten-facilities-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for accessing form definitions and form-related data.
  name: Ritten Forms API
  slug: ritten-forms-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Ritten provides insights and reporting endpoints for analytics and data export. These endpoints return various reports about admissions, discharges, census, billing, and CRM data. Most endpoints suppo
  name: Ritten Insights API
  slug: ritten-insights-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: The insurance API from Ritten — 2 operation(s) for insurance.
  name: Ritten Insurance API
  slug: ritten-insurance-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for accessing CRM organizations and organization members. Requires CRM to be available for the target clinic (`X-Ritten-Tenant`). Integrations must be explicitly provisioned by Ritten for or
  name: Ritten Organizations API
  slug: ritten-organizations-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: The patients API from Ritten — 8 operation(s) for patients.
  name: Ritten Patients API
  slug: ritten-patients-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for creating, accessing, and managing clinic programs.
  name: Ritten Programs API
  slug: ritten-programs-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: Endpoints for accessing clinic tasks. Tasks linked to a client are only returned when the integration is authorized to read that client.
  name: Ritten Tasks API
  slug: ritten-tasks-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: The users API from Ritten — 6 operation(s) for users.
  name: Ritten Users API
  slug: ritten-users-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: 'Ritten provides webhooks for various events that occur in the system. Integrating partners can subscribe to these events to receive real-time updates. Webhooks sent from Ritten are POST requests with '
  name: Ritten Webhooks API
  slug: ritten-webhooks-api
- baseURL: https://api.ritten.io/v1
  baseurl_source: declared
  description: OAuth 2.0 token endpoint for obtaining access tokens. This is the recommended way to authenticate with the Ritten External API.
  name: Ritten OAUTH API
  slug: ritten-oauth-api
artifact_total: 26
asyncapis:
- description: ''
  name: Ritten Webhooks
  slug: ritten-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ritten/capabilities/ritten-capability-edges.yml
  title: Ritten Business Capability Map
  type: CapabilityMap
  url: capabilities/ritten-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ritten.io
- group: company
  title: ''
  type: Blog
  url: https://www.ritten.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ritten.io/support
- group: start
  title: ''
  type: Login
  url: https://secure.ritten.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ritten.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ritten.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.ritten.io/
- group: design
  href: https://artifacts.apis.io/ritten/conformance/ritten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ritten-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ritten/security/ritten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ritten-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ritten.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ritten.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ritten.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rittenlabs
- group: auth
  href: https://artifacts.apis.io/ritten/authentication/ritten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ritten-authentication.yml
- group: design
  href: https://artifacts.apis.io/ritten/conventions/ritten-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ritten-conventions.yml
- group: design
  href: https://artifacts.apis.io/ritten/errors/ritten-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ritten-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/ritten/rate-limits/ritten-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ritten-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ritten/lifecycle/ritten-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ritten-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/ritten/plans/ritten-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ritten-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/ritten/sandbox/ritten-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ritten-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ritten/data-model/ritten-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ritten-data-model.yml
- group: design
  href: https://artifacts.apis.io/ritten/asyncapi/ritten-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ritten-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ritten/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ritten/overlays/ritten-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ritten-external-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ritten/llms/ritten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ritten-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ritten/terms/ritten-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ritten-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ritten/privacy/ritten-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ritten-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ritten/compliance/ritten-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ritten-compliance.yml
- group: other
  href: https://artifacts.apis.io/ritten/eligibility/ritten-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ritten-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ritten/data-license/ritten-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ritten-data-license.yml
created: '2026-07-17'
description: Ritten is a cloud-based electronic medical record (EMR), CRM and revenue-cycle platform built specifically for behavioral health and substance-use treatment organizations - detox, residential, PHP/IOP, and outpatient providers. Its browser-based product covers clinical documentation (group and individual notes, AI-assisted charting), scheduling, revenue-cycle management (claims, billing, authorizations), a HIPAA-compliant patient portal, treatment planning, compliance tooling (audit trails, signature routing), and outcomes reporting. Ritten publishes a public REST contract for integrating partners - the Ritten External API - documented with an OpenAPI 3.1.0 definition covering 56 paths, 71 operations and 93 schemas across patients, contacts, CRM cases, programs, facilities, organizations, tasks, encounters, forms, insurance payers, users and a 17-operation insights and reporting family, plus six webhook events. Authentication is OAuth 2.0 client_credentials with a required X-Ritten-Tenant
  header selecting the clinic instance; credentials are provisioned by Ritten to partners rather than self-service. Ritten is built for HIPAA-regulated and 42 CFR Part 2 confidentiality requirements with role-based access controls and audit logs, and supports operational integrations for e-prescribing, labs, eligibility/billing clearinghouses, and telehealth. Backed by 8VC and Threshold Ventures; based in Philadelphia, PA.
finops:
- has_sources: true
  method: derived
  name: Ritten Finops
  primary_unit: ''
  service_category: ''
  slug: ritten-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ritten.png
layout: provider
modified: '2026-08-15'
name: Ritten
nav: Providers
network: true
overview: 'Ritten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Calendar API, Cases API, Contacts API, and 12 more. Tagged areas include Company, Behavioral Health, Electronic Health Records, Healthcare, and Practice Management.


  The Ritten catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ritten''s developer surface includes engineering blog, support, documentation, API reference, authentication, sandbox, and 25 more developer resources.'
plans:
- name: Ritten Plans Pricing
  plan_count: 0
  slug: ritten-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Ritten Rate Limits
  slug: ritten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Ritten API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 10
  slug: ritten-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.22
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.4
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 61.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 55.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.3
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ritten/ritten-2026-08-17T081615.png
security:
- kind: authentication
  name: Ritten Authentication
  slug: ritten-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Ritten Domain Security
  slug: ritten-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Admit a patient to a Ritten program
  slug: ritten-admit-patient
- name: Pull Ritten census and outcomes reports
  slug: ritten-census-and-outcomes-reporting
- name: Work the Ritten CRM admissions pipeline
  slug: ritten-crm-intake-pipeline
- name: Sync a Ritten patient roster
  slug: ritten-sync-patient-roster
slug: ritten
tags:
- Company
- Behavioral Health
- Electronic Health Records
- Healthcare
- Practice Management
- HIPAA
- Revenue Cycle Management
- Clinical Documentation
- Telehealth
- OpenAPI
- Webhook
- Behavioral Health API
- Substance Use Treatment
- 42 CFR Part 2
- Mental Health
website: https://ritten.io
---
