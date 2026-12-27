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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: false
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
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Balena Agentic Access
  operation_count: 12
  slug: balena-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: The balenaCloud REST API is the primary interface to the balena platform. It exposes resources for devices, fleets (applications), releases, environment variables, organizations, and user accounts wit
  name: Balena Cloud API
  slug: balena-cloud-api
- description: Manage balena fleets, formerly known as applications, that group devices and releases for deployment.
  name: Balena Fleets (Applications) API
  slug: balena-fleets-api
- description: On-device REST API exposed by balena Supervisor for local control of containers, application state, host configuration, reboot, shutdown, and update checks.
  name: Balena Supervisor API
  slug: balena-supervisor-api
- baseURL: https://api.balena-cloud.com/v7
  baseurl_source: declared
  conformant_ops: 2
  description: Fleets (applications)
  name: Balena Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications (fleets)
    question: Which fleets exist in my organization?
  - id: createApplication
    intent: Create an application (fleet)
    question: How do I create a new fleet for my devices?
  - id: getApplication
    intent: Get an application
    question: What is the device type and status of a specific application?
  - id: deleteApplication
    intent: Delete an application
    question: How do I delete a fleet I no longer use?
  phrasing_ops: 4
  slug: balena-applications-api
- baseURL: https://api.balena-cloud.com/v7
  baseurl_source: declared
  description: Tags associated with devices
  name: Balena Device Tags API
  phrasing_intents:
  - id: listDeviceTags
    intent: List device tags
    question: Which tags are set on my devices?
  - id: createDeviceTag
    intent: Tag a device with a key and value
    question: How do I tag a device with a key and value?
  phrasing_ops: 2
  slug: balena-device-tags-api
- baseURL: https://api.balena-cloud.com/v7
  baseurl_source: declared
  description: Provision, inspect, configure, and remove devices in balenaCloud, including environment variables, tags, status, and OS information.
  name: Balena Devices API
  phrasing_intents:
  - id: listDevices
    intent: List devices
    question: Which devices are registered in my balena account?
  - id: createDevice
    intent: Register a new device
    question: How do I register a new device in balena?
  - id: getDevice
    intent: Get a device
    question: What is the status of a specific device?
  - id: updateDevice
    intent: Modify a device
    question: Can I change a device's name or status?
  - id: deleteDevice
    intent: Delete a device
    question: How do I remove a device from my account?
  phrasing_ops: 5
  slug: balena-devices-api
- baseURL: https://api.balena-cloud.com/v7
  baseurl_source: declared
  description: Manage container-based releases and their assets, pinning, and rollout across a fleet.
  name: Balena Releases API
  phrasing_intents:
  - id: listReleases
    intent: List application releases
    question: Which releases have been deployed to my fleets?
  phrasing_ops: 1
  slug: balena-releases-api
artifact_total: 22
collections:
- collection_type: open
  name: Balena Cloud Applications API
  slug: open-balena-applications-api
- collection_type: open
  name: Balena Cloud Applications Device Tags API
  slug: open-balena-device-tags-api
- collection_type: open
  name: Balena Cloud Applications Devices API
  slug: open-balena-devices-api
- collection_type: open
  name: Balena Cloud Applications Releases API
  slug: open-balena-releases-api
- collection_type: open
  name: Balena Cloud API
  slug: open-balena
common:
- group: other
  href: https://artifacts.apis.io/balena/capabilities/balena-capability-edges.yml
  title: Balena Business Capability Map
  type: CapabilityMap
  url: capabilities/balena-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/balena/plans/balena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/balena-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/balena/rate-limits/balena-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/balena-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/balena/finops/balena-finops.yml
  title: ''
  type: FinOps
  url: finops/balena-finops.yml
- group: agent
  href: https://artifacts.apis.io/balena/agentic-access/balena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/balena-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/balena/security/balena-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/balena-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/balena/security/balena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/balena-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/balena/security/balena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balena-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/balena/authentication/balena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/balena-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.balena.io/
- group: other
  title: ''
  type: Developer
  url: https://docs.balena.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.balena.io/reference/api/overview/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/balena-io/balena-sdk
- group: build
  title: ''
  type: CLI
  url: https://github.com/balena-io/balena-cli
- group: build
  title: ''
  type: GitHub
  url: https://github.com/balena-io
- group: company
  title: ''
  type: Blog
  url: https://blog.balena.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.balena.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.balena.io/
- group: operate
  title: ''
  type: Support
  url: https://www.balena.io/support
- group: operate
  title: ''
  type: Community
  url: https://forums.balena.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.balena.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.balena.io/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/balena-io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/balena-io/balena-cli/blob/master/CHANGELOG.md
- group: build
  title: ''
  type: Integrations
  url: https://www.balena.io/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.balena.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/balena/terms/balena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/balena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/balena/privacy/balena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/balena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/balena/eligibility/balena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/balena-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/balena/ai-preferences/balena-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/balena-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/balena/data-license/balena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/balena-data-license.yml
created: '2026-05-23'
description: Balena is a complete platform for building, deploying, and managing fleets of connected Linux devices. The platform combines balenaOS, balenaEngine, balenaCloud, the balena CLI, and the balena SDK so teams can build container-based device images and continuously deliver them to devices in the field. The balenaCloud REST API exposes device, fleet, release, and organization management using OData-style queries.
finops:
- has_sources: true
  method: derived
  name: Balena Finops
  primary_unit: user
  service_category: ''
  slug: balena-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/balena.png
layout: provider
modified: '2026-05-23'
name: Balena
nav: Providers
network: true
overview: 'Balena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Applications API, Device Tags API, Devices API, and 4 more. Tagged areas include Containers, Device Management, Edge, Embedded Linux, and Fleet Management.


  The Balena catalog on APIs.io includes 1 Spectral governance ruleset.


  Balena''s developer surface includes authentication, documentation, CLI, GitHub presence, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Balena Plans Pricing
  plan_count: 12
  slug: balena-plans-pricing
- name: Balena Price Estimates
  plan_count: 0
  slug: balena-price-estimates
random_paper: 11
rate_limits:
- limit_count: 2
  name: Balena Rate Limits
  slug: balena-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Balena API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: balena-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/balena/balena-2026-06-20T172927.png
security:
- kind: authentication
  name: Balena Authentication
  slug: balena-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Balena Domain Security
  slug: balena-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Balena Vulnerability Disclosure
  slug: balena-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Balena Trust Center
  slug: balena-trust-center
  summary_line: ISO 27001
slug: balena
tags:
- Containers
- Device Management
- Edge
- Embedded Linux
- Fleet Management
- IoT
- OTA
- Provisioning
- Releases
website: https://www.balena.io/
---
