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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 117
  human_in_the_loop: 0
  name: Planbase Agentic Access
  operation_count: 189
  slug: planbase-agentic-access
  summary_line: 189 operations · 117 acting
api_count: 2
apis:
- description: Remote Model Context Protocol server for Planbase, protected by OAuth 2.1 (authorization code with PKCE S256, dynamic client registration) at auth.joinplanbase.com with planbase:read and planbase:writ
  name: Planbase MCP Server
  slug: planbase-mcp-server
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Activities API from Planbase, for activities.
  name: Planbase Activities API
  slug: planbase-activities-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Activity Types API from Planbase, for activity types.
  name: Planbase Activity Types API
  slug: planbase-activity-types-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The AI Security API from Planbase, for ai security.
  name: Planbase AI Security API
  slug: planbase-ai-security-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Availabilities API from Planbase, for availabilities.
  name: Planbase Availabilities API
  slug: planbase-availabilities-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Clients API from Planbase, for clients.
  name: Planbase Clients API
  slug: planbase-clients-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Clocking API from Planbase, for clocking.
  name: Planbase Clocking API
  slug: planbase-clocking-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Custom Options API from Planbase, for custom options.
  name: Planbase Custom Options API
  slug: planbase-custom-options-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Devices API from Planbase, for devices.
  name: Planbase Devices API
  slug: planbase-devices-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Escalations API from Planbase, for escalations.
  name: Planbase Escalations API
  slug: planbase-escalations-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The External Auth API from Planbase, for external auth.
  name: Planbase External Auth API
  slug: planbase-external-auth-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Forecasting API from Planbase, for forecasting.
  name: Planbase Forecasting API
  slug: planbase-forecasting-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Google Calendar Webhook API from Planbase, for google calendar webhook.
  name: Planbase Google Calendar Webhook API
  slug: planbase-google-calendar-webhook-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Health API from Planbase, for health.
  name: Planbase Health API
  slug: planbase-health-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Integration Webhook API from Planbase, for integration webhook.
  name: Planbase Integration Webhook API
  slug: planbase-integration-webhook-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The License Types API from Planbase, for license types.
  name: Planbase License Types API
  slug: planbase-license-types-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Licensing API from Planbase, for licensing.
  name: Planbase Licensing API
  slug: planbase-licensing-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Patients API from Planbase, for patients.
  name: Planbase Patients API
  slug: planbase-patients-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Pay Cycles API from Planbase, for pay cycles.
  name: Planbase Pay Cycles API
  slug: planbase-pay-cycles-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Pay Rules API from Planbase, for pay rules.
  name: Planbase Pay Rules API
  slug: planbase-pay-rules-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Payments API from Planbase, for payments.
  name: Planbase Payments API
  slug: planbase-payments-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Payors API from Planbase, for payors.
  name: Planbase Payors API
  slug: planbase-payors-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The People API from Planbase, for people.
  name: Planbase People API
  slug: planbase-people-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Prompts API from Planbase, for prompts.
  name: Planbase Prompts API
  slug: planbase-prompts-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The PropelAuth Webhook API from Planbase, for propelauth webhook.
  name: Planbase PropelAuth Webhook API
  slug: planbase-propelauth-webhook-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The RB2B Webhook API from Planbase, for rb2b webhook.
  name: Planbase RB2B Webhook API
  slug: planbase-rb2b-webhook-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Recurrences API from Planbase, for recurrences.
  name: Planbase Recurrences API
  slug: planbase-recurrences-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Requests API from Planbase, for requests.
  name: Planbase Requests API
  slug: planbase-requests-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Roles API from Planbase, for roles.
  name: Planbase Roles API
  slug: planbase-roles-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Rulesets API from Planbase, for rulesets.
  name: Planbase Rulesets API
  slug: planbase-rulesets-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Shift Types API from Planbase, for shift types.
  name: Planbase Shift Types API
  slug: planbase-shift-types-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Shifts API from Planbase, for shifts.
  name: Planbase Shifts API
  slug: planbase-shifts-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Simulate Events API from Planbase, for simulate events.
  name: Planbase Simulate Events API
  slug: planbase-simulate-events-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Slack Post API from Planbase, for slack post.
  name: Planbase Slack Post API
  slug: planbase-slack-post-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Slots API from Planbase, for slots.
  name: Planbase Slots API
  slug: planbase-slots-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The SMS Webhook API from Planbase, for sms webhook.
  name: Planbase SMS Webhook API
  slug: planbase-sms-webhook-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Teams API from Planbase, for teams.
  name: Planbase Teams API
  slug: planbase-teams-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The Unavailabilities API from Planbase, for unavailabilities.
  name: Planbase Unavailabilities API
  slug: planbase-unavailabilities-api
- baseURL: https://api.joinplanbase.com
  baseurl_source: declared
  description: The UnavailabilityTypes API from Planbase, for unavailabilitytypes.
  name: Planbase Unavailability Types API
  slug: planbase-unavailabilitytypes-api
artifact_total: 61
common:
- group: build
  href: https://artifacts.apis.io/planbase/integrations/planbase-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/planbase-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.joinplanbase.com/
- group: agent
  href: https://artifacts.apis.io/planbase/agentic-access/planbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planbase-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/planbase/rate-limits/planbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planbase-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/planbase/rules/planbase-rules.yml
  title: ''
  type: Spectral
  url: rules/planbase-rules.yml
- group: design
  href: https://artifacts.apis.io/planbase/json-ld/planbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/planbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/planbase/vocabulary/planbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planbase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/planbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/planbase/data-model/planbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/planbase/conventions/planbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planbase-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/planbase
- group: auth
  href: https://artifacts.apis.io/planbase/security/planbase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planbase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/planbase/scopes/planbase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/planbase-scopes.yml
- group: design
  href: https://artifacts.apis.io/planbase/errors/planbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planbase/conformance/planbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planbase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/planbase/llms/planbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planbase-llms.txt
- group: auth
  href: https://artifacts.apis.io/planbase/well-known/planbase-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/planbase-help-security.txt
- group: agent
  href: https://artifacts.apis.io/planbase/well-known/planbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/planbase/hosts/planbase-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/planbase/vendors/planbase-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planbase-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.joinplanbase.com/blog/funding
- group: company
  title: ''
  type: Website
  url: https://www.joinplanbase.com/
- group: auth
  href: https://artifacts.apis.io/planbase/authentication/planbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planbase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/planbase/security/planbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planbase-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinplanbase.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.joinplanbase.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.joinplanbase.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.joinplanbase.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.joinplanbase.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.joinplanbase.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinplanbase.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinplanbase.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joinplanbase
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/planbase/jobs
- group: agent
  title: Website llms.txt
  type: LLMsTxt
  url: https://www.joinplanbase.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.joinplanbase.com/privacy
created: '2026-12-23'
description: 'Planbase (Planbase Technologies Inc., Y Combinator-backed) builds AI-powered provider operations for distributed healthcare teams: scheduling and shift coverage, credentialing and license tracking, onboarding, and payroll/payments for 1099 and W-2 clinicians, aimed at telehealth, virtual care, multi-site clinics and provider networks. It publishes a REST API (bearer API keys created in the app) documented at docs.joinplanbase.com with a live OpenAPI 3.1 definition, plus an OAuth 2.1-protected remote MCP server.'
image: https://www.joinplanbase.com/favicon.ico
json_schemas:
- name: ActivityTypeOutAPI
  property_count: 45
  slug: planbase-activity-type-out-api
- name: CurrentUserResponse
  property_count: 57
  slug: planbase-current-user-response
- name: DynamicShiftOut
  property_count: 45
  slug: planbase-dynamic-shift-out
- name: PersonNew
  property_count: 51
  slug: planbase-person-new
- name: PersonRead
  property_count: 50
  slug: planbase-person-read
- name: PersonUpdateAPI
  property_count: 53
  slug: planbase-person-update-api
jsonld:
- class_count: 120
  name: Planbase Context
  property_count: 363
  slug: planbase-context
layout: provider
mcp_servers:
- description: Remote MCP server advertised by Planbase's OAuth protected-resource metadata. An anonymous initialize returns 401 invalid_token with a WWW-Authenticate resource_metadata challenge, so the tool list co
  name: Planbase MCP Server
  slug: planbase-mcp-server
modified: '2026-12-23'
name: Planbase
nav: Providers
network: true
overview: 'Planbase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Activities API, Activity Types API, AI Security API, and 36 more. Tagged areas include Company, Healthcare, Telehealth, Workforce Management, and Scheduling.


  The Planbase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Planbase''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, and 30 more developer resources.'
plans:
- name: Planbase Plans Pricing
  plan_count: 0
  slug: planbase-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Planbase Rate Limits
  slug: planbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Planbase API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 10
  slug: planbase-rules
scopes:
- name: Planbase Scopes
  scope_count: 2
  slug: planbase-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 12.1
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Planbase Authentication
  slug: planbase-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Planbase Domain Security
  slug: planbase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Planbase Trust Center
  slug: planbase-trust-center
  summary_line: SOC 2 Type 2, HIPAA
skill_count: 6
skills:
- name: planbase-add-client-and-list
  slug: planbase-add-client-and-list
  url: https://artifacts.apis.io/planbase/skills/planbase-add-client-and-list.md
- name: planbase-book-appointment
  slug: planbase-book-appointment
  url: https://artifacts.apis.io/planbase/skills/planbase-book-appointment.md
- name: planbase-fill-vacant-shifts
  slug: planbase-fill-vacant-shifts
  url: https://artifacts.apis.io/planbase/skills/planbase-fill-vacant-shifts.md
- name: planbase-manage-requests
  slug: planbase-manage-requests
  url: https://artifacts.apis.io/planbase/skills/planbase-manage-requests.md
- name: planbase-pay-cycles-crud
  slug: planbase-pay-cycles-crud
  url: https://artifacts.apis.io/planbase/skills/planbase-pay-cycles-crud.md
- name: planbase-process-request
  slug: planbase-process-request
  url: https://artifacts.apis.io/planbase/skills/planbase-process-request.md
slug: planbase
tags:
- Company
- Healthcare
- Telehealth
- Workforce Management
- Scheduling
- Credentialing
- Payroll
- Artificial Intelligence
- MCP
website: https://www.joinplanbase.com/
---
