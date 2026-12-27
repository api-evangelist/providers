---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: Reolink Agentic Access
  operation_count: 69
  slug: reolink-agentic-access
  summary_line: 69 operations · 27 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: AI-powered object detection, auto-tracking, and autofocus
  name: Reolink AI API
  phrasing_intents:
  - id: getAiAlarm
    intent: Get AI detection alarm settings
    question: Which objects can trigger AI alarms on my camera?
  - id: setAiAlarm
    intent: Set AI detection alarm settings
    question: How do I turn on person detection alarms?
  - id: getAiState
    intent: Get the AI detection state
    question: Is person or vehicle detection currently on?
  - id: getAiCfg
    intent: Get AI detection configuration
    question: What sensitivity settings are configured for AI detection?
  - id: setAiCfg
    intent: Set AI detection configuration
    question: How do I change the sensitivity of person detection?
  - id: getAutoFocus
    intent: Get autofocus settings
    question: Is autofocus turned on for this camera?
  - id: getAutoTrack
    intent: Get auto-tracking settings
    question: Is auto-tracking enabled on my PTZ camera?
  - id: setAutoTrack
    intent: Set auto-tracking settings
    question: How do I enable auto-tracking on a PTZ camera?
  phrasing_ops: 8
  slug: reolink-ai-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Motion detection, audio alarms, and detection zone configuration
  name: Reolink Alarm API
  phrasing_intents:
  - id: getMdAlarm
    intent: Get motion detection alarm settings
    question: What sensitivity and zones are set for motion detection alarms?
  - id: setMdAlarm
    intent: Set motion detection alarm settings
    question: How do I change motion detection sensitivity and zones?
  - id: getAiAlarm
    intent: Get AI detection alarm settings
    question: What person, vehicle and animal detection alarms are configured?
  - id: setAiAlarm
    intent: Set AI detection alarm settings
    question: How do I turn on person or vehicle detection alarms?
  - id: getAlarmArea
    intent: Get alarm detection area zones
    question: Which zones are set for alarm detection?
  - id: setAlarmArea
    intent: Set alarm detection area zones
    question: How do I draw alarm zones on the camera view?
  - id: getAudioAlarm
    intent: Get audio detection alarm settings
    question: What audio detection alarm is configured?
  phrasing_ops: 7
  slug: reolink-alarm-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Login, logout, and session token management
  name: Reolink Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to a Reolink camera and get a session token
    question: How do I authenticate with a Reolink camera and get a session token for API calls?
  - id: logout
    intent: Log out of a Reolink camera and invalidate the token
    question: How do I end my session on a Reolink camera and invalidate the token?
  phrasing_ops: 2
  slug: reolink-authentication-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Video stream encoding parameters and compression settings
  name: Reolink Encoding API
  phrasing_intents:
  - id: getEnc
    intent: Get video encoding settings
    question: What resolution, bitrate and frame rate is my camera currently using?
  - id: setEnc
    intent: Set video encoding settings
    question: How do I change my camera's video resolution or bitrate?
  phrasing_ops: 2
  slug: reolink-encoding-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Infrared, white light, and power indicator LED control
  name: Reolink LED API
  phrasing_intents:
  - id: setIrLights
    intent: Turn infrared night vision on or off
    question: How do I switch off the infrared night vision LEDs on my Reolink camera?
  - id: getIrLights
    intent: Get infrared light settings
    question: What mode are the infrared night vision LEDs currently in?
  - id: getPowerLed
    intent: Get the power LED configuration
    question: Is the power indicator LED on my camera on or off?
  - id: setPowerLed
    intent: Turn the power LED on or off
    question: How do I turn off the power LED on my camera?
  - id: getWhiteLed
    intent: Get the white spotlight LED settings
    question: Is the white spotlight LED on my camera on?
  - id: setWhiteLed
    intent: Turn the white spotlight LED on or off
    question: How do I turn on the white spotlight LED for color night vision?
  phrasing_ops: 6
  slug: reolink-led-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Network configuration, WiFi, DDNS, NTP, email, FTP, and push notifications
  name: Reolink Network API
  phrasing_intents:
  - id: getNetPort
    intent: Get network port settings
    question: Which HTTP, HTTPS, RTSP and ONVIF ports are open on my camera?
  - id: setNetPort
    intent: Set network port settings
    question: Can I change the camera's HTTP port to something other than 80?
  - id: getLocalLink
    intent: Get local network link settings
    question: What IP address and DNS is the camera using on my local network?
  - id: getWifi
    intent: Get WiFi configuration
    question: Which wireless network is the camera connected to and what is its signal strength?
  - id: getDdns
    intent: Get Dynamic DNS settings
    question: Is Dynamic DNS enabled on my camera and what host name does it use?
  - id: getNtp
    intent: Get NTP settings
    question: What time server does the camera use for its clock?
  - id: getEmail
    intent: Get email notification settings
    question: Which email address receives alert notifications from the camera?
  - id: getFtp
    intent: Get FTP upload settings
    question: Where are recordings and snapshots uploaded to via FTP?
  phrasing_ops: 10
  slug: reolink-network-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Pan-tilt-zoom control, presets, patrols, and calibration
  name: Reolink PTZ API
  phrasing_intents:
  - id: ptzCtrl
    intent: Move a PTZ camera's pan, tilt and zoom
    question: How do I pan a PTZ camera up or down?
  - id: getPtzPreset
    intent: List PTZ preset positions
    question: Which PTZ presets are saved on my camera?
  - id: setPtzPreset
    intent: Save the current PTZ position as a preset
    question: How do I save the camera's current position as a preset?
  - id: getPtzPatrol
    intent: Get PTZ patrol route settings
    question: What PTZ patrol routes are configured on my camera?
  - id: setPtzPatrol
    intent: Set PTZ patrol routes and timing
    question: How do I configure a PTZ camera to patrol a route automatically?
  - id: ptzCheck
    intent: Calibrate the PTZ mechanism
    question: How do I reset the pan-tilt-zoom mechanism of my camera?
  - id: getPtzCheckState
    intent: Check PTZ calibration progress
    question: Is my PTZ calibration still running?
  - id: getAutoTrack
    intent: Get auto-tracking settings
    question: Is auto-tracking enabled on my PTZ camera?
  phrasing_ops: 9
  slug: reolink-ptz-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Recording schedules, search, and playback
  name: Reolink Recording API
  phrasing_intents:
  - id: getRec
    intent: Get recording settings
    question: What recording schedule and parameters are configured on my camera?
  - id: setRec
    intent: Set recording settings
    question: How do I change the recording schedule on my camera?
  - id: searchRecordings
    intent: Search recordings by date and time
    question: Can I find recordings made on a specific day?
  phrasing_ops: 3
  slug: reolink-recording-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: User management and access control
  name: Reolink Security API
  phrasing_intents:
  - id: getUser
    intent: Get user account information
    question: How do I see the user accounts and their management settings on my Reolink camera?
  - id: getOnline
    intent: List users currently connected to the camera
    question: Who is currently connected to my Reolink camera?
  phrasing_ops: 2
  slug: reolink-security-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Device information, maintenance, time settings, firmware, and storage
  name: Reolink System API
  phrasing_intents:
  - id: getDevInfo
    intent: Get device model and firmware
    question: What model and firmware version is my camera running?
  - id: getAbility
    intent: List user abilities and permissions
    question: Which abilities and permissions does my user account have?
  - id: getTime
    intent: Get the device's date and time
    question: What time and date is my camera set to?
  - id: setTime
    intent: Set the device's date and time
    question: How do I correct the camera's clock?
  - id: getHddInfo
    intent: Get hard drive capacity and status
    question: How much storage space is left on the hard drive?
  - id: formatHdd
    intent: Format the storage drive
    question: How do I wipe all recordings off the hard drive?
  - id: reboot
    intent: Reboot the camera or NVR
    question: How do I restart the camera remotely?
  - id: getDevName
    intent: Get the device name
    question: What name is my camera currently set to?
  phrasing_ops: 12
  slug: reolink-system-api
- baseURL_template: https://{camera_ip}
  baseurl_source: spec_template
  description: Image quality, OSD, ISP settings, privacy masks, and snapshot capture
  name: Reolink Video API
  phrasing_intents:
  - id: getImage
    intent: Get image quality settings
    question: How do I read the brightness, contrast and saturation settings of my camera?
  - id: setImage
    intent: Set image quality settings
    question: How do I adjust brightness, contrast and saturation on my camera?
  - id: getOsd
    intent: Get on-screen display settings
    question: How do I read the text overlay settings on my camera?
  - id: setOsd
    intent: Set on-screen display settings
    question: How do I add or change text overlay on my camera video?
  - id: getIsp
    intent: Get image signal processor settings
    question: How do I read the ISP settings that tune video quality?
  - id: getMask
    intent: Get privacy mask settings
    question: How do I read the privacy mask regions on my camera?
  - id: setMask
    intent: Set privacy mask settings
    question: How do I obscure certain areas of the camera view with privacy masks?
  - id: snap
    intent: Capture a snapshot
    question: How do I capture a JPEG snapshot from my camera?
  phrasing_ops: 8
  slug: reolink-video-api
artifact_total: 46
collections:
- collection_type: open
  name: Reolink Camera HTTP AI API
  slug: open-reolink-ai-api
- collection_type: open
  name: Reolink Camera HTTP AI Alarm API
  slug: open-reolink-alarm-api
- collection_type: open
  name: Reolink Camera HTTP AI Authentication API
  slug: open-reolink-authentication-api
- collection_type: open
  name: Reolink Camera HTTP API
  slug: open-reolink-camera-api
- collection_type: open
  name: Reolink Camera HTTP AI Encoding API
  slug: open-reolink-encoding-api
- collection_type: open
  name: Reolink Camera HTTP AI LED API
  slug: open-reolink-led-api
- collection_type: open
  name: Reolink Camera HTTP AI Network API
  slug: open-reolink-network-api
- collection_type: open
  name: Reolink Camera HTTP AI PTZ API
  slug: open-reolink-ptz-api
- collection_type: open
  name: Reolink Camera HTTP AI Recording API
  slug: open-reolink-recording-api
- collection_type: open
  name: Reolink Camera HTTP AI Security API
  slug: open-reolink-security-api
- collection_type: open
  name: Reolink Camera HTTP AI System API
  slug: open-reolink-system-api
- collection_type: open
  name: Reolink Camera HTTP AI Video API
  slug: open-reolink-video-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reolink.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reolink.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/reolink/rules/reolink-rules.yml
  title: ''
  type: Spectral
  url: rules/reolink-rules.yml
- group: design
  href: https://artifacts.apis.io/reolink/rules/reolink-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/reolink-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/reolink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reolink/data-model/reolink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reolink-data-model.yml
- group: design
  href: https://artifacts.apis.io/reolink/conformance/reolink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reolink-conformance.yml
- group: other
  href: https://artifacts.apis.io/reolink/overlays/reolink-ai-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reolink-ai-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/reolink/hosts/reolink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reolink-hosts.yml
- group: build
  href: https://artifacts.apis.io/reolink/integrations/reolink-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reolink-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reolink/vendors/reolink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reolink-vendors.yml
- group: other
  href: https://artifacts.apis.io/reolink/capabilities/reolink-capability-edges.yml
  title: Reolink Business Capability Map
  type: CapabilityMap
  url: capabilities/reolink-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/reolink/plans/reolink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reolink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reolink/rate-limits/reolink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reolink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reolink/finops/reolink-finops.yml
  title: ''
  type: FinOps
  url: finops/reolink-finops.yml
- group: agent
  href: https://artifacts.apis.io/reolink/agentic-access/reolink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reolink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reolink/security/reolink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reolink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reolink/authentication/reolink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reolink-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reolink-technology
- group: company
  title: Reolink
  type: Website
  url: https://reolink.com
- group: operate
  title: Reolink Community Forum
  type: Forums
  url: https://community.reolink.com/
- group: operate
  title: Reolink Support
  type: Support
  url: https://support.reolink.com/
- group: company
  title: Reolink Blog
  type: Blog
  url: https://reolink.com/blog/
- group: build
  title: Reolink Camera API Community
  type: GitHubOrganization
  url: https://github.com/ReolinkCameraAPI
coverage:
  checked: '2026-12-11'
  detail: No public API documentation or machine‑readable contract found on provider domains; attempts to fetch OpenAPI files from apis.reolink.com returned 404.
  evidence:
  - status: 404
    url: https://apis.reolink.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-01'
description: Reolink is a global provider of security cameras and smart home surveillance solutions, offering a range of indoor and outdoor devices that integrate with cloud services and local networks. Their products include PoE, Wi‑Fi, and battery‑powered cameras, video doorbells, and home hub systems. The company supplies an HTTP‑based API for direct device control, configuration, and video management, supporting PTZ movement, encoding settings, recording search, playback, motion detection, AI‑powered object detection, network setup, LED control, and user authentication. The API is primarily intended for local‑network access but can be leveraged through cloud integrations for remote monitoring and automation. The platform emphasizes ease of installation, robust firmware updates, and compatibility with major smart‑home ecosystems.
examples:
- key_count: 4
  name: Reolink Login Example
  slug: reolink-login-example
- key_count: 4
  name: Reolink Ptz Control Example
  slug: reolink-ptz-control-example
finops:
- has_sources: false
  method: generated
  name: Reolink Finops
  primary_unit: request
  service_category: API
  slug: reolink-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reolink.png
json_schemas:
- name: Reolink Alarm Settings
  property_count: 6
  slug: alarm-settings
- name: Reolink Command Request
  property_count: 3
  slug: command-request
- name: Reolink Command Response
  property_count: 4
  slug: command-response
- name: Reolink Device Info
  property_count: 18
  slug: device-info
- name: Reolink Login
  property_count: 2
  slug: login
- name: Reolink Network Settings
  property_count: 3
  slug: network-settings
- name: Reolink PTZ Control
  property_count: 4
  slug: ptz-control
- name: Reolink Recording Search
  property_count: 5
  slug: recording-search
json_structures:
- name: Reolink Device Structure
  property_count: 0
  slug: reolink-device-structure
jsonld:
- class_count: 0
  name: Reolink Context
  property_count: 10
  slug: reolink-context
layout: provider
modified: '2026-05-19'
name: Reolink
nav: Providers
network: true
overview: 'Reolink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI API, Alarm API, Authentication API, and 8 more. Tagged areas include IoT, Security Cameras, Surveillance, Smart Home, and AI Detection.


  The Reolink catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Reolink''s developer surface includes authentication, support, engineering blog, and 21 more developer resources.'
plans:
- name: Reolink Plans Pricing
  plan_count: 3
  slug: reolink-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Reolink Rate Limits
  slug: reolink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reolink — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: reolink-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Reolink API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 4
  slug: reolink-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.63
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 63.1
    developer_ergonomics: 29.7
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reolink/reolink-2026-06-20T192902.png
security:
- kind: authentication
  name: Reolink Authentication
  slug: reolink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reolink Domain Security
  slug: reolink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: reolink-authentication
  slug: reolink-authentication
  url: https://artifacts.apis.io/reolink/skills/reolink-authentication.md
- name: reolink-configure-motion-alarm
  slug: reolink-configure-motion-alarm
  url: https://artifacts.apis.io/reolink/skills/reolink-configure-motion-alarm.md
- name: reolink-recording-setup-and-search
  slug: reolink-recording-setup-and-search
  url: https://artifacts.apis.io/reolink/skills/reolink-recording-setup-and-search.md
slug: reolink
tags:
- IoT
- Security Cameras
- Surveillance
- Smart Home
- AI Detection
website: https://reolink.com
---
