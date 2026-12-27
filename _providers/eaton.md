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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Eaton Agentic Access
  operation_count: 15
  slug: eaton-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- description: 'Subset of the Smart Breaker API surface scoped to Level-2 Green Motion EV charger devices (`hardwareType: ev-emcb`). Adds session-management, charge-control, and EV-specific telemetry on top of the sh'
  name: Eaton EV Smart Breaker Charger API
  slug: eaton-ev-smart-breaker-charger-api
- description: Healthcare-targeted subscription API that derives an "Activities of Daily Living" signal for residents of long-term care, assisted-living, and remote-care environments by applying proprietary ML/AI to
  name: Eaton Smart Ambient Monitoring API
  slug: eaton-smart-ambient-monitoring-api
- description: RESTful, HTTP-based API for utilities running Eaton Demand Response Management System (DRMS) programs. Exposes secure operations to interact with, schedule, and curtail Eaton Cellular and Wi-Fi load-c
  name: Brightlayer Demand Response Service API
  slug: brightlayer-demand-response-service-api
- description: Family of REST APIs that let partners and customers extend the monitoring capabilities of Eaton power infrastructure (UPS, PDU, transfer switches, breakers, meters) into their own applications via the
  name: Brightlayer Operations Insight APIs
  slug: brightlayer-operations-insight-apis
- description: RESTful API surface of Brightlayer 8.0 (on-premise platform) covering the unified Power, Distributed IT, DCIM, and EPMS product offerings. Documented in the "Brightlayer RESTful API User Guide, Releas
  name: Brightlayer RESTful API (On-Premise)
  slug: brightlayer-restful-api-on-premise
- baseURL: https://{hostname}/rest/mbdetnrs/2.0
  baseurl_source: declared
  description: RESTful API exposed by the Network Management Card (NMC) of Eaton's Rack PDU G4 (formerly Tripp Lite). Lets DCIM systems and IT operators provision outlets, query environmental sensors, schedule power
  name: Eaton Rack PDU G4 REST API
  slug: eaton-rack-pdu-g4-rest-api
- description: Critical Infrastructure Data (CI-Data) Open API listed on the Brightlayer Experience Hub from solution-partner WES. Provides a RESTful interface to Eaton's Electrical Power Monitoring System for real-
  name: CI-Data Open API (by WES)
  slug: ci-data-open-api-by-wes
- description: 'Eaton''s open-source design system and component library used to build Brightlayer applications. Ships themes, icons, progress icons, symbols, workflows, Storybook addons, and CLI templates for React, '
  name: Brightlayer UI (Design System)
  slug: brightlayer-ui-design-system
- description: JSON API on the Eaton easyE4 PLC / control relay that exposes I/O state, NET-IDs, markers, and configuration over HTTP for OT/IT integrations. Documented in the easyE4 JSON API user manual.
  name: Eaton easyE4 JSON API
  slug: eaton-easye4-json-api
- description: AI-powered digital energy twin co-developed with Autodesk that integrates Eaton's Brightlayer energy software with Autodesk Tandem to simulate, monitor, and optimize energy use, electrical system perf
  name: Brightlayer Digital Energy Twin (Autodesk)
  slug: brightlayer-digital-energy-twin-autodesk
- description: Eaton + NVIDIA reference architecture announced March 2026 for end-to-end AI-factory deployment on NVIDIA's Vera Rubin platform. Bundles supercapacitor-backed power, busbar power distribution, hot-ais
  name: Eaton Beam Rubin DSX Platform
  provenance: unpublished
  slug: eaton-beam-rubin-dsx-platform
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: OAuth2 token issuance and user/service-account authentication.
  name: Eaton Authorization API
  slug: eaton-authorization-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Per-device and batch device-control commands.
  name: Eaton Device Commands API
  slug: eaton-device-commands-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Smart breakers and EV chargers (emcb, ev-emcb).
  name: Eaton Devices API
  slug: eaton-devices-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Real-time and historical energy telemetry.
  name: Eaton Energy Data API
  slug: eaton-energy-data-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Operations supported only by Eaton EV Smart Breaker Chargers.
  name: Eaton EV Only API
  slug: eaton-ev-only-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Device events, alarms, and notifications.
  name: Eaton Events API
  slug: eaton-events-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Sites, buildings, and panels grouping devices.
  name: Eaton Locations API
  slug: eaton-locations-api
- baseURL: https://api.em.eaton.com
  baseurl_source: declared
  description: Tenant organizations that own devices and users.
  name: Eaton Organizations API
  slug: eaton-organizations-api
artifact_total: 61
collections:
- collection_type: open
  name: Eaton Smart Breaker Authorization API
  slug: open-eaton-authorization-api
- collection_type: open
  name: Eaton Smart Breaker Authorization Device Commands API
  slug: open-eaton-device-commands-api
- collection_type: open
  name: Eaton Smart Breaker Authorization Devices API
  slug: open-eaton-devices-api
- collection_type: open
  name: Eaton Smart Breaker Authorization Energy Data API
  slug: open-eaton-energy-data-api
- collection_type: open
  name: Eaton Smart Breaker Authorization EV Only API
  slug: open-eaton-ev-only-api
- collection_type: open
  name: Eaton Smart Breaker Authorization Events API
  slug: open-eaton-events-api
- collection_type: open
  name: Eaton Smart Breaker Authorization Locations API
  slug: open-eaton-locations-api
- collection_type: open
  name: Eaton Smart Breaker Authorization Organizations API
  slug: open-eaton-organizations-api
- collection_type: open
  name: Eaton Smart Breaker API
  slug: open-smart-breaker
common:
- group: agent
  href: https://artifacts.apis.io/eaton/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eaton/rules/smart-breaker-rules.yml
  title: ''
  type: Spectral
  url: rules/smart-breaker-rules.yml
- group: design
  href: https://artifacts.apis.io/eaton/rules/eaton-rules.yml
  title: ''
  type: Spectral
  url: rules/eaton-rules.yml
- group: design
  href: https://artifacts.apis.io/eaton/rules/eaton-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/eaton-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/eaton/data-model/eaton-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eaton-data-model.yml
- group: design
  href: https://artifacts.apis.io/eaton/errors/eaton-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eaton-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eaton/conformance/eaton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eaton-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eaton/well-known/eaton-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eaton-well-known.yml
- group: other
  href: https://artifacts.apis.io/eaton/hosts/eaton-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eaton-hosts.yml
- group: build
  href: https://artifacts.apis.io/eaton/integrations/eaton-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eaton-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eaton/vendors/eaton-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eaton-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.eaton.com/setup-navigation
- group: other
  href: https://artifacts.apis.io/eaton/capabilities/eaton-capability-edges.yml
  title: Eaton Business Capability Map
  type: CapabilityMap
  url: capabilities/eaton-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://eaton.com
- group: agent
  href: https://artifacts.apis.io/eaton/agentic-access/eaton-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eaton-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eaton/security/eaton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eaton-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eaton/authentication/eaton-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eaton-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.eaton.com/us/en-us/digital/brightlayer.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.eaton.com/get-started
- group: start
  title: ''
  type: DeveloperPortalAlt
  url: https://www.eaton.com/us/en-us/digital/for-developer-partners/developer_portal_get_started.html
- group: docs
  title: ''
  type: APISpecificationCatalog
  url: https://www.eaton.com/us/en-us/digital/for-developer-partners/API_Specification_Catalog.html
- group: other
  title: ''
  type: MarketplaceCatalog
  url: https://www.eaton.com/us/en-us/digital/brightlayer-experience-hub.html
- group: other
  title: ''
  type: Hub
  url: https://www.eaton.com/us/en-us/digital/brightlayer-experience-hub.html
- group: start
  title: ''
  type: Signup
  url: https://www.eaton.com/us/en-us/digital/for-developer-partners/developer_portal_get_started.html
- group: operate
  title: ''
  type: FAQ
  url: https://www.eaton.com/us/en-us/digital/for-developer-partners/developer_portal_FAQ.html
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://knowledgehub.eaton.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eaton.com/us/en-us/company/policies-and-statements/brightlayer-experience-hub-terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eaton.com/us/en-us/company/policies-and-statements/privacy-policy.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.eaton.com/us/en-us/company/policies-and-statements.html
- group: company
  title: ''
  type: Blog
  url: https://www.eaton.com/us/en-us/company/news-insights.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.eaton.com/us/en-us/company/news-insights/blog/brightlayer-8-0-release-whatsnew.html
- group: operate
  title: ''
  type: NewsReleases
  url: https://www.eaton.com/us/en-us/company/news-insights/news-releases.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eaton
- group: other
  title: ''
  type: X
  url: https://x.com/ETN_Electrical
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightlayer-ui
- group: operate
  title: ''
  type: Support
  url: https://www.eaton.com/us/en-us/support.html
- group: operate
  title: ''
  type: Contact
  url: https://www.eaton.com/us/en-us/company/contact-us.html
- group: other
  title: ''
  type: ProfessionalServices
  url: https://www.eaton.com/us/en-us/services.html
- group: other
  title: ''
  type: Branding
  url: https://www.eaton.com/us/en-us/company/about-us/our-brand.html
- group: commercial
  href: https://artifacts.apis.io/eaton/plans/eaton-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eaton-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eaton/rate-limits/eaton-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eaton-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eaton/finops/eaton-finops.yml
  title: ''
  type: FinOps
  url: finops/eaton-finops.yml
- group: design
  href: https://artifacts.apis.io/eaton/vocabulary/eaton-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eaton-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eaton/json-ld/eaton-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eaton-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.eaton.com/llms.txt
created: '2026-05-23'
description: 'Eaton Corporation plc (NYSE: ETN) is a global intelligent-power-management company with operations across electrical, aerospace, vehicle, and eMobility segments. Its digital surface centers on Brightlayer — a software portfolio for data centers, utilities, industrial, buildings, and mobility — together with a developer program that exposes REST APIs for smart breakers, EV chargers, ambient monitoring, demand response, PDUs, and Brightlayer Operations Insight. Eaton is a strategic partner to NVIDIA on the Beam Rubin DSX 800 VDC AI-factory platform and to Autodesk on the Brightlayer Digital Energy Twin.'
examples:
- key_count: 2
  name: Smart Breaker Energy Telemetry Example
  slug: smart-breaker-energy-telemetry-example
- key_count: 2
  name: Smart Breaker List Devices Example
  slug: smart-breaker-list-devices-example
- key_count: 2
  name: Smart Breaker List Sessions Example
  slug: smart-breaker-list-sessions-example
- key_count: 2
  name: Smart Breaker Oauth Token Example
  slug: smart-breaker-oauth-token-example
- key_count: 2
  name: Smart Breaker Send Command Example
  slug: smart-breaker-send-command-example
finops:
- has_sources: true
  method: generated
  name: Eaton Finops
  primary_unit: ''
  service_category: ''
  slug: eaton-finops
  template: true
image: https://www.eaton.com/etc.clientlibs/settings/wcm/designs/eaton/clientlibs/clientlib-base/resources/images/eaton-logo.svg
json_schemas:
- name: AccessToken
  property_count: 3
  slug: eaton-access-token
- name: BatchCommandReceipt
  property_count: 2
  slug: eaton-batch-command-receipt
- name: BatchDeviceCommand
  property_count: 2
  slug: eaton-batch-device-command
- name: ChargingSession
  property_count: 7
  slug: eaton-charging-session
- name: CommandReceipt
  property_count: 3
  slug: eaton-command-receipt
- name: DeviceCommand
  property_count: 2
  slug: eaton-device-command
- name: DeviceEvent
  property_count: 6
  slug: eaton-device-event
- name: Device
  property_count: 8
  slug: eaton-device
- name: DeviceState
  property_count: 4
  slug: eaton-device-state
- name: EnergyReading
  property_count: 6
  slug: eaton-energy-reading
- name: Location
  property_count: 5
  slug: eaton-location
- name: Organization
  property_count: 2
  slug: eaton-organization
- name: ChargingSession
  property_count: 7
  slug: smart-breaker-charging-session
- name: DeviceEvent
  property_count: 6
  slug: smart-breaker-device-event
- name: Device
  property_count: 8
  slug: smart-breaker-device
- name: EnergyReading
  property_count: 6
  slug: smart-breaker-energy-reading
json_structures:
- name: Smart Breaker Device Structure
  property_count: 0
  slug: smart-breaker-device-structure
jsonld:
- class_count: 40
  name: Eaton Context
  property_count: 3
  slug: eaton-context
layout: provider
modified: '2026-09-16'
name: Eaton
nav: Providers
network: true
overview: 'Eaton publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rack PDU G4 REST API, Authorization API, and Device Commands API. Tagged areas include Power Management, Electrical, Smart Breaker, EV Charging, and Demand Response.


  The Eaton catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Eaton''s developer surface includes getting-started guide, authentication, developer portal, signup flow, FAQ, engineering blog, release notes, and 38 more developer resources.'
plans:
- name: Eaton Plans Pricing
  plan_count: 9
  slug: eaton-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Eaton Rate Limits
  slug: eaton-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Eaton — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: eaton-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Eaton API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 3
  slug: eaton-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Eaton — smart breaker rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: smart-breaker-rules
scopes:
- name: Eaton Scopes
  scope_count: 0
  slug: eaton-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 13.2
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.22
  coverage:
    artifact_dirs: 36
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 12.6
    developer_ergonomics: 64.4
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 37.2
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
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eaton/eaton-2026-06-20T180408.png
security:
- kind: authentication
  name: Eaton Authentication
  slug: eaton-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Eaton Domain Security
  slug: eaton-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eaton
tags:
- Power Management
- Electrical
- Smart Breaker
- EV Charging
- Demand Response
- Data Center
- DCIM
- PDU
- UPS
- Utility
- Industrial
- Buildings
- Mobility
- AI Factory
- Energy
- IoT
- Sustainability
website: https://eaton.com
---
