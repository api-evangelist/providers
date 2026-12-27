---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: ADT Agentic Access
  operation_count: 18
  slug: adt-agentic-access
  summary_line: 18 operations · 5 acting · 1 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.adt.com/v1
  baseurl_source: declared
  description: Manage access codes and user permissions
  name: ADT Access Codes API
  slug: adt-access-codes-api
- baseURL: https://api.adt.com/business/v1
  baseurl_source: contract
  description: Manage access control panels, credentials, and schedules
  name: ADT Access Control API
  slug: adt-access-control-api
- baseURL: https://api.adt.com/v1
  baseurl_source: declared
  description: Manage automation rules and smart home scenes
  name: ADT Automation API
  slug: adt-automation-api
- baseURL: https://api.adt.com/v1
  baseurl_source: declared
  description: Manage sensors, cameras, and smart home devices
  name: ADT Devices API
  slug: adt-devices-api
- baseURL: https://api.adt.com/v1
  baseurl_source: declared
  description: Retrieve security events and alarm history
  name: ADT Events API
  slug: adt-events-api
- baseURL: https://api.adt.com/business/v1
  baseurl_source: contract
  description: Generate security and compliance reports
  name: ADT Reports API
  slug: adt-reports-api
- baseURL: https://api.adt.com/v1
  baseurl_source: declared
  description: Manage security systems and arming states
  name: ADT Security Systems API
  slug: adt-security-systems-api
- baseURL: https://api.adt.com/business/v1
  baseurl_source: contract
  description: Manage business site security systems
  name: ADT Sites API
  slug: adt-sites-api
- baseURL: https://api.adt.com/business/v1
  baseurl_source: contract
  description: Manage security system users and permissions
  name: ADT Users API
  slug: adt-users-api
- baseURL: https://api.adt.com/v1
  baseurl_source: declared
  description: Manage camera recordings and live video
  name: ADT Video API
  slug: adt-video-api
artifact_total: 131
collections:
- collection_type: open
  name: ADT Business Access Codes API
  slug: open-adt-access-codes-api
- collection_type: open
  name: ADT Business Access Codes Access Control API
  slug: open-adt-access-control-api
- collection_type: open
  name: ADT Business Access Codes Automation API
  slug: open-adt-automation-api
- collection_type: open
  name: ADT Business API
  slug: open-adt-business-api
- collection_type: open
  name: ADT Business Access Codes Devices API
  slug: open-adt-devices-api
- collection_type: open
  name: ADT Business Access Codes Events API
  slug: open-adt-events-api
- collection_type: open
  name: ADT+ Platform API
  slug: open-adt-platform-api
- collection_type: open
  name: ADT Business Access Codes Reports API
  slug: open-adt-reports-api
- collection_type: open
  name: ADT Business Access Codes Security Systems API
  slug: open-adt-security-systems-api
- collection_type: open
  name: ADT Business Access Codes Sites API
  slug: open-adt-sites-api
- collection_type: open
  name: ADT Business Access Codes Users API
  slug: open-adt-users-api
- collection_type: open
  name: ADT Business Access Codes Video API
  slug: open-adt-video-api
common:
- group: design
  href: https://artifacts.apis.io/adt/rules/adt-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adt-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adt/rules/adt-rules.yml
  title: ''
  type: Spectral
  url: rules/adt-rules.yml
- group: design
  href: https://artifacts.apis.io/adt/rules/adt-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adt-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adt/json-ld/adt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adt-context.jsonld
- group: design
  href: https://artifacts.apis.io/adt/vocabulary/adt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adt/data-model/adt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adt-data-model.yml
- group: operate
  href: https://artifacts.apis.io/adt/lifecycle/adt-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adt/errors/adt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adt-problem-types.yml
- group: other
  href: https://artifacts.apis.io/adt/hosts/adt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adt-hosts.yml
- group: other
  href: https://artifacts.apis.io/adt/vendors/adt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adt-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.adt.com/article/adt-business-getting-started
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/adt/overview
- group: commercial
  href: https://artifacts.apis.io/adt/plans/adt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adt/rate-limits/adt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adt/finops/adt-finops.yml
  title: ''
  type: FinOps
  url: finops/adt-finops.yml
- group: agent
  href: https://artifacts.apis.io/adt/agentic-access/adt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adt/security/adt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adt/authentication/adt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adt/scopes/adt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adt-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adt
- group: company
  title: ''
  type: Website
  url: https://www.adt.com
- group: start
  title: ''
  type: Portal
  url: https://www.adt.com/smart-home
- group: operate
  title: ''
  type: Support
  url: https://www.adt.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.adt.com/about-adt/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adt.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adt.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.adt.com/login
- group: start
  title: ''
  type: Signup
  url: https://www.adt.com/get-a-quote
- group: build
  title: ''
  type: Integrations
  url: https://www.adt.com/apps
- group: agent
  href: https://artifacts.apis.io/adt/well-known/adt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adt-well-known.yml
- group: design
  href: https://artifacts.apis.io/adt/conformance/adt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adt-conformance.yml
- group: design
  href: https://artifacts.apis.io/adt/lifecycle/adt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adt/conventions/adt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adt-conventions.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.adt.com/
created: '2024-01-01'
description: ADT is a provider of monitored security, interactive home and business automation, and related monitoring services for residential and small business customers across the United States and Canada. ADT offers smart home security systems, professional monitoring, video surveillance, access control, and automation integrations with Google Nest, Amazon Alexa, and Z-Wave smart home devices through the ADT+ platform.
examples:
- key_count: 6
  name: Business Api Credential Example
  slug: business-api-credential-example
- key_count: 3
  name: Business Api Credential Input Example
  slug: business-api-credential-input-example
- key_count: 1
  name: Business Api Credential List Example
  slug: business-api-credential-list-example
- key_count: 4
  name: Business Api Event Report Example
  slug: business-api-event-report-example
- key_count: 5
  name: Business Api Site Example
  slug: business-api-site-example
- key_count: 2
  name: Business Api Site List Example
  slug: business-api-site-list-example
- key_count: 4
  name: Business Api User Example
  slug: business-api-user-example
- key_count: 1
  name: Business Api User List Example
  slug: business-api-user-list-example
- key_count: 5
  name: Platform Api Access Code Example
  slug: platform-api-access-code-example
- key_count: 4
  name: Platform Api Access Code Input Example
  slug: platform-api-access-code-input-example
- key_count: 1
  name: Platform Api Access Code List Example
  slug: platform-api-access-code-list-example
- key_count: 2
  name: Platform Api Arm Request Example
  slug: platform-api-arm-request-example
- key_count: 5
  name: Platform Api Automation Example
  slug: platform-api-automation-example
- key_count: 1
  name: Platform Api Automation List Example
  slug: platform-api-automation-list-example
- key_count: 6
  name: Platform Api Device Example
  slug: platform-api-device-example
- key_count: 1
  name: Platform Api Device List Example
  slug: platform-api-device-list-example
- key_count: 1
  name: Platform Api Disarm Request Example
  slug: platform-api-disarm-request-example
- key_count: 6
  name: Platform Api Event Example
  slug: platform-api-event-example
- key_count: 2
  name: Platform Api Event List Example
  slug: platform-api-event-list-example
- key_count: 6
  name: Platform Api System Example
  slug: platform-api-system-example
- key_count: 1
  name: Platform Api System List Example
  slug: platform-api-system-list-example
- key_count: 3
  name: Platform Api System Status Response Example
  slug: platform-api-system-status-response-example
- key_count: 6
  name: Platform Api Video Clip Example
  slug: platform-api-video-clip-example
- key_count: 1
  name: Platform Api Video Clip List Example
  slug: platform-api-video-clip-list-example
features:
- description: 24/7 professional monitoring center that responds to alarms, contacts emergency services, and alerts homeowners.
  name: Professional Security Monitoring
- description: Programmatic control of lights, locks, thermostats, and smart plugs integrated with the ADT+ security platform.
  name: Smart Home Automation
- description: Access and retrieve recorded video clips from indoor, outdoor, and doorbell cameras via API.
  name: Video Surveillance and Clips
- description: Remotely arm and disarm security systems and zones through authenticated API calls.
  name: Remote Arm and Disarm
- description: Real-time status monitoring of door sensors, motion detectors, smoke detectors, and flood sensors.
  name: Sensor and Device Status
- description: Manage smart locks, access codes, and entry permissions for residential and commercial properties.
  name: Access Control Management
- description: Receive real-time webhook notifications for alarm events, zone violations, and system status changes.
  name: Alarm Event Notifications
- description: Manage multiple properties and security systems from a single API integration for commercial customers.
  name: Multi-Site Management
finops:
- has_sources: true
  method: generated
  name: ADT Finops
  primary_unit: ''
  service_category: Security and Monitoring
  slug: adt-finops
  template: false
image: /assets/icons/adt.png
integrations:
- description: Integration with Google Nest thermostats, cameras, and smart displays through ADT+ with Google partnership.
  name: Google Nest
- description: Voice control of ADT security system including arm, disarm, and status queries via Amazon Alexa.
  name: Amazon Alexa
- description: Voice control and smart home automation via Google Assistant and Nest Hub displays.
  name: Google Assistant
- description: Z-Wave wireless protocol support for smart locks, lights, thermostats, and other smart home devices.
  name: Z-Wave
- description: HomeKit-compatible devices that integrate with ADT security ecosystem.
  name: Apple HomeKit
- description: Integration with Ring video doorbells and cameras as complementary security devices.
  name: Ring
- description: Smart lighting control integration with Lutron Caseta and RadioRA systems.
  name: Lutron
json_schemas:
- name: CredentialInput
  property_count: 3
  slug: business-api-credential-input
- name: CredentialList
  property_count: 1
  slug: business-api-credential-list
- name: Credential
  property_count: 6
  slug: business-api-credential
- name: EventReport
  property_count: 4
  slug: business-api-event-report
- name: SiteList
  property_count: 2
  slug: business-api-site-list
- name: Site
  property_count: 5
  slug: business-api-site
- name: UserList
  property_count: 1
  slug: business-api-user-list
- name: User
  property_count: 4
  slug: business-api-user
- name: AccessCodeInput
  property_count: 4
  slug: platform-api-access-code-input
- name: AccessCodeList
  property_count: 1
  slug: platform-api-access-code-list
- name: AccessCode
  property_count: 5
  slug: platform-api-access-code
- name: ArmRequest
  property_count: 2
  slug: platform-api-arm-request
- name: AutomationList
  property_count: 1
  slug: platform-api-automation-list
- name: Automation
  property_count: 5
  slug: platform-api-automation
- name: DeviceList
  property_count: 1
  slug: platform-api-device-list
- name: Device
  property_count: 7
  slug: platform-api-device
- name: DisarmRequest
  property_count: 1
  slug: platform-api-disarm-request
- name: EventList
  property_count: 2
  slug: platform-api-event-list
- name: Event
  property_count: 6
  slug: platform-api-event
- name: SystemList
  property_count: 1
  slug: platform-api-system-list
- name: System
  property_count: 6
  slug: platform-api-system
- name: SystemStatusResponse
  property_count: 3
  slug: platform-api-system-status-response
- name: VideoClipList
  property_count: 1
  slug: platform-api-video-clip-list
- name: VideoClip
  property_count: 7
  slug: platform-api-video-clip
json_structures:
- name: Business Api Credential Input Structure
  property_count: 3
  slug: business-api-credential-input-structure
- name: Business Api Credential List Structure
  property_count: 1
  slug: business-api-credential-list-structure
- name: Business Api Credential Structure
  property_count: 6
  slug: business-api-credential-structure
- name: Business Api Event Report Structure
  property_count: 4
  slug: business-api-event-report-structure
- name: Business Api Site List Structure
  property_count: 2
  slug: business-api-site-list-structure
- name: Business Api Site Structure
  property_count: 5
  slug: business-api-site-structure
- name: Business Api User List Structure
  property_count: 1
  slug: business-api-user-list-structure
- name: Business Api User Structure
  property_count: 4
  slug: business-api-user-structure
- name: Platform Api Access Code Input Structure
  property_count: 4
  slug: platform-api-access-code-input-structure
- name: Platform Api Access Code List Structure
  property_count: 1
  slug: platform-api-access-code-list-structure
- name: Platform Api Access Code Structure
  property_count: 5
  slug: platform-api-access-code-structure
- name: Platform Api Arm Request Structure
  property_count: 2
  slug: platform-api-arm-request-structure
- name: Platform Api Automation List Structure
  property_count: 1
  slug: platform-api-automation-list-structure
- name: Platform Api Automation Structure
  property_count: 5
  slug: platform-api-automation-structure
- name: Platform Api Device List Structure
  property_count: 1
  slug: platform-api-device-list-structure
- name: Platform Api Device Structure
  property_count: 7
  slug: platform-api-device-structure
- name: Platform Api Disarm Request Structure
  property_count: 1
  slug: platform-api-disarm-request-structure
- name: Platform Api Event List Structure
  property_count: 2
  slug: platform-api-event-list-structure
- name: Platform Api Event Structure
  property_count: 6
  slug: platform-api-event-structure
- name: Platform Api System List Structure
  property_count: 1
  slug: platform-api-system-list-structure
- name: Platform Api System Status Response Structure
  property_count: 3
  slug: platform-api-system-status-response-structure
- name: Platform Api System Structure
  property_count: 6
  slug: platform-api-system-structure
- name: Platform Api Video Clip List Structure
  property_count: 1
  slug: platform-api-video-clip-list-structure
- name: Platform Api Video Clip Structure
  property_count: 7
  slug: platform-api-video-clip-structure
jsonld:
- class_count: 11
  name: Adt Business Api Context
  property_count: 17
  slug: adt-business-api-context
- class_count: 25
  name: Adt Context
  property_count: 47
  slug: adt-context
- class_count: 19
  name: Adt Platform Api Context
  property_count: 31
  slug: adt-platform-api-context
layout: provider
modified: '2026-08-30'
name: ADT
nav: Providers
network: true
overview: 'ADT is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Access Codes API, Access Control API, Automation API, and 7 more. Tagged areas include Access Control, Automation, Home Security, IoT, and Monitoring.


  The ADT catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  ADT''s developer surface includes getting-started guide, authentication, developer portal, support, engineering blog, signup flow, and 29 more developer resources.'
plans:
- name: ADT Plans Pricing
  plan_count: 0
  slug: adt-plans-pricing
press:
- date: ''
  title: 'The shift from ''smart'' to ''intelligent'': How ADT Is redefining ...'
  url: https://newsroom.adt.com/innovations/the-shift-from-smart-to-intelligent-how-adt-is-redefining-the-future-of-home-security
- date: ''
  title: ADT Invests in Percepta Labs, “Ethical AI” Security ...
  url: https://newsroom.adt.com/adt-commercial/adt-invests-percepta-labs-ethical-ai-security-technology-startup
- date: ''
  title: AI Enhances Safety with ADT's Origin Acquisition
  url: https://www.linkedin.com/posts/darrin-reilly-b0022b7_adt-acquires-origin-ai-to-power-ai-sensing-activity-7432567635315343360-5LtZ
- date: ''
  title: ADT Buys Origin AI – Security Providers are Becoming ...
  url: https://www.parksassociates.com/blogs/home-systems-and-controls/adt-buys-origin-ai-security-providers-are-becoming-whole-home-intelligence-platforms
- date: ''
  title: How ADT embraces AI to make every second count.
  url: https://sierra.ai/customers/adt
random_paper: 33
rate_limits:
- limit_count: 0
  name: ADT Rate Limits
  slug: adt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ADT — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: adt-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: ADT API Rules
  rule_count: 76
  severity_counts:
    error: 73
    hint: 0
    info: 1
    warn: 2
  slug: adt-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ADT API Rules
  rule_count: 37
  severity_counts:
    error: 16
    hint: 0
    info: 6
    warn: 15
  slug: adt-spectral-rules
scopes:
- name: ADT Scopes
  scope_count: 36
  slug: adt-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.17
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 45.5
    contract_quality: 29.5
    developer_ergonomics: 51.7
    discoverability: 71.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adt/adt-2026-06-20T165203.png
security:
- kind: authentication
  name: ADT Authentication
  slug: adt-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: ADT Domain Security
  slug: adt-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: adt-access-control-manage-credentials
  slug: adt-access-control-manage-credentials
  url: https://artifacts.apis.io/adt/skills/adt-access-control-manage-credentials.md
- name: adt-arm-security-system
  slug: adt-arm-security-system
  url: https://artifacts.apis.io/adt/skills/adt-arm-security-system.md
- name: adt-manage-access-codes
  slug: adt-manage-access-codes
  url: https://artifacts.apis.io/adt/skills/adt-manage-access-codes.md
slug: adt
tags:
- Access Control
- Automation
- Home Security
- IoT
- Monitoring
- Security
- Smart Home
- Fortune 1000
use_cases:
- description: Integrate ADT security with third-party home automation platforms like Google Home, Amazon Alexa, and Apple HomeKit.
  name: Home Automation Integration
- description: Manage access codes and security schedules for rental properties, vacation homes, and commercial buildings.
  name: Property Management
- description: Share security monitoring data with insurance providers for smart home insurance discount programs.
  name: Insurance Integration
- description: Trigger automated emergency responses, notifications, and camera recordings when alarms are triggered.
  name: Emergency Response Automation
- description: Analyze security events, access patterns, and alarm history for business operational insights.
  name: Business Intelligence
- description: Issue temporary access codes for service contractors with time-limited entry permissions.
  name: Contractor Access Management
website: https://www.adt.com
---
