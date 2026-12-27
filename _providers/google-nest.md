---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Google Nest Smart Device Management Agentic Access
  operation_count: 5
  slug: google-nest-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://smartdevicemanagement.googleapis.com
  baseurl_source: declared
  description: The Nest Enterprises API from Google Nest Smart Device Management — 7 operation(s) for nest enterprises.
  name: Google Nest Smart Device Management Nest Enterprises API
  phrasing_intents:
  - id: smartdevicemanagement.enterprises.structures.get
    intent: Get a structure
    question: What are the details of one building managed by my enterprise?
  - id: smartdevicemanagement.enterprises.structures.list
    intent: List structures
    question: Which buildings does my enterprise manage?
  - id: smartdevicemanagement.enterprises.structures.rooms.get
    intent: Get a room
    question: What are the details of one room in a structure?
  - id: smartdevicemanagement.enterprises.structures.rooms.list
    intent: List rooms in a structure
    question: Which rooms are in a particular building?
  - id: smartdevicemanagement.enterprises.devices.executeCommand
    intent: Send a command to a device
    question: How do I send a command to a smart device?
  - id: smartdevicemanagement.enterprises.devices.list
    intent: List devices
    question: Which smart devices does my enterprise manage?
  - id: smartdevicemanagement.enterprises.devices.get
    intent: Get a device
    question: What are the details of one smart device?
  phrasing_ops: 7
  slug: google-nest-enterprises-api
artifact_total: 23
collections:
- collection_type: postman
  name: Google Nest Smart Device Management Devices API
  slug: postman-google-nest-devices-api
- collection_type: postman
  name: Google Nest Smart Device Management Devices Rooms API
  slug: postman-google-nest-rooms-api
- collection_type: postman
  name: Google Nest Smart Device Management Devices Structures API
  slug: postman-google-nest-structures-api
- collection_type: open
  name: Google Nest Smart Device Management Devices API
  slug: open-google-nest-devices-api
- collection_type: open
  name: Google Nest Smart Device Management Devices Rooms API
  slug: open-google-nest-rooms-api
- collection_type: open
  name: Google Nest Smart Device Management Devices Structures API
  slug: open-google-nest-structures-api
- collection_type: open
  name: Google Nest Smart Device Management API
  slug: open-openapi
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1942239337:1794453669685895
- group: design
  href: https://artifacts.apis.io/google-nest/rules/google-nest-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-nest-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-nest/rules/google-nest-rules.yml
  title: ''
  type: Spectral
  url: rules/google-nest-rules.yml
- group: design
  href: https://artifacts.apis.io/google-nest/rules/google-nest-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-nest-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-nest/json-ld/google-nest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-nest-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-nest/vocabulary/google-nest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-nest-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-nest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-nest/data-model/google-nest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-nest-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-nest/changelog/google-nest-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-nest-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-nest/conventions/google-nest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-nest-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/nest/device-access/release-notes
- group: design
  href: https://artifacts.apis.io/google-nest/lifecycle/google-nest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-nest-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-nest/errors/google-nest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-nest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-nest/conformance/google-nest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-nest-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-nest/llms/google-nest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-nest-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-nest/well-known/google-nest-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-nest-security.txt
- group: agent
  href: https://artifacts.apis.io/google-nest/well-known/google-nest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-nest-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-nest/hosts/google-nest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-nest-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-nest/integrations/google-nest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-nest-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/google-nest/scopes/google-nest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-nest-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-nest/authentication/google-nest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-nest-authentication.yml
- group: other
  href: https://artifacts.apis.io/google-nest/capabilities/google-nest-capability-edges.yml
  title: Google Nest Smart Device Management Business Capability Map
  type: CapabilityMap
  url: capabilities/google-nest-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-nest/plans/google-nest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-nest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-nest/rate-limits/google-nest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-nest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-nest/finops/google-nest-finops.yml
  title: ''
  type: FinOps
  url: finops/google-nest-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-nest-smart-device-management/overview
- group: agent
  href: https://artifacts.apis.io/google-nest/agentic-access/google-nest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-nest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-nest/security/google-nest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-nest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-nest/security/google-nest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-nest-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-nest
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/nest/device-access
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/nest/device-access/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/nest/device-access
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/nest/device-access/authorize
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/nest/device-access/support
- group: company
  title: ''
  type: Blog
  url: https://blog.google/products/google-nest/rss/
- group: commercial
  href: https://artifacts.apis.io/google-nest/terms/google-nest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-nest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-nest/eligibility/google-nest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-nest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-nest/ai-preferences/google-nest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-nest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-nest/data-license/google-nest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-nest-data-license.yml
created: '2026-03-13'
description: The Smart Device Management (SDM) API is a REST API that allows developers to manage Google Nest devices including thermostats, cameras, doorbells, and displays. It provides access to device traits and commands using a trait-based model, enabling applications to read device state, execute commands to control devices, and manage structures and rooms within a home.
finops:
- has_sources: true
  method: derived
  name: Google Nest Smart Device Management Finops
  primary_unit: subscription
  service_category: ''
  slug: google-nest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-nest.png
json_schemas:
- name: Google Nest Smart Device Management API Schema
  property_count: 0
  slug: google-nest
jsonld:
- class_count: 10
  name: Google Nest Context
  property_count: 13
  slug: google-nest-context
- class_count: 0
  name: Google Nest Context
  property_count: 9
  slug: google-nest
layout: provider
modified: '2026-05-19'
name: Google Nest Smart Device Management
nav: Providers
network: true
overview: 'Google Nest Smart Device Management is listed with 1 API on the [APIs.io](https://apis.io/) network: Nest Enterprises API. Tagged areas include Camera, Device Management, Doorbell, Google Nest, and IoT.


  The Google Nest Smart Device Management catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Nest Smart Device Management''s developer surface includes sandbox, changelog, authentication, developer portal, getting-started guide, documentation, support, and 40 more developer resources.'
plans:
- name: Google Nest Smart Device Management Plans Pricing
  plan_count: 1
  slug: google-nest-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 11
  name: Google Nest Smart Device Management Rate Limits
  slug: google-nest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Nest Smart Device Management — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-nest-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Nest Smart Device Management API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: google-nest-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Google Nest Smart Device Management API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 4
  slug: google-nest-spectral-rules
scopes:
- name: Google Nest Smart Device Management Scopes
  scope_count: 1
  slug: google-nest-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.23
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 61.7
    discoverability: 83.9
    operational_transparency: 78.6
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-nest/google-nest-2026-06-20T182217.png
security:
- kind: authentication
  name: Google Nest Smart Device Management Authentication
  slug: google-nest-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Nest Smart Device Management Domain Security
  slug: google-nest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Nest Smart Device Management Vulnerability Disclosure
  slug: google-nest-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: google-nest-control-device
  slug: google-nest-control-device
  url: https://artifacts.apis.io/google-nest/skills/google-nest-control-device.md
slug: google-nest
tags:
- Camera
- Device Management
- Doorbell
- Google Nest
- IoT
- Smart Home
- Thermostat
website: https://www.google.com/
---
