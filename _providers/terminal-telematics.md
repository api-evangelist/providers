---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: bearer
    cli: half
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Terminal Agentic Access
  operation_count: 43
  slug: terminal-telematics-agentic-access
  summary_line: 43 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Applications API from Terminal — 1 operation(s) for applications.
  name: Terminal Applications API
  slug: terminal-telematics-applications-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Authentication API from Terminal — 1 operation(s) for authentication.
  name: Terminal Authentication API
  slug: terminal-telematics-authentication-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Connections API from Terminal — 3 operation(s) for connections.
  name: Terminal Connections API
  slug: terminal-telematics-connections-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Data Management API from Terminal — 7 operation(s) for data management.
  name: Terminal Data Management API
  slug: terminal-telematics-data-management-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Devices API from Terminal — 1 operation(s) for devices.
  name: Terminal Devices API
  slug: terminal-telematics-devices-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Drivers API from Terminal — 2 operation(s) for drivers.
  name: Terminal Drivers API
  slug: terminal-telematics-drivers-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Fault Codes API from Terminal — 1 operation(s) for fault codes.
  name: Terminal Fault Codes API
  slug: terminal-telematics-fault-codes-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Groups API from Terminal — 1 operation(s) for groups.
  name: Terminal Groups API
  slug: terminal-telematics-groups-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Hours of Service API from Terminal — 3 operation(s) for hours of service.
  name: Terminal Hours of Service API
  slug: terminal-telematics-hours-of-service-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The IFTA API from Terminal — 1 operation(s) for ifta.
  name: Terminal IFTA API
  slug: terminal-telematics-ifta-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Issues API from Terminal — 2 operation(s) for issues.
  name: Terminal Issues API
  slug: terminal-telematics-issues-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Link API from Terminal — 2 operation(s) for link.
  name: Terminal Link API
  slug: terminal-telematics-link-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Providers API from Terminal — 1 operation(s) for providers.
  name: Terminal Providers API
  slug: terminal-telematics-providers-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Safety API from Terminal — 3 operation(s) for safety.
  name: Terminal Safety API
  slug: terminal-telematics-safety-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Trailers API from Terminal — 2 operation(s) for trailers.
  name: Terminal Trailers API
  slug: terminal-telematics-trailers-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Trips API from Terminal — 1 operation(s) for trips.
  name: Terminal Trips API
  slug: terminal-telematics-trips-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Usage API from Terminal — 1 operation(s) for usage.
  name: Terminal Usage API
  slug: terminal-telematics-usage-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Vehicle Utilization API from Terminal — 1 operation(s) for vehicle utilization.
  name: Terminal Vehicle Utilization API
  slug: terminal-telematics-vehicle-utilization-api
- baseURL: https://api.withterminal.com/tsp/v1
  baseurl_source: declared
  description: The Vehicles API from Terminal — 5 operation(s) for vehicles.
  name: Terminal Vehicles API
  slug: terminal-telematics-vehicles-api
artifact_total: 36
asyncapis:
- description: ''
  name: Terminal Telematics Webhooks
  slug: terminal-telematics-webhooks
common:
- group: other
  href: https://artifacts.apis.io/terminal-telematics/capabilities/terminal-telematics-capability-edges.yml
  title: Terminal Business Capability Map
  type: CapabilityMap
  url: capabilities/terminal-telematics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/terminal-telematics/agentic-access/terminal-telematics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terminal-telematics-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/terminal-telematics/rate-limits/terminal-telematics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terminal-telematics-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/rules/terminal-telematics-rules.yml
  title: ''
  type: Spectral
  url: rules/terminal-telematics-rules.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/json-ld/terminal-telematics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/terminal-telematics-context.jsonld
- group: design
  href: https://artifacts.apis.io/terminal-telematics/vocabulary/terminal-telematics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/terminal-telematics-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/terminal-telematics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/asyncapi/terminal-telematics-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/terminal-telematics-webhooks.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/data-model/terminal-telematics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terminal-telematics-data-model.yml
- group: build
  href: https://artifacts.apis.io/terminal-telematics/cli/terminal-telematics-cli.yml
  title: ''
  type: CLI
  url: cli/terminal-telematics-cli.yml
- group: operate
  href: https://artifacts.apis.io/terminal-telematics/changelog/terminal-telematics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terminal-telematics-changelog.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/conventions/terminal-telematics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terminal-telematics-conventions.yml
- group: start
  href: https://artifacts.apis.io/terminal-telematics/sandbox/terminal-telematics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/terminal-telematics-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/terminal-telematics/authentication/terminal-telematics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terminal-telematics-authentication.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/errors/terminal-telematics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terminal-telematics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/terminal-telematics/conformance/terminal-telematics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terminal-telematics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/terminal-telematics/llms/terminal-telematics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terminal-telematics-llms.txt
- group: other
  href: https://artifacts.apis.io/terminal-telematics/a2a/terminal-telematics-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/terminal-telematics-a2a.yml
- group: agent
  href: https://artifacts.apis.io/terminal-telematics/well-known/terminal-telematics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terminal-telematics-well-known.yml
- group: other
  href: https://artifacts.apis.io/terminal-telematics/hosts/terminal-telematics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/terminal-telematics-hosts.yml
- group: other
  href: https://artifacts.apis.io/terminal-telematics/vendors/terminal-telematics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/terminal-telematics-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.withterminal.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.withterminal.com/changelog
- group: auth
  href: https://artifacts.apis.io/terminal-telematics/security/terminal-telematics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terminal-telematics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withterminal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withterminal.com/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withterminal.com/api-reference/environments
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withterminal.com/guides/getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withterminal.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withterminal.com/terms-of-service
created: '2026-11-15'
description: Terminal provides a telematics data infrastructure platform that connects commercial fleet products to over 290 telematics providers. It offers white‑label integration, data quality monitoring, and real‑time vehicle and transaction data for insurance, fleet management, fuel cards, and transportation management solutions. Backed by $20M Series A funding, Terminal serves insurers, fleet operators, and developers with a scalable API and extensive documentation.
image: https://cdn.prod.website-files.com/69942a8b5da0f84ba38c9a19/69948e1a9a2254e5cd02883b_38179b342e86a6a799affdb1bf534715_og-image.jpg
json_schemas:
- name: Fault Code Event
  property_count: 13
  slug: terminal-telematics-fault-code-event
- name: Full Connection
  property_count: 15
  slug: terminal-telematics-full-connection
- name: HOS Daily Log
  property_count: 10
  slug: terminal-telematics-hosdaily-log
- name: ProviderCredentials
  property_count: 0
  slug: terminal-telematics-provider-credentials
- name: Safety Event
  property_count: 15
  slug: terminal-telematics-safety-event
- name: Vehicle Stat Log
  property_count: 8
  slug: terminal-telematics-vehicle-stat-log
jsonld:
- class_count: 101
  name: Terminal Telematics Context
  property_count: 137
  slug: terminal-telematics-context
layout: provider
modified: '2026-11-15'
name: Terminal
nav: Providers
network: true
overview: 'Terminal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Applications API, Authentication API, Connections API, and 16 more. Tagged areas include Company, Telematics, Data, Fleet Management, and Insurance.


  The Terminal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Terminal''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 23 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 4
  name: Terminal Rate Limits
  slug: terminal-telematics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Terminal API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 13
  slug: terminal-telematics-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 16.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 77.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Terminal Authentication
  slug: terminal-telematics-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Terminal Domain Security
  slug: terminal-telematics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: terminal-telematics-create-and-delete-short-link
  slug: terminal-telematics-create-and-delete-short-link
  url: https://artifacts.apis.io/terminal-telematics/skills/terminal-telematics-create-and-delete-short-link.md
- name: terminal-telematics-issues-resolve
  slug: terminal-telematics-issues-resolve
  url: https://artifacts.apis.io/terminal-telematics/skills/terminal-telematics-issues-resolve.md
- name: terminal-telematics-manage-current-connection
  slug: terminal-telematics-manage-current-connection
  url: https://artifacts.apis.io/terminal-telematics/skills/terminal-telematics-manage-current-connection.md
- name: terminal-telematics-sync-data
  slug: terminal-telematics-sync-data
  url: https://artifacts.apis.io/terminal-telematics/skills/terminal-telematics-sync-data.md
slug: terminal-telematics
tags:
- Company
- Telematics
- Data
- Fleet Management
- Insurance
website: https://withterminal.com/
---
