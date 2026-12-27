---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: ecobee Agentic Access
  operation_count: 16
  slug: ecobee-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: OAuth 2.0 PIN and authorization-code flows and token refresh.
  name: ecobee Authorization API
  phrasing_intents:
  - id: authorize
    intent: Start an authorization flow
    question: How do I get a PIN to connect my app to a user's thermostats?
  - id: token
    intent: Exchange or refresh tokens
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: ecobee-authorization-api
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: Utility demand response events.
  name: ecobee Demand Response API
  phrasing_intents:
  - id: listDemandResponses
    intent: List demand response events
    question: What demand response events are currently scheduled?
  - id: issueDemandResponse
    intent: Issue or cancel a demand response
    question: How do I send a demand response event to a set of thermostats?
  phrasing_ops: 2
  slug: ecobee-demand-response-api
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: Group registered thermostats.
  name: ecobee Group API
  phrasing_intents:
  - id: getGroups
    intent: Get groups of thermostats
    question: How do I see the groups and grouping of thermostats?
  - id: updateGroups
    intent: Create or update thermostat groups
    question: How do I group my thermostats together?
  phrasing_ops: 2
  slug: ecobee-group-api
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: EMS/Utility management-set hierarchy of thermostats, sets, and users.
  name: ecobee Hierarchy API
  phrasing_intents:
  - id: hierarchyThermostat
    intent: Register, unregister, move or assign thermostats
    question: How do I register a new thermostat with the hierarchy?
  - id: listHierarchySets
    intent: List management sets
    question: Which management sets exist in my account hierarchy?
  - id: manageHierarchySet
    intent: Add, remove, rename or move a management set
    question: How do I create a new management set?
  - id: listHierarchyUsers
    intent: List users in the hierarchy
    question: Who are the users in my account hierarchy?
  - id: manageHierarchyUser
    intent: Add, update, remove or unregister a hierarchy user
    question: How do I add a user to the hierarchy?
  phrasing_ops: 5
  slug: ecobee-hierarchy-api
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: Historical runtime and meter reports.
  name: ecobee Reports API
  phrasing_intents:
  - id: getRuntimeReport
    intent: Get five-minute runtime history for thermostats
    question: How do I get five-minute runtime data for my thermostats over a date range?
  - id: getMeterReport
    intent: Get meter reading history for thermostats
    question: How do I get energy meter readings for my thermostats over a date range?
  phrasing_ops: 2
  slug: ecobee-reports-api
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: Read thermostat state and poll for changes.
  name: ecobee Thermostat API
  phrasing_intents:
  - id: getThermostats
    intent: Get full thermostat objects
    question: How do I get the current temperature and settings for each of my thermostats?
  - id: getThermostatSummary
    intent: Get thermostat summary with revision timestamps
    question: Can I check whether a thermostat's settings changed without fetching it again?
  phrasing_ops: 2
  slug: ecobee-thermostat-api
- baseURL: https://api.ecobee.com/1
  baseurl_source: declared
  description: Update writable properties and run thermostat functions.
  name: ecobee Thermostat Update API
  phrasing_intents:
  - id: updateThermostats
    intent: Update thermostats or run functions
    question: How do I change the temperature settings on my thermostats?
  phrasing_ops: 1
  slug: ecobee-thermostat-update-api
artifact_total: 38
collections:
- collection_type: open
  name: ecobee Authorization API
  slug: open-ecobee-authorization-api
- collection_type: open
  name: ecobee Authorization Demand Response API
  slug: open-ecobee-demand-response-api
- collection_type: open
  name: ecobee Authorization Group API
  slug: open-ecobee-group-api
- collection_type: open
  name: ecobee Authorization Hierarchy API
  slug: open-ecobee-hierarchy-api
- collection_type: open
  name: ecobee Authorization Reports API
  slug: open-ecobee-reports-api
- collection_type: open
  name: ecobee Authorization Thermostat API
  slug: open-ecobee-thermostat-api
- collection_type: open
  name: ecobee Authorization Thermostat Update API
  slug: open-ecobee-thermostat-update-api
- collection_type: open
  name: ecobee API
  slug: open-ecobee
common:
- group: design
  href: https://artifacts.apis.io/ecobee/rules/ecobee-rules.yml
  title: ''
  type: Spectral
  url: rules/ecobee-rules.yml
- group: design
  href: https://artifacts.apis.io/ecobee/json-ld/ecobee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecobee-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecobee/vocabulary/ecobee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecobee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecobee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecobee/data-model/ecobee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecobee-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecobee/errors/ecobee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecobee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecobee/conformance/ecobee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecobee-conformance.yml
- group: other
  href: https://artifacts.apis.io/ecobee/overlays/ecobee-authorization-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ecobee-authorization-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ecobee/well-known/ecobee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecobee-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecobee/hosts/ecobee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecobee-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecobee/integrations/ecobee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ecobee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ecobee/vendors/ecobee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecobee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ecobee.com/en-us/terms-of-sale/
- group: operate
  title: ''
  type: Support
  url: https://support.ecobee.com/s/?language=en_US
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ecobee.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.ecobee.com/en-us/register/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecobee.com/en-us/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecobee.com/en-us/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ecobee.com/home/developer/api/introduction/index.shtml
- group: other
  href: https://artifacts.apis.io/ecobee/capabilities/ecobee-capability-edges.yml
  title: ecobee Business Capability Map
  type: CapabilityMap
  url: capabilities/ecobee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecobee/agentic-access/ecobee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecobee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ecobee/security/ecobee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecobee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ecobee/authentication/ecobee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecobee-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ecobee
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ecobee
- group: company
  title: ''
  type: Website
  url: https://www.ecobee.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ecobee.com/home/developer/api/introduction/index.shtml
- group: commercial
  href: https://artifacts.apis.io/ecobee/plans/ecobee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecobee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ecobee/rate-limits/ecobee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecobee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecobee/finops/ecobee-finops.yml
  title: ''
  type: FinOps
  url: finops/ecobee-finops.yml
coverage:
  checked: '2026-12-08'
  detail: API requires OAuth 2.0 PIN or authorization-code flow, no public contract accessible without authentication.
  evidence:
  - status: 200
    url: https://api.ecobee.com/1
  - status: 200
    url: https://developer.ecobee.com/home/developer/api/introduction/index.shtml
  reason: auth-required
  state: gated
created: '2026-07-03'
description: ecobee makes smart Wi-Fi thermostats, room sensors, cameras, and other connected home devices. The ecobee API is a REST-like JSON interface, based at https://api.ecobee.com/1/, that lets authorized third-party applications read and control registered ecobee thermostats - retrieving live runtime state, settings, sensors, and equipment status, updating programs and comfort settings via thermostat functions, pulling historical runtime and meter reports, grouping thermostats, and (for EMS and Utility accounts) organizing thermostats in a management-set hierarchy and issuing demand response events. Authorization uses OAuth 2.0 with an ecobee PIN flow or the standard authorization-code flow, plus refresh tokens. NOTE - as of late 2024 ecobee closed its developer program to new API-key registrations; existing keys continue to function.
finops:
- has_sources: true
  method: generated
  name: ecobee Finops
  primary_unit: ''
  service_category: IoT and Smart Home
  slug: ecobee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecobee.png
json_schemas:
- name: DemandResponseRequest
  property_count: 3
  slug: ecobee-demand-response-request
- name: GroupRequest
  property_count: 2
  slug: ecobee-group-request
- name: GroupResponse
  property_count: 2
  slug: ecobee-group-response
- name: HierarchySetRequest
  property_count: 4
  slug: ecobee-hierarchy-set-request
- name: HierarchyThermostatRequest
  property_count: 3
  slug: ecobee-hierarchy-thermostat-request
- name: HierarchyUserRequest
  property_count: 4
  slug: ecobee-hierarchy-user-request
- name: PinResponse
  property_count: 5
  slug: ecobee-pin-response
- name: RuntimeReportResponse
  property_count: 5
  slug: ecobee-runtime-report-response
- name: StatusResponse
  property_count: 1
  slug: ecobee-status-response
- name: ThermostatResponse
  property_count: 3
  slug: ecobee-thermostat-response
- name: ThermostatSummaryResponse
  property_count: 4
  slug: ecobee-thermostat-summary-response
- name: TokenResponse
  property_count: 5
  slug: ecobee-token-response
- name: UpdateThermostatRequest
  property_count: 3
  slug: ecobee-update-thermostat-request
jsonld:
- class_count: 20
  name: Ecobee Context
  property_count: 63
  slug: ecobee-context
layout: provider
modified: '2026-07-03'
name: ecobee
nav: Providers
network: true
overview: 'ecobee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorization API, Demand Response API, Group API, and 4 more. Tagged areas include Smart Home, Thermostat, IoT, HVAC, and Energy.


  The ecobee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ecobee''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, and 25 more developer resources.'
plans:
- name: ecobee Plans Pricing
  plan_count: 2
  slug: ecobee-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: ecobee Rate Limits
  slug: ecobee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: ecobee API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 3
  slug: ecobee-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 47.1
    discoverability: 67.9
    operational_transparency: 26.2
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ecobee/ecobee-2026-07-25T212750.png
security:
- kind: authentication
  name: ecobee Authentication
  slug: ecobee-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ecobee Domain Security
  slug: ecobee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: ecobee-authorization-flow
  slug: ecobee-authorization-flow
  url: https://artifacts.apis.io/ecobee/skills/ecobee-authorization-flow.md
- name: ecobee-demand-response-issue
  slug: ecobee-demand-response-issue
  url: https://artifacts.apis.io/ecobee/skills/ecobee-demand-response-issue.md
slug: ecobee
tags:
- Smart Home
- Thermostat
- IoT
- HVAC
- Energy
- Home Automation
- Demand Response
website: https://www.ecobee.com
---
