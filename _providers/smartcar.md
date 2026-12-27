---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 2
  name: Smartcar Agentic Access
  operation_count: 21
  slug: smartcar-agentic-access
  summary_line: 21 operations · 7 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://vehicle.api.smartcar.com/v2.0
  baseurl_source: spec
  description: EV charging management and status
  name: Smartcar Charging API
  slug: smartcar-charging-api
- baseURL: https://vehicle.api.smartcar.com/v2.0
  baseurl_source: spec
  description: Manage vehicle connections and user authorizations
  name: Smartcar Connections API
  slug: smartcar-connections-api
- baseURL: https://vehicle.api.smartcar.com/v2.0
  baseurl_source: spec
  description: Vehicle navigation and destination setting
  name: Smartcar Navigation API
  slug: smartcar-navigation-api
- baseURL: https://vehicle.api.smartcar.com/v2.0
  baseurl_source: spec
  description: Vehicle security, locking and unlocking
  name: Smartcar Security API
  slug: smartcar-security-api
- baseURL: https://vehicle.api.smartcar.com/v2.0
  baseurl_source: spec
  description: Read vehicle signals and status data
  name: Smartcar Vehicle Data API
  slug: smartcar-vehicle-data-api
artifact_total: 40
collections:
- collection_type: open
  name: Smartcar Vehicles Charging API
  slug: open-smartcar-charging-api
- collection_type: open
  name: Smartcar Vehicles Charging Connections API
  slug: open-smartcar-connections-api
- collection_type: open
  name: Smartcar Vehicles Charging Navigation API
  slug: open-smartcar-navigation-api
- collection_type: open
  name: Smartcar Vehicles Charging Security API
  slug: open-smartcar-security-api
- collection_type: open
  name: Smartcar Vehicles Charging Vehicle Data API
  slug: open-smartcar-vehicle-data-api
- collection_type: open
  name: Smartcar Vehicles API
  slug: open-smartcar-vehicles
common:
- group: design
  href: https://artifacts.apis.io/smartcar/rules/smartcar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/smartcar-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/smartcar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smartcar/data-model/smartcar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartcar-data-model.yml
- group: operate
  href: https://artifacts.apis.io/smartcar/changelog/smartcar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smartcar-changelog.yml
- group: design
  href: https://artifacts.apis.io/smartcar/conventions/smartcar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartcar-conventions.yml
- group: start
  href: https://artifacts.apis.io/smartcar/sandbox/smartcar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smartcar-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.smartcar.com/
- group: auth
  title: ''
  type: Security
  url: https://smartcar.com/vdp
- group: design
  href: https://artifacts.apis.io/smartcar/errors/smartcar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartcar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartcar/conformance/smartcar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartcar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartcar/llms/smartcar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartcar-llms.txt
- group: other
  href: https://artifacts.apis.io/smartcar/a2a/smartcar-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/smartcar-a2a.yml
- group: auth
  href: https://artifacts.apis.io/smartcar/well-known/smartcar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartcar-security.txt
- group: auth
  href: https://artifacts.apis.io/smartcar/well-known/smartcar-brandreliability-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartcar-brandreliability-security.txt
- group: agent
  href: https://artifacts.apis.io/smartcar/well-known/smartcar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartcar-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartcar/hosts/smartcar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartcar-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartcar/integrations/smartcar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smartcar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smartcar/vendors/smartcar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartcar-vendors.yml
- group: build
  href: https://artifacts.apis.io/smartcar/packages/smartcar-packages.yml
  title: ''
  type: SDKs
  url: packages/smartcar-packages.yml
- group: build
  href: https://artifacts.apis.io/smartcar/packages/smartcar-packages.yml
  title: ''
  type: Packages
  url: packages/smartcar-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartcar.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smartcar.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartcar.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://smartcar.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://smartcar.com/docs/changelog/latest
- group: docs
  title: ''
  type: APIReference
  url: https://smartcar.com/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://smartcar.com/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/smartcar/security/smartcar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smartcar-vulnerability-disclosure.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/smartcar/overview
- group: commercial
  href: https://artifacts.apis.io/smartcar/plans/smartcar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartcar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartcar/rate-limits/smartcar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartcar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartcar/finops/smartcar-finops.yml
  title: ''
  type: FinOps
  url: finops/smartcar-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://smartcar.com/blog
- group: other
  href: https://artifacts.apis.io/smartcar/capabilities/smartcar-capability-edges.yml
  title: Smartcar Business Capability Map
  type: CapabilityMap
  url: capabilities/smartcar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartcar/agentic-access/smartcar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartcar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartcar/security/smartcar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartcar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartcar/security/smartcar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartcar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartcar/authentication/smartcar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartcar-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartcar
- group: start
  title: ''
  type: Portal
  url: https://smartcar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://smartcar.com/docs/api/
- group: company
  title: ''
  type: Website
  url: https://smartcar.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartcar
- group: commercial
  title: ''
  type: Pricing
  url: https://smartcar.com/pricing/
- group: docs
  href: https://artifacts.apis.io/smartcar/openapi/_original/smartcar-vehicles-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/smartcar-vehicles-openapi.yml
- group: design
  href: https://artifacts.apis.io/smartcar/rules/smartcar-rules.yml
  title: ''
  type: Spectral
  url: rules/smartcar-rules.yml
- group: docs
  href: https://artifacts.apis.io/smartcar/json-schema/smartcar-vehicle-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/smartcar-vehicle-schema.json
- group: docs
  href: https://artifacts.apis.io/smartcar/json-schema/smartcar-battery-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/smartcar-battery-schema.json
- group: design
  href: https://artifacts.apis.io/smartcar/json-structure/smartcar-vehicles-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/smartcar-vehicles-structure.json
- group: design
  href: https://artifacts.apis.io/smartcar/json-ld/smartcar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartcar-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartcar/vocabulary/smartcar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartcar-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/smartcar/compliance/smartcar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartcar-compliance.yml
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI or other machine‑readable contract was found despite public HTML documentation.
  evidence:
  - status: 200
    url: https://smartcar.com/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-16'
description: Smartcar is a connected vehicle platform that provides a standardized REST API for accessing vehicle data and sending commands to connected cars. The API enables developers to retrieve battery levels, odometer readings, location, lock/unlock doors, start/stop charging, and access vehicle attributes across multiple vehicle brands through a single integration. Smartcar supports OAuth 2.0 authorization and covers EVs and ICE vehicles from dozens of OEMs including Tesla, Ford, BMW, Honda, and more.
examples:
- key_count: 2
  name: Smartcar Get Battery Level Example
  slug: smartcar-get-battery-level-example
- key_count: 2
  name: Smartcar Get Vehicle Example
  slug: smartcar-get-vehicle-example
- key_count: 2
  name: Smartcar Lock Vehicle Example
  slug: smartcar-lock-vehicle-example
finops:
- has_sources: false
  method: generated
  name: Smartcar Finops
  primary_unit: request
  service_category: API
  slug: smartcar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartcar.png
json_schemas:
- name: Smartcar Battery
  property_count: 2
  slug: smartcar-battery
- name: ChargeLimit
  property_count: 1
  slug: smartcar-charge-limit
- name: ChargeStatus
  property_count: 2
  slug: smartcar-charge-status
- name: CommandResult
  property_count: 2
  slug: smartcar-command-result
- name: Connection
  property_count: 5
  slug: smartcar-connection
- name: DiagnosticCodes
  property_count: 1
  slug: smartcar-diagnostic-codes
- name: FuelTank
  property_count: 3
  slug: smartcar-fuel-tank
- name: Location
  property_count: 2
  slug: smartcar-location
- name: SecurityStatus
  property_count: 2
  slug: smartcar-security-status
- name: Signals
  property_count: 5
  slug: smartcar-signals
- name: Smartcar Vehicle
  property_count: 5
  slug: smartcar-vehicle
json_structures:
- name: Smartcar Vehicles Structure
  property_count: 0
  slug: smartcar-vehicles-structure
jsonld:
- class_count: 13
  name: Smartcar Context
  property_count: 11
  slug: smartcar-context
layout: provider
modified: '2026-10-06'
name: Smartcar
nav: Providers
network: true
overview: 'Smartcar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Charging API, Connections API, Navigation API, and 2 more. Tagged areas include Automotive, Connected Vehicles, IoT, Mobility, and Fleet Management.


  The Smartcar catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Smartcar''s developer surface includes changelog, sandbox, API reference, getting-started guide, engineering blog, authentication, developer portal, and 45 more developer resources.'
plans:
- name: Smartcar Plans Pricing
  plan_count: 3
  slug: smartcar-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Smartcar Rate Limits
  slug: smartcar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Smartcar — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: smartcar-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Smartcar API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 3
    warn: 4
  slug: smartcar-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.99
  coverage:
    artifact_dirs: 38
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 67.7
    developer_ergonomics: 69.2
    discoverability: 76.8
    operational_transparency: 50.0
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartcar/smartcar-2026-06-20T194039.png
security:
- kind: authentication
  name: Smartcar Authentication
  slug: smartcar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smartcar Domain Security
  slug: smartcar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Smartcar Vulnerability Disclosure
  slug: smartcar-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Smartcar Trust Center
  slug: smartcar-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: smartcar-security-manage
  slug: smartcar-security-manage
  url: https://artifacts.apis.io/smartcar/skills/smartcar-security-manage.md
- name: smartcar-start-or-stop-charging
  slug: smartcar-start-or-stop-charging
  url: https://artifacts.apis.io/smartcar/skills/smartcar-start-or-stop-charging.md
- name: smartcar-vehicle-data-fetch
  slug: smartcar-vehicle-data-fetch
  url: https://artifacts.apis.io/smartcar/skills/smartcar-vehicle-data-fetch.md
slug: smartcar
tags:
- Automotive
- Connected Vehicles
- IoT
- Mobility
- Fleet Management
- EV Management
- Telematics
- Electric Vehicles
website: https://smartcar.com/
---
