---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: McAfee (Trellix) Agentic Access
  operation_count: 61
  slug: mcafee-agentic-access
  summary_line: 61 operations · 28 acting
api_count: 4
apis:
- description: Real-time threat intelligence sharing and reputation services API.
  name: McAfee Threat Intelligence Exchange (TIE) API
  slug: mcafee-tie-api
- description: Messaging fabric for real-time security data exchange and integration.
  name: McAfee Data Exchange Layer (DXL) API
  slug: mcafee-dxl-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage security alarms
  name: McAfee (Trellix) Alarms API
  slug: mcafee-alarms-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Session authentication and management
  name: McAfee (Trellix) Authentication API
  slug: mcafee-authentication-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage incident response cases
  name: McAfee (Trellix) Cases API
  slug: mcafee-cases-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Core server operations and authentication
  name: McAfee (Trellix) Core API
  slug: mcafee-core-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage event data sources
  name: McAfee (Trellix) Data Sources API
  slug: mcafee-data-sources-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: EDR detection events and alerts
  name: McAfee (Trellix) Detections API
  slug: mcafee-detections-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage ESM device hierarchy
  name: McAfee (Trellix) Devices API
  slug: mcafee-devices-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Query and retrieve security events
  name: McAfee (Trellix) Events API
  slug: mcafee-events-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Import and export configuration files
  name: McAfee (Trellix) File Operations API
  slug: mcafee-file-operations-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Threat investigation workflows and actions
  name: McAfee (Trellix) Investigations API
  slug: mcafee-investigations-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage URL and IP lists used in filtering
  name: McAfee (Trellix) Lists API
  slug: mcafee-lists-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Appliance health and traffic monitoring
  name: McAfee (Trellix) Monitoring API
  slug: mcafee-monitoring-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage and assign security policies
  name: McAfee (Trellix) Policies API
  slug: mcafee-policies-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage proxy and policy settings
  name: McAfee (Trellix) Policy Configuration API
  slug: mcafee-policy-configuration-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Execute ePO queries and retrieve results
  name: McAfee (Trellix) Queries API
  slug: mcafee-queries-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Real-time data collection from endpoints
  name: McAfee (Trellix) Real-Time Search API
  slug: mcafee-real-time-search-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage software repositories and packages
  name: McAfee (Trellix) Software API
  slug: mcafee-software-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage the ePO System Tree groups
  name: McAfee (Trellix) System Groups API
  slug: mcafee-system-groups-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage endpoints and systems registered in ePO
  name: McAfee (Trellix) Systems API
  slug: mcafee-systems-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage client tasks and server tasks
  name: McAfee (Trellix) Tasks API
  slug: mcafee-tasks-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Retrieve threat event data from managed endpoints
  name: McAfee (Trellix) Threat Events API
  slug: mcafee-threat-events-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Retrieve and manage detected threats
  name: McAfee (Trellix) Threats API
  slug: mcafee-threats-api
- baseURL: https://your-epo-server:8443/remote
  baseurl_source: declared
  description: Manage security watchlists
  name: McAfee (Trellix) Watchlists API
  slug: mcafee-watchlists-api
- baseURL: https://your-tie-server/api
  baseurl_source: declared
  description: Manage web security rule sets
  name: McAfee (Trellix) Rulesets API
  slug: mcafee-rulesets-api
artifact_total: 105
collections:
- collection_type: open
  name: McAfee ePO Alarms API
  slug: open-mcafee-alarms-api
- collection_type: open
  name: McAfee ePO Alarms Authentication API
  slug: open-mcafee-authentication-api
- collection_type: open
  name: McAfee ePO Alarms Cases API
  slug: open-mcafee-cases-api
- collection_type: open
  name: McAfee ePO Alarms Core API
  slug: open-mcafee-core-api
- collection_type: open
  name: McAfee ePO Alarms Data Sources API
  slug: open-mcafee-data-sources-api
- collection_type: open
  name: McAfee ePO Alarms Detections API
  slug: open-mcafee-detections-api
- collection_type: open
  name: McAfee ePO Alarms Devices API
  slug: open-mcafee-devices-api
- collection_type: open
  name: McAfee ePO API
  slug: open-mcafee-epo
- collection_type: open
  name: McAfee ESM API
  slug: open-mcafee-esm
- collection_type: open
  name: McAfee ePO Alarms Events API
  slug: open-mcafee-events-api
- collection_type: open
  name: McAfee ePO Alarms File Operations API
  slug: open-mcafee-file-operations-api
- collection_type: open
  name: McAfee ePO Alarms Investigations API
  slug: open-mcafee-investigations-api
- collection_type: open
  name: McAfee ePO Alarms Lists API
  slug: open-mcafee-lists-api
- collection_type: open
  name: McAfee ePO Alarms Monitoring API
  slug: open-mcafee-monitoring-api
- collection_type: open
  name: McAfee MVISION API
  slug: open-mcafee-mvision
- collection_type: open
  name: McAfee ePO Alarms Policies API
  slug: open-mcafee-policies-api
- collection_type: open
  name: McAfee ePO Alarms Policy Configuration API
  slug: open-mcafee-policy-configuration-api
- collection_type: open
  name: McAfee ePO Alarms Queries API
  slug: open-mcafee-queries-api
- collection_type: open
  name: McAfee ePO Alarms Real-Time Search API
  slug: open-mcafee-real-time-search-api
- collection_type: open
  name: McAfee ePO Alarms Rule Sets API
  slug: open-mcafee-rule-sets-api
- collection_type: open
  name: McAfee ePO Alarms Software API
  slug: open-mcafee-software-api
- collection_type: open
  name: McAfee ePO Alarms System Groups API
  slug: open-mcafee-system-groups-api
- collection_type: open
  name: McAfee ePO Alarms Systems API
  slug: open-mcafee-systems-api
- collection_type: open
  name: McAfee ePO Alarms Tasks API
  slug: open-mcafee-tasks-api
- collection_type: open
  name: McAfee ePO Alarms Threat Events API
  slug: open-mcafee-threat-events-api
- collection_type: open
  name: McAfee ePO Alarms Threats API
  slug: open-mcafee-threats-api
- collection_type: open
  name: McAfee ePO Alarms Watchlists API
  slug: open-mcafee-watchlists-api
- collection_type: open
  name: McAfee Web Gateway API
  slug: open-mcafee-web-gateway
common:
- group: commercial
  href: https://artifacts.apis.io/mcafee/plans/mcafee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcafee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mcafee/rate-limits/mcafee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mcafee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mcafee/finops/mcafee-finops.yml
  title: ''
  type: FinOps
  url: finops/mcafee-finops.yml
- group: other
  href: https://artifacts.apis.io/mcafee/capabilities/mcafee-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mcafee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mcafee/agentic-access/mcafee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcafee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mcafee/security/mcafee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcafee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mcafee/authentication/mcafee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcafee-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mcafee
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mcafee.com
- group: company
  title: ''
  type: Website
  url: https://www.trellix.com/
- group: operate
  title: ''
  type: Support
  url: https://www.trellix.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trellix.com/about/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trellix.com/about/legal/privacy/
- group: design
  href: https://artifacts.apis.io/mcafee/json-ld/mcafee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcafee-context.jsonld
- group: docs
  href: https://artifacts.apis.io/mcafee/json-schema/mcafee-threat-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mcafee-threat-event-schema.json
- group: docs
  href: https://artifacts.apis.io/mcafee/json-schema/mcafee-endpoint-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mcafee-endpoint-schema.json
created: '2024-01-20'
description: APIs for McAfee Enterprise security products and services. McAfee Enterprise rebranded as Trellix in 2022, but its on-premises and SaaS platforms (ePO, MVISION, ESM, Web Gateway, TIE, DXL) continue to expose REST APIs documented here for centralized security management, threat intelligence, EDR, messaging, and SIEM integration.
finops:
- has_sources: true
  method: generated
  name: McAfee (Trellix) Finops
  primary_unit: ''
  service_category: Cybersecurity Software
  slug: mcafee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mcafee.png
json_schemas:
- name: ApiCommand
  property_count: 3
  slug: mcafee-apicommand
- name: ApplianceStatus
  property_count: 6
  slug: mcafee-appliancestatus
- name: Case
  property_count: 8
  slug: mcafee-case
- name: ClientTask
  property_count: 5
  slug: mcafee-clienttask
- name: CommandResult
  property_count: 1
  slug: mcafee-commandresult
- name: DataSource
  property_count: 7
  slug: mcafee-datasource
- name: Detection
  property_count: 3
  slug: mcafee-detection
- name: DetectionListResponse
  property_count: 2
  slug: mcafee-detectionlistresponse
- name: DetectionResponse
  property_count: 1
  slug: mcafee-detectionresponse
- name: Device
  property_count: 3
  slug: mcafee-device
- name: DeviceListResponse
  property_count: 2
  slug: mcafee-devicelistresponse
- name: DeviceResponse
  property_count: 1
  slug: mcafee-deviceresponse
- name: McAfee Managed Endpoint
  property_count: 21
  slug: mcafee-endpoint
- name: EsmDevice
  property_count: 6
  slug: mcafee-esmdevice
- name: FilterList
  property_count: 4
  slug: mcafee-filterlist
- name: FilterListDetail
  property_count: 4
  slug: mcafee-filterlistdetail
- name: Investigation
  property_count: 3
  slug: mcafee-investigation
- name: InvestigationListResponse
  property_count: 2
  slug: mcafee-investigationlistresponse
- name: InvestigationResponse
  property_count: 1
  slug: mcafee-investigationresponse
- name: ListEntry
  property_count: 2
  slug: mcafee-listentry
- name: LoginResponse
  property_count: 4
  slug: mcafee-loginresponse
- name: PaginationMeta
  property_count: 3
  slug: mcafee-paginationmeta
- name: Policy
  property_count: 5
  slug: mcafee-policy
- name: RealTimeSearchResponse
  property_count: 1
  slug: mcafee-realtimesearchresponse
- name: RemediationActionResponse
  property_count: 1
  slug: mcafee-remediationactionresponse
- name: Rule
  property_count: 5
  slug: mcafee-rule
- name: RuleSet
  property_count: 4
  slug: mcafee-ruleset
- name: RuleSetDetail
  property_count: 4
  slug: mcafee-rulesetdetail
- name: SavedQuery
  property_count: 5
  slug: mcafee-savedquery
- name: ServerTask
  property_count: 5
  slug: mcafee-servertask
- name: SoftwarePackage
  property_count: 4
  slug: mcafee-softwarepackage
- name: System
  property_count: 12
  slug: mcafee-system
- name: SystemGroup
  property_count: 3
  slug: mcafee-systemgroup
- name: McAfee Threat Event
  property_count: 24
  slug: mcafee-threat-event
- name: Threat
  property_count: 3
  slug: mcafee-threat
- name: ThreatEvent
  property_count: 12
  slug: mcafee-threatevent
- name: ThreatListResponse
  property_count: 2
  slug: mcafee-threatlistresponse
- name: ThreatResponse
  property_count: 1
  slug: mcafee-threatresponse
- name: TokenResponse
  property_count: 4
  slug: mcafee-tokenresponse
- name: TrafficStatistics
  property_count: 6
  slug: mcafee-trafficstatistics
- name: TriggeredAlarm
  property_count: 10
  slug: mcafee-triggeredalarm
- name: Watchlist
  property_count: 5
  slug: mcafee-watchlist
json_structures:
- name: McAfee (Trellix) Structure
  property_count: 0
  slug: mcafee-structure
jsonld:
- class_count: 0
  name: Mcafee Context
  property_count: 10
  slug: mcafee-context
layout: provider
modified: '2026-05-19'
name: McAfee (Trellix)
nav: Providers
network: true
overview: 'McAfee (Trellix) publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Alarms API, Authentication API, Cases API, and 23 more. Tagged areas include Antivirus, Cybersecurity, Endpoint Security, Security, and Threat Intelligence.


  The McAfee (Trellix) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  McAfee (Trellix)''s developer surface includes authentication, support, and 14 more developer resources.'
plans:
- name: McAfee (Trellix) Plans Pricing
  plan_count: 1
  slug: mcafee-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: McAfee (Trellix) Rate Limits
  slug: mcafee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: McAfee (Trellix) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mcafee-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 60.8
    developer_ergonomics: 38.1
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcafee/mcafee-2026-06-20T185056.png
security:
- kind: authentication
  name: McAfee (Trellix) Authentication
  slug: mcafee-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: McAfee (Trellix) Domain Security
  slug: mcafee-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mcafee
tags:
- Antivirus
- Cybersecurity
- Endpoint Security
- Security
- Threat Intelligence
website: https://www.trellix.com/
---
