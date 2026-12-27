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
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: steute Technologies Agentic Access
  operation_count: 27
  slug: steute-technologies-gmbh-and-co-kg-agentic-access
  summary_line: 27 operations · 18 acting
api_count: 1
apis:
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The Access Point API from steute Technologies GmbH & Co. KG — 6 operation(s) for access point.
  name: steute Technologies GmbH & Co. KG Access Point API
  slug: steute-technologies-gmbh-and-co-kg-access-point-api
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The Auth API from steute Technologies GmbH & Co. KG — 2 operation(s) for auth.
  name: steute Technologies GmbH & Co. KG Auth API
  slug: steute-technologies-gmbh-and-co-kg-auth-api
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The History API from steute Technologies GmbH & Co. KG — 3 operation(s) for history.
  name: steute Technologies GmbH & Co. KG History API
  slug: steute-technologies-gmbh-and-co-kg-history-api
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The Notification Config API from steute Technologies GmbH & Co. KG — 3 operation(s) for notification config.
  name: steute Technologies GmbH & Co. KG Notification Config API
  slug: steute-technologies-gmbh-and-co-kg-notification-config-api
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The Switch API from steute Technologies GmbH & Co. KG — 3 operation(s) for switch.
  name: steute Technologies GmbH & Co. KG Switch API
  slug: steute-technologies-gmbh-and-co-kg-switch-api
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The Switch Group API from steute Technologies GmbH & Co. KG — 3 operation(s) for switch group.
  name: steute Technologies GmbH & Co. KG Switch Group API
  slug: steute-technologies-gmbh-and-co-kg-switch-group-api
- baseURL: http://192.168.3.32/api/v2
  baseurl_source: declared
  description: The System Status API from steute Technologies GmbH & Co. KG — 1 operation(s) for system status.
  name: steute Technologies GmbH & Co. KG System Status API
  slug: steute-technologies-gmbh-and-co-kg-system-status-api
artifact_total: 22
asyncapis:
- description: The Sensor Bridge sends JSON data via HTTP POST to configured target URLs whenever a switch is actuated, a switch or actor sends a wake-up message, or expected wake-up messages are not received (wake-
  name: steute nexy Sensor Bridge HTTP(S) Notifications
  slug: steute-technologies-gmbh-and-co-kg-webhooks-asyncapi
collections:
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point API
  slug: open-steute-technologies-gmbh-and-co-kg-access-point-api
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point Auth API
  slug: open-steute-technologies-gmbh-and-co-kg-auth-api
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point History API
  slug: open-steute-technologies-gmbh-and-co-kg-history-api
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point Notification Config API
  slug: open-steute-technologies-gmbh-and-co-kg-notification-config-api
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point Switch API
  slug: open-steute-technologies-gmbh-and-co-kg-switch-api
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point Switch Group API
  slug: open-steute-technologies-gmbh-and-co-kg-switch-group-api
- collection_type: open
  name: Sensor Bridge API Version 2 Access Point System Status API
  slug: open-steute-technologies-gmbh-and-co-kg-system-status-api
common:
- group: other
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/capabilities/steute-technologies-gmbh-and-co-kg-capability-edges.yml
  title: steute Technologies GmbH & Co. KG Business Capability Map
  type: CapabilityMap
  url: capabilities/steute-technologies-gmbh-and-co-kg-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/overlays/steute-technologies-gmbh-and-co-kg-sensor-bridge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/steute-technologies-gmbh-and-co-kg-sensor-bridge-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/security/steute-technologies-gmbh-and-co-kg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steute-technologies-gmbh-and-co-kg-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/agentic-access/steute-technologies-gmbh-and-co-kg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steute-technologies-gmbh-and-co-kg-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.steute.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexy.net/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexy.net/docs/sensor-bridge/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexy.net/docs/getting-started/basic-system-setup
- group: auth
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/authentication/steute-technologies-gmbh-and-co-kg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steute-technologies-gmbh-and-co-kg-authentication.yml
- group: design
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/conventions/steute-technologies-gmbh-and-co-kg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/steute-technologies-gmbh-and-co-kg-conventions.yml
- group: design
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/errors/steute-technologies-gmbh-and-co-kg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/steute-technologies-gmbh-and-co-kg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/lifecycle/steute-technologies-gmbh-and-co-kg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/steute-technologies-gmbh-and-co-kg-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.nexy.net/docs/sensor-bridge/rest-api/
- group: operate
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/changelog/steute-technologies-gmbh-and-co-kg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/steute-technologies-gmbh-and-co-kg-changelog.yml
- group: design
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/conformance/steute-technologies-gmbh-and-co-kg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steute-technologies-gmbh-and-co-kg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/mcp/steute-technologies-gmbh-and-co-kg-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/steute-technologies-gmbh-and-co-kg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/llms/steute-technologies-gmbh-and-co-kg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steute-technologies-gmbh-and-co-kg-llms.txt
- group: design
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/data-model/steute-technologies-gmbh-and-co-kg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/steute-technologies-gmbh-and-co-kg-data-model.yml
- group: agent
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://www.steute.com/en/contact
- group: company
  title: ''
  type: Blog
  url: https://www.steute.com/en/news-media/press-releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.steute.com/en/data-privacy
- group: other
  title: ''
  type: Imprint
  url: https://www.steute.com/en/imprint
- group: other
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/privacy/steute-technologies-gmbh-and-co-kg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/steute-technologies-gmbh-and-co-kg-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/deprecation/steute-technologies-gmbh-and-co-kg-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/steute-technologies-gmbh-and-co-kg-deprecation-policy.yml
created: '2026-07-17'
description: 'steute Technologies GmbH & Co. KG is a German industrial technology company headquartered in Löhne that develops switchgear, sensors and controls under the tagline "Applied Intelligence", organized into three divisions: Meditec (certified user interfaces such as foot and hand controls for medical devices), Controltec (safe industrial automation with switches, sensors and wireless solutions) and Leantec (digital shop floor solutions). Its Leantec "nexy" IIoT wireless network, built on the sWave.NET radio protocol, connects hundreds of wireless switches and sensors to shop-floor IT through a Sensor Bridge gateway that exposes a JWT-secured REST API (OpenAPI 3.0), HTTP(S) push notifications, Modbus TCP and optional OPC UA and SAP modules for eKanban, AGV, Andon and material-flow integration. steute was surfaced as a portfolio company of Battery Ventures.'
image: https://www.steute.com/_assets/0fec2969a2bae73d42576ee80ea2af42/Icons/icon.png
layout: provider
modified: '2026-07-21'
name: steute Technologies
nav: Providers
network: true
overview: 'steute Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including GmbH & Co. KG Access Point API, GmbH & Co. KG Auth API, GmbH & Co. KG History API, and 4 more. Tagged areas include Company, Industrial, Manufacturing, Industrial IoT, and Wireless.


  The steute Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  steute Technologies'' developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 18 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: steute Technologies API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 5
  slug: steute-technologies-gmbh-and-co-kg-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.82
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 60.2
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/steute-technologies-gmbh-and-co-kg/steute-technologies-gmbh-and-co-kg-2026-09-02T160854.png
security:
- kind: authentication
  name: steute Technologies Authentication
  slug: steute-technologies-gmbh-and-co-kg-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: steute Technologies Domain Security
  slug: steute-technologies-gmbh-and-co-kg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Configure push notifications (webhooks) from the Sensor Bridge
  slug: steute-technologies-gmbh-and-co-kg-configure-webhooks
  url: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/skills/steute-technologies-gmbh-and-co-kg-configure-webhooks.md
- name: Manage nexy switch configuration groups
  slug: steute-technologies-gmbh-and-co-kg-manage-switch-groups
  url: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/skills/steute-technologies-gmbh-and-co-kg-manage-switch-groups.md
- name: Monitor a nexy wireless switch fleet
  slug: steute-technologies-gmbh-and-co-kg-monitor-switch-fleet
  url: https://artifacts.apis.io/steute-technologies-gmbh-and-co-kg/skills/steute-technologies-gmbh-and-co-kg-monitor-switch-fleet.md
slug: steute-technologies-gmbh-and-co-kg
tags:
- Company
- Industrial
- Manufacturing
- Industrial IoT
- Wireless
- Sensors
- Switches
- Intralogistics
- Automation
- Medical Devices
website: https://www.steute.com/
---
