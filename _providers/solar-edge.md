---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SolarEdge Agentic Access
  operation_count: 34
  slug: solar-edge-agentic-access
  summary_line: 34 operations
api_count: 2
apis:
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Account and sub-account management
  name: SolarEdge Accounts API
  slug: solar-edge-accounts-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Energy production measurements and time-frame energy
  name: SolarEdge Energy API
  slug: solar-edge-energy-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Environmental benefit metrics
  name: SolarEdge Environmental API
  slug: solar-edge-environmental-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Inverters, batteries, meters, sensors, and inventory
  name: SolarEdge Equipment API
  slug: solar-edge-equipment-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Power measurements and power flow
  name: SolarEdge Power API
  slug: solar-edge-power-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Site list and site-level data
  name: SolarEdge Sites API
  slug: solar-edge-sites-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Battery storage data
  name: SolarEdge Storage API
  slug: solar-edge-storage-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: API version information
  name: SolarEdge Version API
  slug: solar-edge-version-api
- baseURL: https://monitoringapi.solaredge.com
  baseurl_source: declared
  description: Account hierarchy.
  name: SolarEdge Account API
  slug: solar-edge-account-api
artifact_total: 55
collections:
- collection_type: open
  name: SolarEdge Monitoring Account API
  slug: open-solar-edge-account-api
- collection_type: open
  name: SolarEdge Monitoring Accounts API
  slug: open-solar-edge-accounts-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Energy API
  slug: open-solar-edge-energy-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Environmental API
  slug: open-solar-edge-environmental-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Equipment API
  slug: open-solar-edge-equipment-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Power API
  slug: open-solar-edge-power-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Sites API
  slug: open-solar-edge-sites-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Storage API
  slug: open-solar-edge-storage-api
- collection_type: open
  name: SolarEdge Monitoring Accounts Version API
  slug: open-solar-edge-version-api
common:
- group: agent
  href: https://artifacts.apis.io/solar-edge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/solar-edge/changelog/solar-edge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solar-edge-changelog.yml
- group: build
  href: https://artifacts.apis.io/solar-edge/packages/solar-edge-packages.yml
  title: ''
  type: SDKs
  url: packages/solar-edge-packages.yml
- group: build
  href: https://artifacts.apis.io/solar-edge/packages/solar-edge-packages.yml
  title: ''
  type: Packages
  url: packages/solar-edge-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.solaredge.com/docs/developer-platform/3dvsxljtyueo1-getting-started
- group: design
  href: https://artifacts.apis.io/solar-edge/rules/solar-edge-rules.yml
  title: ''
  type: Spectral
  url: rules/solar-edge-rules.yml
- group: design
  href: https://artifacts.apis.io/solar-edge/rules/solar-edge-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/solar-edge-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/solar-edge/json-ld/solar-edge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solar-edge-context.jsonld
- group: design
  href: https://artifacts.apis.io/solar-edge/vocabulary/solar-edge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solar-edge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/solar-edge/data-model/solar-edge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solar-edge-data-model.yml
- group: other
  href: https://artifacts.apis.io/solar-edge/hosts/solar-edge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solar-edge-hosts.yml
- group: build
  href: https://artifacts.apis.io/solar-edge/integrations/solar-edge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/solar-edge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/solar-edge/vendors/solar-edge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/solar-edge-vendors.yml
- group: other
  href: https://artifacts.apis.io/solar-edge/capabilities/solar-edge-capability-edges.yml
  title: SolarEdge Business Capability Map
  type: CapabilityMap
  url: capabilities/solar-edge-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/solar-edge/overlays/solar-edge-monitoring-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solar-edge-monitoring-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/solar-edge/agentic-access/solar-edge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solar-edge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solar-edge/security/solar-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solar-edge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solar-edge/authentication/solar-edge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solar-edge-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.solaredge.com
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge-center.solaredge.com/sites/kc/files/se_monitoring_api.pdf
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SolarEdgeTech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solaredge
- group: company
  title: ''
  type: Blog
  url: https://www.solaredge.com/us/solaredge-blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solaredge.com/us/commercial/developer
- group: other
  title: ''
  type: X
  url: https://x.com/SolarEdgePV
- group: commercial
  href: https://artifacts.apis.io/solar-edge/plans/solar-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solar-edge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solar-edge/rate-limits/solar-edge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solar-edge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solar-edge/finops/solar-edge-finops.yml
  title: ''
  type: FinOps
  url: finops/solar-edge-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.solaredge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.solaredge.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SolarEdge
- group: operate
  title: ''
  type: Support
  url: https://www.solaredge.com/us/service/support
- group: start
  title: ''
  type: SignUp
  url: https://monitoring.solaredge.com/solaredge-web/p/login
- group: start
  title: ''
  type: Login
  url: https://monitoring.solaredge.com/solaredge-web/p/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solaredge.com/us/legal/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solaredge.com/us/legal/privacy-policy
- group: design
  href: https://artifacts.apis.io/solar-edge/conventions/solar-edge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solar-edge-conventions.yml
- group: design
  href: https://artifacts.apis.io/solar-edge/errors/solar-edge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solar-edge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solar-edge/lifecycle/solar-edge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solar-edge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solar-edge/conformance/solar-edge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solar-edge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solar-edge/mcp/solar-edge-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/solar-edge-mcp.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec at https://monitoringapi.solaredge.com/openapi.json returns 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://monitoringapi.solaredge.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-13'
description: SolarEdge Technologies provides a cloud-based Monitoring API that enables web services and third-party applications to access real-time and historical solar production data stored on the SolarEdge monitoring server. The REST API delivers site energy measurements, power flow data, inverter technical telemetry, battery storage status, equipment inventory, and environmental benefit metrics for SolarEdge-connected systems. Authentication is handled via an API key generated through the SolarEdge monitoring portal, and all requests are made over HTTPS with responses returned in JSON format. The platform supports both site-level and account-level queries, with bulk call options allowing developers to retrieve data across multiple sites in a single request. SolarEdge serves residential, commercial, and utility-scale solar installations globally, making their API central to energy management integrations, home automation platforms, and fleet monitoring solutions.
examples:
- key_count: 1
  name: SolarEdge Energy Example
  slug: solar-edge-energy-example
- key_count: 1
  name: SolarEdge Env Benefits Example
  slug: solar-edge-env-benefits-example
- key_count: 1
  name: SolarEdge Power Flow Example
  slug: solar-edge-power-flow-example
- key_count: 1
  name: SolarEdge Site List Example
  slug: solar-edge-site-list-example
- key_count: 1
  name: SolarEdge Site Overview Example
  slug: solar-edge-site-overview-example
finops:
- has_sources: false
  method: generated
  name: SolarEdge Finops
  primary_unit: ''
  service_category: ''
  slug: solar-edge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solar-edge.png
json_schemas:
- name: AccountListResponse
  property_count: 1
  slug: solar-edge-account-list-response
- name: ApiVersionResponse
  property_count: 1
  slug: solar-edge-api-version-response
- name: ComponentsListResponse
  property_count: 1
  slug: solar-edge-components-list-response
- name: CurrentPowerFlowResponse
  property_count: 1
  slug: solar-edge-current-power-flow-response
- name: DataPeriodResponse
  property_count: 1
  slug: solar-edge-data-period-response
- name: EnergyDetailsResponse
  property_count: 1
  slug: solar-edge-energy-details-response
- name: EnergyResponse
  property_count: 1
  slug: solar-edge-energy-response
- name: SolarEdge Energy Measurement
  property_count: 1
  slug: solar-edge-energy
- name: EnvironmentalBenefitsResponse
  property_count: 1
  slug: solar-edge-environmental-benefits-response
- name: EquipmentChangeLogResponse
  property_count: 1
  slug: solar-edge-equipment-change-log-response
- name: InventoryResponse
  property_count: 1
  slug: solar-edge-inventory-response
- name: InverterTechnicalDataResponse
  property_count: 1
  slug: solar-edge-inverter-technical-data-response
- name: SolarEdge Inverter Telemetry
  property_count: 12
  slug: solar-edge-inverter
- name: MetersResponse
  property_count: 1
  slug: solar-edge-meters-response
- name: PowerDetailsResponse
  property_count: 1
  slug: solar-edge-power-details-response
- name: PowerResponse
  property_count: 1
  slug: solar-edge-power-response
- name: SensorListResponse
  property_count: 1
  slug: solar-edge-sensor-list-response
- name: SiteDetailsResponse
  property_count: 1
  slug: solar-edge-site-details-response
- name: SiteListResponse
  property_count: 1
  slug: solar-edge-site-list-response
- name: SiteOverviewResponse
  property_count: 1
  slug: solar-edge-site-overview-response
- name: SolarEdge Site
  property_count: 12
  slug: solar-edge-site
- name: StorageDataResponse
  property_count: 1
  slug: solar-edge-storage-data-response
- name: SupportedVersionsResponse
  property_count: 1
  slug: solar-edge-supported-versions-response
jsonld:
- class_count: 67
  name: Solar Edge Context
  property_count: 44
  slug: solar-edge-context
layout: provider
modified: '2026-08-08'
name: SolarEdge
nav: Providers
network: true
overview: 'SolarEdge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Energy API, Environmental API, and 6 more. Tagged areas include Solar, Energy, Monitoring, PV, and Inverters.


  The SolarEdge catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SolarEdge''s developer surface includes changelog, getting-started guide, authentication, documentation, engineering blog, pricing, API reference, and 34 more developer resources.'
plans:
- name: SolarEdge Plans Pricing
  plan_count: 1
  slug: solar-edge-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: SolarEdge Rate Limits
  slug: solar-edge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SolarEdge — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: solar-edge-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: SolarEdge API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 9
  slug: solar-edge-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 54.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.35
  coverage:
    artifact_dirs: 39
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 72.5
    developer_ergonomics: 69.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/solar-edge/solar-edge-2026-06-20T194200.png
security:
- kind: authentication
  name: SolarEdge Authentication
  slug: solar-edge-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SolarEdge Domain Security
  slug: solar-edge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: solar-edge
tags:
- Solar
- Energy
- Monitoring
- PV
- Inverters
- Renewable Energy
- IoT
- Clean Energy
website: https://www.solaredge.com
---
