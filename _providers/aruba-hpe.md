---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.2
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: The HPE Aruba Networking Central REST API is the primary programmatic surface for the Aruba Central cloud network management platform. It exposes configuration, monitoring, AIOps, troubleshooting, App
  name: HPE Aruba Networking Central REST API
  slug: aruba-central-rest-api
- description: The Central Streaming API delivers real-time telemetry and event streams (location, presence, AppRF, audit, security, monitoring) over a long-lived connection. An official Python streaming client is p
  name: HPE Aruba Networking Central Streaming API
  slug: aruba-central-streaming-api
- description: 'Central Webhooks deliver alert and event notifications to external endpoints with HMAC-authenticated payloads. They are the integration path for ITSM, SIEM, SOAR, and operations tooling that needs to '
  name: HPE Aruba Networking Central Webhooks
  slug: aruba-central-webhooks
- description: 'The AOS-CX REST API runs on-box on every AOS-CX switch (CX 6000/8000/9000/10000 series) and exposes the full switch configuration and state surface — system, VRFs, VLANs, interfaces, LAGs, OSPF, BGP, '
  name: AOS-CX REST API
  slug: aos-cx-rest-api
- description: The ClearPass Policy Manager REST API exposes the network access control (NAC) surface of ClearPass — endpoints, devices, guests, onboarded users, sessions, policies, certificates, TACACS, and OnGuard
  name: HPE Aruba Networking ClearPass Policy Manager REST API
  slug: clearpass-rest-api
- description: The EdgeConnect Orchestrator API (formerly Silver Peak Orchestrator) manages EdgeConnect SD-WAN appliances, business intent overlays, tunnels, segments, application definitions, security policies, and
  name: HPE Aruba Networking EdgeConnect Orchestrator API
  slug: edgeconnect-orchestrator-api
- description: HPE Aruba Networking Fabric Composer (AFC) automates data-center fabric provisioning across AOS-CX leaf-spine, VSX, and EVPN-VXLAN deployments. The pyafc SDK and the hpeanfc-ansible-collection wrap it
  name: HPE Aruba Networking Fabric Composer API
  slug: fabric-composer-api
- description: The User Experience Insight (UXI, formerly Cape Networks) API exposes synthetic test results, sensor health, network and SaaS application performance scores, and incident data for UXI sensors deployed
  name: HPE Aruba Networking User Experience Insight API
  slug: uxi-cloud-api
- description: The HPE Aruba Networking SSE (Security Service Edge) API exposes the Axis Security / HPE SSE cloud-delivered ZTNA, SWG, and CASB surface for policy management, user/device enrollment, and event report
  name: HPE Aruba Networking SSE API
  slug: sse-api
- description: The Network Analytics Engine (NAE) is the on-box programmable telemetry and analytics framework that runs Python agents inside AOS-CX switches. The official nae-scripts repository contains analytics a
  name: AOS-CX Network Analytics Engine (NAE)
  slug: network-analytics-engine
artifact_total: 33
common:
- group: auth
  href: https://artifacts.apis.io/aruba-hpe/security/aruba-hpe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aruba-hpe-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.arubanetworks.com
- group: docs
  title: ''
  type: Documentation
  url: https://devhub.arubanetworks.com/
- group: docs
  title: HPE Aruba Networking Developer Hub
  type: Documentation
  url: https://developer.arubanetworks.com
- group: docs
  title: Aruba Central API Documentation
  type: Documentation
  url: https://devhub.arubanetworks.com/docs/aruba-central
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aruba
- group: build
  title: HPE Networking on GitHub (also aruba/)
  type: GitHubOrganization
  url: https://github.com/aruba
- group: start
  title: HPE Aruba Networking
  type: Portal
  url: https://www.hpe.com/us/en/aruba-networking.html
- group: start
  title: Hewlett Packard Enterprise
  type: Portal
  url: https://www.hpe.com
- group: operate
  title: Airheads Community
  type: Forums
  url: https://community.arubanetworks.com/
- group: operate
  title: Aruba Support
  type: Support
  url: https://www.arubanetworks.com/support-services/
- group: operate
  title: Aruba Support Portal
  type: Support
  url: https://asp.arubanetworks.com/
- group: design
  title: End of Life Policy
  type: Versioning
  url: https://www.arubanetworks.com/support-services/end-of-life/
- group: company
  title: Aruba Blog
  type: Blog
  url: https://www.arubanetworks.com/blog/
- group: docs
  title: Resource Library
  type: Documentation
  url: https://www.arubanetworks.com/resource/
- group: docs
  title: Security Bulletins
  type: Documentation
  url: https://www.arubanetworks.com/about-us/security-bulletins/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arubanetworks.com/legal/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arubanetworks.com/legal/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.arubanetworks.com/contact-us/
- group: docs
  title: About Aruba
  type: Documentation
  url: https://www.arubanetworks.com/company/about-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hpe-aruba-networking/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HPE_Networking
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HPENetworking
- group: build
  title: pycentral — Aruba Central Python SDK
  type: SDKs
  url: https://github.com/aruba/pycentral
- group: build
  title: pyaoscx — AOS-CX Python SDK
  type: SDKs
  url: https://github.com/aruba/pyaoscx
- group: build
  title: pyclearpass — ClearPass Python SDK
  type: SDKs
  url: https://github.com/aruba/pyclearpass
- group: build
  title: pyedgeconnect — EdgeConnect / Orchestrator Python SDK
  type: SDKs
  url: https://github.com/aruba/pyedgeconnect
- group: build
  title: pyafc — Fabric Composer Python SDK
  type: SDKs
  url: https://github.com/aruba/pyafc
- group: build
  title: pyhpeuxi — UXI Python SDK
  type: SDKs
  url: https://github.com/aruba/pyhpeuxi
- group: build
  title: pyhpesse — HPE SSE Python SDK
  type: SDKs
  url: https://github.com/aruba/pyhpesse
- group: build
  title: pyarubaimc — Aruba IMC Python SDK
  type: SDKs
  url: https://github.com/aruba/pyarubaimc
- group: build
  title: aoscxgo — AOS-CX Go SDK
  type: SDKs
  url: https://github.com/aruba/aoscxgo
- group: build
  title: aruba-central-ansible-collection
  type: Tools
  url: https://github.com/aruba/aruba-central-ansible-collection
- group: build
  title: aoscx-ansible-collection
  type: Tools
  url: https://github.com/aruba/aoscx-ansible-collection
- group: build
  title: aos-switch-ansible-collection
  type: Tools
  url: https://github.com/aruba/aos-switch-ansible-collection
- group: build
  title: hpeanfc-ansible-collection — Fabric Composer
  type: Tools
  url: https://github.com/aruba/hpeanfc-ansible-collection
- group: build
  title: terraform-provider-aoscx
  type: Tools
  url: https://github.com/aruba/terraform-provider-aoscx
- group: build
  title: central-python-workflows
  type: CodeExamples
  url: https://github.com/aruba/central-python-workflows
- group: build
  title: Central Automation Studio
  type: Tools
  url: https://github.com/aruba/central-automation-studio
- group: build
  title: AOS-CX Network Analytics Engine scripts
  type: CodeExamples
  url: https://github.com/aruba/nae-scripts
- group: docs
  title: AOS-CX YANG models
  type: Schema
  url: https://github.com/aruba/aoscx-yang
- group: build
  title: ClearPass Exchange integration snippets
  type: CodeExamples
  url: https://github.com/aruba/clearpass-exchange-snippets
- group: build
  title: clearpass-csv2api CLI
  type: Tools
  url: https://github.com/aruba/clearpass-csv2api
- group: build
  title: EdgeConnect performance monitoring scripts
  type: CodeExamples
  url: https://github.com/aruba/sdwan-edgeconnect-performance-monitoring
- group: build
  title: aoscx-ansible-workflows
  type: CodeExamples
  url: https://github.com/aruba/aoscx-ansible-workflows
- group: build
  title: aoscx-ansible-dcn-workflows — Data Center
  type: CodeExamples
  url: https://github.com/aruba/aoscx-ansible-dcn-workflows
- group: build
  title: central-integration-snippets
  type: CodeExamples
  url: https://github.com/aruba/central-integration-snippets
- group: build
  title: Central large public-venue monitoring dashboard
  type: CodeExamples
  url: https://github.com/aruba/central-large-public-venue-monitoring-dashboard
- group: build
  title: Aruba IoT Operations BLE example
  type: CodeExamples
  url: https://github.com/aruba/aruba-iotops-example-ble
- group: docs
  title: OpenLocate BLE beacon specification
  type: Documentation
  url: https://github.com/aruba/openlocate-ble-beacons
created: '2026-05-25T00:00:00.000Z'
description: HPE Aruba Networking is the networking business unit of Hewlett Packard Enterprise (NYSE HPE), born of Aruba Networks (founded 2002, acquired by HPE in 2015) and reinforced by the acquisitions of Silver Peak (SD-WAN, 2020), Axis Security (SSE, 2023), and Pensando (data processing units / smart switches, 2022). Its portfolio covers campus and branch Wi-Fi, AOS-CX and AOS-Switch data-center and campus switching, the Aruba Central cloud management plane, ClearPass network access control, EdgeConnect SD-WAN, the HPE Aruba Networking SSE cloud security service, the User Experience Insight synthetic-monitoring sensors, and the HPE Aruba Networking Fabric Composer data-center fabric controller. Aruba is one of the most API-first vendors in enterprise networking — its developer hub publishes REST, streaming, and webhook documentation; its GitHub org carries 50+ public repositories including Python SDKs (pycentral, pyaoscx, pyclearpass, pyedgeconnect, pyafc, pyhpeuxi, pyhpesse), a Go
  SDK (aoscxgo), Ansible collections, a Terraform provider, the Network Analytics Engine script library, and the YANG models that back AOS-CX.
features:
- Aruba Central — single-pane-of-glass cloud network management for AP, switch, gateway, and SD-WAN fleets
- AOS-CX — modern data-center / campus switch operating system with full on-box REST API and YANG models
- AOS-Switch — classic Aruba (HPE ProCurve lineage) switching with REST and CLI automation paths
- ClearPass Policy Manager — RADIUS / TACACS / 802.1X NAC with REST API and ClearPass Exchange ecosystem
- EdgeConnect SD-WAN (Silver Peak) — Orchestrator and on-box APIs with business intent overlays
- HPE Aruba Networking Fabric Composer — automated EVPN-VXLAN leaf-spine fabric provisioning
- User Experience Insight (UXI) — synthetic sensor monitoring for Wi-Fi, wired, and SaaS application health
- HPE Aruba Networking SSE — cloud SASE / ZTNA / SWG / CASB built on the Axis Security acquisition
- Network Analytics Engine (NAE) — on-box Python analytics agents inside AOS-CX
- Aruba IoT Operations — BLE/Zigbee/USB IoT gateway services on Aruba access points
- Aruba User Experience Insight, AirWave, and Aruba Sensor portfolio
- Aruba Central API Gateway with OAuth 2.0 and per-customer API tokens
- Webhooks with HMAC-signed delivery for Central alerts and events
- Streaming API for real-time monitoring, location, presence, and AppRF telemetry
- Official Python SDKs — pycentral, pyaoscx, pyclearpass, pyedgeconnect, pyafc, pyhpeuxi, pyhpesse, pyarubaimc
- Go SDK — aoscxgo
- Ansible — aruba-central, aoscx, aos-switch, and hpeanfc collections
- Terraform — terraform-provider-aoscx for declarative AOS-CX configuration
- Central Automation Studio — graphical front-end for chaining Central API workflows
- HPE Aruba Networking Developer Hub (devhub.arubanetworks.com) — public docs, code exchange, and tutorials
- Airheads Community — large active forum across networking, security, and automation
- Backed by Hewlett Packard Enterprise — public NYSE company, Fortune 500
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aruba-hpe.png
layout: provider
modified: '2026-05-25'
name: HPE Aruba Networking
nav: Providers
network: true
overview: 'HPE Aruba Networking is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Networking, Switching, Wi-Fi, SD-WAN, and NAC.


  HPE Aruba Networking''s developer surface includes developer portal, documentation, support, engineering blog, YouTube channel, tooling, code examples, and 43 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 22.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 41.9
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aruba-hpe/aruba-hpe-2026-06-20T172448.png
security:
- kind: domain-security
  name: HPE Aruba Networking Domain Security
  slug: aruba-hpe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aruba-hpe
tags:
- Networking
- Switching
- Wi-Fi
- SD-WAN
- NAC
- Network Access Control
- Cloud Networking
- AIOps
- Data Center
- Campus
- Branch
- Edge
- SSE
- SASE
- HPE
website: https://www.arubanetworks.com
---
