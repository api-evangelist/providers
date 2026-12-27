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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Everactive Agentic Access
  operation_count: 50
  slug: everactive-agentic-access
  summary_line: 50 operations · 17 acting
api_count: 3
apis:
- baseURL: http://HOSTNAME/data/v1
  baseurl_source: declared
  description: Endpoints related to appliance configuration.
  name: Everactive Config API
  slug: everactive-config-api
- baseURL: https://api.data.everactive.com/ds/v1
  baseurl_source: declared
  description: Endpoints related to managing and viewing Evergateways.
  name: Everactive Evergateways API
  slug: everactive-evergateways-api
- baseURL: https://api.data.everactive.com/ds/v1
  baseurl_source: declared
  description: Endpoints related to managing and viewing data for Eversensors.
  name: Everactive Eversensors API
  slug: everactive-eversensors-api
- baseURL: http://HOSTNAME/data/v1
  baseurl_source: declared
  description: Endpoints related to fulltime waveform (FTWF) support.
  name: Everactive Fulltime Waveform API
  slug: everactive-fulltime-waveform-api
- baseURL: http://HOSTNAME/data/v1
  baseurl_source: declared
  description: Endpoints related to gateways.
  name: Everactive Gateways API
  slug: everactive-gateways-api
- baseURL: http://HOSTNAME/data/v1
  baseurl_source: declared
  description: Endpoints related to the health of the API.
  name: Everactive Health API
  slug: everactive-health-api
- baseURL: http://GatewayIP/v1
  baseurl_source: declared
  description: Gateway management endpoints
  name: Everactive Management API
  slug: everactive-management-api
- baseURL: https://api.data.everactive.com/ds/v1
  baseurl_source: declared
  description: Endpoints related to managing and viewing MQTT subscriptions.
  name: Everactive Mqtt API
  slug: everactive-mqtt-api
- baseURL: http://GatewayIP/v1
  baseurl_source: declared
  description: Gateway Network Configuration
  name: Everactive Network API
  slug: everactive-network-api
- baseURL: http://HOSTNAME/data/v1
  baseurl_source: declared
  description: Endpoints related to sensors.
  name: Everactive Sensors API
  slug: everactive-sensors-api
- baseURL: https://api.data.everactive.com/ds/v1
  baseurl_source: declared
  description: Endpoints related to managing and viewing HTTP Webhook subscriptions.
  name: Everactive Webhooks API
  slug: everactive-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Everactive Webhooks
  slug: everactive-webhooks
common:
- group: other
  href: https://artifacts.apis.io/everactive/capabilities/everactive-capability-edges.yml
  title: Everactive Business Capability Map
  type: CapabilityMap
  url: capabilities/everactive-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/everactive/vendors/everactive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everactive-vendors.yml
- group: agent
  href: https://artifacts.apis.io/everactive/agentic-access/everactive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everactive-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/everactive/rules/everactive-rules.yml
  title: ''
  type: Spectral
  url: rules/everactive-rules.yml
- group: design
  href: https://artifacts.apis.io/everactive/json-ld/everactive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everactive-context.jsonld
- group: design
  href: https://artifacts.apis.io/everactive/vocabulary/everactive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everactive-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everactive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everactive/asyncapi/everactive-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/everactive-webhooks.yml
- group: design
  href: https://artifacts.apis.io/everactive/data-model/everactive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everactive-data-model.yml
- group: auth
  href: https://artifacts.apis.io/everactive/authentication/everactive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everactive-authentication.yml
- group: design
  href: https://artifacts.apis.io/everactive/errors/everactive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everactive-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/everactive/llms/everactive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everactive-llms.txt
- group: other
  href: https://artifacts.apis.io/everactive/hosts/everactive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everactive-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://everactive.com/m/login
- group: other
  title: ''
  type: Leadership
  url: https://everactive.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://everactive.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.everactive.com/
- group: auth
  href: https://artifacts.apis.io/everactive/scopes/everactive-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everactive-scopes.yml
- group: auth
  href: https://artifacts.apis.io/everactive/security/everactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everactive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everactive.com/
created: '2026-12-01'
description: Everactive provides self‑powered IoT sensor solutions that harvest ambient energy to enable battery‑free, long‑life wireless devices. Their silicon chips integrate energy harvesting, processing, and low‑power wake‑up radios for Wi‑Fi, Bluetooth, sub‑GHz and emerging 5G IoT standards, allowing continuous data transmission without battery replacement. The company focuses on ambient‑IoT applications across industrial, environmental, and consumer markets, delivering scalable, maintenance‑free sensor networks.
image: https://img1.wsimg.com/isteam/ip/8bfed0a3-bc61-4b81-acb3-b35a1ca968d2/Everactive-Chip-on-Board-e1560534508412.png
jsonld:
- class_count: 69
  name: Everactive Context
  property_count: 143
  slug: everactive-context
layout: provider
modified: '2026-12-01'
name: Everactive
nav: Providers
network: true
overview: 'Everactive publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Config API, Evergateways API, Eversensors API, and 8 more. Tagged areas include Company, IoT, Sensors, Energy Harvesting, and Ambient Computing.


  The Everactive catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Everactive''s developer surface includes authentication, documentation, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Everactive API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 11
  slug: everactive-rules
scopes:
- name: Everactive Scopes
  scope_count: 7
  slug: everactive-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 13.2
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 17.4
    contract_quality: 77.1
    developer_ergonomics: 27.3
    discoverability: 80.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 36.4
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Everactive Authentication
  slug: everactive-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Everactive Domain Security
  slug: everactive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: everactive-configure-network
  slug: everactive-configure-network
  url: https://artifacts.apis.io/everactive/skills/everactive-configure-network.md
- name: everactive-get-sensors-readings
  slug: everactive-get-sensors-readings
  url: https://artifacts.apis.io/everactive/skills/everactive-get-sensors-readings.md
- name: everactive-manage-webhook
  slug: everactive-manage-webhook
  url: https://artifacts.apis.io/everactive/skills/everactive-manage-webhook.md
slug: everactive
tags:
- Company
- IoT
- Sensors
- Energy Harvesting
- Ambient Computing
website: https://everactive.com/
---
