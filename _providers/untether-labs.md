---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Untether Labs Agentic Access
  operation_count: 42
  slug: untether-labs-agentic-access
  summary_line: 42 operations · 13 acting
api_count: 1
apis:
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Appointment Types API from Untether Labs, for appointment types.
  name: Untether Labs Appointment Types API
  slug: untether-labs-appointment-types-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Appointments API from Untether Labs, for appointments.
  name: Untether Labs Appointments API
  slug: untether-labs-appointments-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Employment Types API from Untether Labs, for employment types.
  name: Untether Labs Employment Types API
  slug: untether-labs-employment-types-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Forecasting API from Untether Labs, for forecasting.
  name: Untether Labs Forecasting API
  slug: untether-labs-forecasting-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Providers API from Untether Labs, for providers.
  name: Untether Labs Providers API
  slug: untether-labs-providers-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Reporting API from Untether Labs, for reporting.
  name: Untether Labs Reporting API
  slug: untether-labs-reporting-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Roles API from Untether Labs, for roles.
  name: Untether Labs Roles API
  slug: untether-labs-roles-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Settings API from Untether Labs, for settings.
  name: Untether Labs Settings API
  slug: untether-labs-settings-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Shifts API from Untether Labs, for shifts.
  name: Untether Labs Shifts API
  slug: untether-labs-shifts-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Teams API from Untether Labs, for teams.
  name: Untether Labs Teams API
  slug: untether-labs-teams-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Time Off API from Untether Labs, for time off.
  name: Untether Labs Time Off API
  slug: untether-labs-time-off-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Timekeeping API from Untether Labs, for timekeeping.
  name: Untether Labs Timekeeping API
  slug: untether-labs-timekeeping-api
- baseURL: https://app.untetherlabs.com/api
  baseurl_source: declared
  description: The Users API from Untether Labs, for users.
  name: Untether Labs Users API
  slug: untether-labs-users-api
artifact_total: 33
asyncapis:
- description: ''
  name: Untether Labs Webhooks
  slug: untether-labs-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/untether-labs/agentic-access/untether-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/untether-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/rules/untether-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/untether-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/json-ld/untether-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/untether-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/untether-labs/vocabulary/untether-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/untether-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/untether-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/asyncapi/untether-labs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/untether-labs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/data-model/untether-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/untether-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/conventions/untether-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/untether-labs-conventions.yml
- group: start
  href: https://artifacts.apis.io/untether-labs/sandbox/untether-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/untether-labs-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.untetherlabs.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.untetherlabs.com/
- group: design
  href: https://artifacts.apis.io/untether-labs/lifecycle/untether-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/untether-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/errors/untether-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/untether-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/untether-labs/conformance/untether-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/untether-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/untether-labs/overlays/untether-labs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/untether-labs-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/untether-labs/llms/untether-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/untether-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/untether-labs/hosts/untether-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/untether-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/untether-labs/integrations/untether-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/untether-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/untether-labs/vendors/untether-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/untether-labs-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.untetherlabs.com
- group: auth
  title: ''
  type: Security
  url: https://www.untetherlabs.com/security
- group: auth
  href: https://artifacts.apis.io/untether-labs/authentication/untether-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/untether-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/untether-labs/security/untether-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/untether-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/untether-labs/security/untether-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/untether-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/untether-labs/security/untether-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/untether-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://untetherlabs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.untetherlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.untetherlabs.com/guides/skills
- group: docs
  title: ''
  type: APIReference
  url: https://developers.untetherlabs.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.untetherlabs.com/accessing-the-api
- group: company
  title: ''
  type: Blog
  url: https://www.untetherlabs.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/untetherlabs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.untetherlabs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.untetherlabs.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.untetherlabs.com
- group: start
  title: ''
  type: Login
  url: https://app.untetherlabs.com/signin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/untetherlabs
- group: build
  title: ''
  type: Integrations
  url: https://www.untetherlabs.com/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.untetherlabs.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.untetherlabs.com/privacy
created: '2026-12-24'
description: Untether Labs provides AI workforce management software for healthcare organizations. Its platform includes AI scheduling, AI agents that handle callouts and coverage gaps, demand forecasting, and a mobile interface for shift and time‑off management. The system integrates with payroll and EHR platforms to unify workforce data for care teams and clinical leaders.
image: https://www.untetherlabs.com/opengraph-image?07420ad24a69ccd8
json_schemas:
- name: Appointment
  property_count: 13
  slug: untether-labs-appointment
- name: CreateAppointmentRequest
  property_count: 12
  slug: untether-labs-create-appointment-request
- name: SearchAppointmentSlotsRequest
  property_count: 6
  slug: untether-labs-search-appointment-slots-request
- name: TimeOffPolicy
  property_count: 14
  slug: untether-labs-time-off-policy
- name: TimeOffRequest
  property_count: 18
  slug: untether-labs-time-off-request
- name: UpdateAppointmentRequest
  property_count: 13
  slug: untether-labs-update-appointment-request
jsonld:
- class_count: 85
  name: Untether Labs Context
  property_count: 142
  slug: untether-labs-context
layout: provider
modified: '2026-12-24'
name: Untether Labs
nav: Providers
network: true
overview: 'Untether Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Appointment Types API, Appointments API, Employment Types API, and 10 more. Tagged areas include AI Scheduling, Workforce Management, Healthcare, AI Agents, and Forecasting.


  The Untether Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Untether Labs'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 33 more developer resources.'
plans:
- name: Untether Labs Plans Pricing
  plan_count: 0
  slug: untether-labs-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Untether Labs Rate Limits
  slug: untether-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Untether Labs API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 3
  slug: untether-labs-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 12.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.2
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 83.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Untether Labs Authentication
  slug: untether-labs-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Untether Labs Domain Security
  slug: untether-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Untether Labs Vulnerability Disclosure
  slug: untether-labs-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Untether Labs Trust Center
  slug: untether-labs-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 4
skills:
- name: untether-labs-book-appointment
  slug: untether-labs-book-appointment
  url: https://artifacts.apis.io/untether-labs/skills/untether-labs-book-appointment.md
- name: untether-labs-record-timecard-punch
  slug: untether-labs-record-timecard-punch
  url: https://artifacts.apis.io/untether-labs/skills/untether-labs-record-timecard-punch.md
- name: untether-labs-review-time-off
  slug: untether-labs-review-time-off
  url: https://artifacts.apis.io/untether-labs/skills/untether-labs-review-time-off.md
- name: untether-labs-upload-demand-forecast
  slug: untether-labs-upload-demand-forecast
  url: https://artifacts.apis.io/untether-labs/skills/untether-labs-upload-demand-forecast.md
slug: untether-labs
tags:
- AI Scheduling
- Workforce Management
- Healthcare
- AI Agents
- Forecasting
- Mobile App
- Integration
website: https://untetherlabs.com
---
