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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 467
  human_in_the_loop: 12
  name: Cisco Meraki Agentic Access
  operation_count: 1023
  slug: cisco-meraki-agentic-access
  summary_line: 1023 operations · 467 acting · 12 human-in-the-loop
api_count: 6
apis:
- description: Webhooks API for receiving real-time alerts and events from Meraki networks, including device, network, and security events delivered to configured HTTPS endpoints.
  name: Meraki Webhooks
  slug: webhooks
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The administered API from Cisco Meraki — 4 operation(s) for administered.
  name: Cisco Meraki Administered API
  slug: cisco-meraki-administered-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The appliance API from Cisco Meraki — 102 operation(s) for appliance.
  name: Cisco Meraki Appliance API
  slug: cisco-meraki-appliance-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The camera API from Cisco Meraki — 29 operation(s) for camera.
  name: Cisco Meraki Camera API
  slug: cisco-meraki-camera-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The campusGateway API from Cisco Meraki — 13 operation(s) for campusgateway.
  name: Cisco Meraki Campus Gateway API
  slug: cisco-meraki-campusgateway-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The cellularGateway API from Cisco Meraki — 16 operation(s) for cellulargateway.
  name: Cisco Meraki Cellular Gateway API
  slug: cisco-meraki-cellulargateway-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The devices API from Cisco Meraki — 151 operation(s) for devices.
  name: Cisco Meraki Devices API
  slug: cisco-meraki-devices-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The insight API from Cisco Meraki — 4 operation(s) for insight.
  name: Cisco Meraki Insight API
  slug: cisco-meraki-insight-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The licensing API from Cisco Meraki — 8 operation(s) for licensing.
  name: Cisco Meraki Licensing API
  slug: cisco-meraki-licensing-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The networks API from Cisco Meraki — 89 operation(s) for networks.
  name: Cisco Meraki Networks API
  slug: cisco-meraki-networks-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The organizations API from Cisco Meraki — 170 operation(s) for organizations.
  name: Cisco Meraki Organizations API
  slug: cisco-meraki-organizations-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The sensor API from Cisco Meraki — 13 operation(s) for sensor.
  name: Cisco Meraki Sensor API
  slug: cisco-meraki-sensor-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The sm API from Cisco Meraki — 43 operation(s) for sm.
  name: Cisco Meraki Sm API
  slug: cisco-meraki-sm-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The spaces API from Cisco Meraki — 2 operation(s) for spaces.
  name: Cisco Meraki Spaces API
  slug: cisco-meraki-spaces-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The switch API from Cisco Meraki — 56 operation(s) for switch.
  name: Cisco Meraki Switch API
  slug: cisco-meraki-switch-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The wireless API from Cisco Meraki — 108 operation(s) for wireless.
  name: Cisco Meraki Wireless API
  slug: cisco-meraki-wireless-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The wirelessController API from Cisco Meraki — 15 operation(s) for wirelesscontroller.
  name: Cisco Meraki Wireless Controller API
  slug: cisco-meraki-wirelesscontroller-api
- baseURL: https://api.meraki.com/api/secureConnect/v1
  baseurl_source: declared
  description: The Deployments API from Cisco Meraki — 8 operation(s) for deployments.
  name: Cisco Meraki Deployments API
  slug: cisco-meraki-deployments-api
- baseURL: https://api.meraki.com/api/secureConnect/v1
  baseurl_source: declared
  description: The Firewall Applications API from Cisco Meraki — 1 operation(s) for firewall applications.
  name: Cisco Meraki Firewall Applications API
  slug: cisco-meraki-firewall-applications-api
- baseURL: https://api.meraki.com/api/secureConnect/v1
  baseurl_source: declared
  description: The Policies API from Cisco Meraki — 4 operation(s) for policies.
  name: Cisco Meraki Policies API
  slug: cisco-meraki-policies-api
- baseURL: https://api.meraki.com/api/secureConnect/v1
  baseurl_source: declared
  description: The Reports API from Cisco Meraki — 9 operation(s) for reports.
  name: Cisco Meraki Reports API
  slug: cisco-meraki-reports-api
artifact_total: 45
asyncapis:
- description: ''
  name: Cisco Meraki Webhooks
  slug: cisco-meraki-webhooks
collections:
- collection_type: open
  name: Cisco Meraki Dashboard API — administered
  slug: open-cisco-meraki-administered-api
- collection_type: open
  name: Cisco Meraki Dashboard API — appliance
  slug: open-cisco-meraki-appliance-api
- collection_type: open
  name: Cisco Meraki Dashboard API — camera
  slug: open-cisco-meraki-camera-api
- collection_type: open
  name: Cisco Meraki Dashboard API — campusGateway
  slug: open-cisco-meraki-campusgateway-api
- collection_type: open
  name: Cisco Meraki Dashboard API — cellularGateway
  slug: open-cisco-meraki-cellulargateway-api
- collection_type: open
  name: Cisco Meraki Dashboard API — devices
  slug: open-cisco-meraki-devices-api
- collection_type: open
  name: Cisco Meraki Dashboard API — insight
  slug: open-cisco-meraki-insight-api
- collection_type: open
  name: Cisco Meraki Dashboard API — licensing
  slug: open-cisco-meraki-licensing-api
- collection_type: open
  name: Cisco Meraki Dashboard API — networks
  slug: open-cisco-meraki-networks-api
- collection_type: open
  name: Cisco Meraki Dashboard API — organizations
  slug: open-cisco-meraki-organizations-api
- collection_type: open
  name: Cisco Meraki Dashboard API — sensor
  slug: open-cisco-meraki-sensor-api
- collection_type: open
  name: Cisco Meraki Dashboard API — sm
  slug: open-cisco-meraki-sm-api
- collection_type: open
  name: Cisco Meraki Dashboard API — spaces
  slug: open-cisco-meraki-spaces-api
- collection_type: open
  name: Cisco Meraki Dashboard API — switch
  slug: open-cisco-meraki-switch-api
- collection_type: open
  name: Cisco Meraki Dashboard API — wireless
  slug: open-cisco-meraki-wireless-api
- collection_type: open
  name: Cisco Meraki Dashboard API — wirelessController
  slug: open-cisco-meraki-wirelesscontroller-api
- collection_type: open
  name: Cisco Meraki Dashboard API
  slug: open-cisco-meraki
common:
- group: operate
  href: https://artifacts.apis.io/cisco-meraki/rate-limits/cisco-meraki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-meraki-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cisco-meraki/rules/cisco-meraki-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-meraki-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-meraki/vocabulary/cisco-meraki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-meraki-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-meraki/asyncapi/cisco-meraki-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-meraki-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/cisco-meraki/changelog/cisco-meraki-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-meraki-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-meraki/conventions/cisco-meraki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-meraki-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.cisco.com/meraki/whats-new/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meraki.net/
- group: design
  href: https://artifacts.apis.io/cisco-meraki/lifecycle/cisco-meraki-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-meraki-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cisco-meraki/errors/cisco-meraki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-meraki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-meraki/conformance/cisco-meraki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-meraki-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-meraki/well-known/cisco-meraki-documentation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-meraki-documentation-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-meraki/well-known/cisco-meraki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-meraki-well-known.yml
- group: other
  href: https://artifacts.apis.io/cisco-meraki/hosts/cisco-meraki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-meraki-hosts.yml
- group: build
  href: https://artifacts.apis.io/cisco-meraki/integrations/cisco-meraki-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cisco-meraki-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-meraki/vendors/cisco-meraki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-meraki-vendors.yml
- group: build
  href: https://artifacts.apis.io/cisco-meraki/packages/cisco-meraki-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-meraki-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-meraki/packages/cisco-meraki-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-meraki-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.meraki.com/Getting_Started_with_Meraki
- group: other
  href: https://artifacts.apis.io/cisco-meraki/capabilities/cisco-meraki-capability-edges.yml
  title: Cisco Meraki Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-meraki-capability-edges.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: agent
  href: https://artifacts.apis.io/cisco-meraki/agentic-access/cisco-meraki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-meraki-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-meraki/security/cisco-meraki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-meraki-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-meraki/authentication/cisco-meraki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-meraki-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cisco-meraki
- group: company
  title: ''
  type: Website
  url: https://meraki.cisco.com
- group: other
  title: ''
  type: Developer Hub
  url: https://developer.cisco.com/meraki/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.meraki.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meraki
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/meraki/openapi
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/meraki/dashboard-api-python
- group: operate
  title: ''
  type: Community
  url: https://community.meraki.com
- group: company
  title: ''
  type: Blog
  url: https://meraki.cisco.com/blog/feed/
created: '2026-05-11'
description: Cisco Meraki is a cloud-managed networking platform that provides wireless access points, switches, security appliances, cameras, sensors, and mobile device management from a single dashboard. The Meraki Dashboard API is a RESTful interface for programmatically managing and monitoring Meraki networks at scale, automating organization provisioning, device configuration, network operations, and analytics.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-meraki.png
layout: provider
modified: '2026-08-19'
name: Cisco Meraki
nav: Providers
network: true
overview: 'Cisco Meraki publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Administered API, Appliance API, Camera API, and 18 more. Tagged areas include Networking, Wireless, Switching, Security Appliances, and Cloud-Managed Networking.


  The Cisco Meraki catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cisco Meraki''s developer surface includes changelog, getting-started guide, authentication, documentation, engineering blog, and 28 more developer resources.'
plans:
- name: Cisco Meraki Plans Pricing
  plan_count: 0
  slug: cisco-meraki-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Cisco Meraki Rate Limits
  slug: cisco-meraki-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Cisco Meraki API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 9
  slug: cisco-meraki-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.76
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 45.3
    discoverability: 73.2
    operational_transparency: 85.7
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-meraki/cisco-meraki-2026-06-20T174358.png
security:
- kind: authentication
  name: Cisco Meraki Authentication
  slug: cisco-meraki-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cisco Meraki Domain Security
  slug: cisco-meraki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cisco-meraki
tags:
- Networking
- Wireless
- Switching
- Security Appliances
- Cloud-Managed Networking
- MDM
- Camera
- IoT
website: https://meraki.cisco.com
---
