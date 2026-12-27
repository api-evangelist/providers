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
    error_semantics: documented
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: LeapC is the native C API of the Ultraleap Hand Tracking Software. A client opens a connection to the locally running tracking service and polls it for tracking frames (hands, palms, digits, bones), d
  name: LeapC Tracking API
  slug: leapc-tracking-api
- description: An implicit Khronos OpenXR API layer, installed with the Hand Tracking Software, that serves XR_EXT_hand_tracking, XR_EXT_hand_joints_motion_range, XR_EXT_hand_tracking_data_source, XR_MSFT_hand_inter
  name: Ultraleap OpenXR API Layer
  slug: openxr-api-layer
- description: An open-source WebSocket server from Ultraleap that restores the LeapJS-compatible surface removed when Leap Motion Orion V4 was replaced by Ultraleap Gemini V5. It streams tracking data over the lega
  name: Ultraleap Tracking WebSocket
  slug: tracking-websocket
- description: 'TouchFree turns Ultraleap hand tracking into touchless cursor and gesture input for kiosks, digital signage and existing 2D user interfaces. The TouchFree Service runs locally and the Tooling for Web '
  name: TouchFree Tooling
  slug: touchfree-tooling
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ultraleap/UltraleapTrackingWebSocket/issues
- group: design
  href: https://artifacts.apis.io/ultraleap/errors/ultraleap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ultraleap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ultraleap/conventions/ultraleap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ultraleap-conventions.yml
- group: design
  href: https://artifacts.apis.io/ultraleap/data-model/ultraleap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ultraleap-data-model.yml
- group: company
  title: ''
  type: Website
  url: https://www.ultraleap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ultraleap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ultraleap.com/hand-tracking/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ultraleap.com/api-reference/tracking-api/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ultraleap.com/hand-tracking/getting-started.html
- group: other
  title: ''
  type: Downloads
  url: https://www.ultraleap.com/downloads/
- group: other
  title: ''
  type: Products
  url: https://www.ultraleap.com/products/
- group: company
  title: ''
  type: Blog
  url: https://docs.ultraleap.com/ultralab/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultraleap
- group: operate
  title: ''
  type: Support
  url: https://www.ultraleap.com/contact/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/3VCndThqxS
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ultraleap.com/legal/ultraleap-ltd-terms-conditions-of-business/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ultraleap.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: License
  url: https://www.ultraleap.com/legal/enterprise-tracking-licence/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ultraleap.com/openxr/changelog/index.html
- group: operate
  href: https://artifacts.apis.io/ultraleap/changelog/ultraleap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ultraleap-changelog.yml
- group: build
  href: https://artifacts.apis.io/ultraleap/packages/ultraleap-packages.yml
  title: ''
  type: Packages
  url: packages/ultraleap-packages.yml
- group: build
  href: https://artifacts.apis.io/ultraleap/packages/ultraleap-packages.yml
  title: ''
  type: SDKs
  url: packages/ultraleap-packages.yml
- group: design
  href: https://artifacts.apis.io/ultraleap/components/ultraleap-components.yml
  title: ''
  type: Components
  url: components/ultraleap-components.yml
- group: design
  href: https://artifacts.apis.io/ultraleap/conformance/ultraleap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ultraleap-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ultraleap/conformance/ultraleap-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ultraleap-conformance.yml
- group: design
  href: https://artifacts.apis.io/ultraleap/lifecycle/ultraleap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ultraleap-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ultraleap/llms/ultraleap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultraleap-llms.txt
- group: auth
  href: https://artifacts.apis.io/ultraleap/security/ultraleap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultraleap-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ultraleap/terms/ultraleap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ultraleap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ultraleap/privacy/ultraleap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ultraleap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ultraleap/eligibility/ultraleap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ultraleap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ultraleap/data-license/ultraleap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ultraleap-data-license.yml
created: '2026-09-18'
description: Ultraleap Limited (Bristol, UK) is the hand-tracking and mid-air haptics company formed in 2019 when Ultrahaptics acquired Leap Motion. It ships the Leap Motion Controller 2 and Stereo IR 170 / 3Di hand-tracking cameras, the Ultraleap Hand Tracking Software (Gemini V5, now Hyperion V6) with its native LeapC C API, first-party Unity and Unreal plugins, an implicit OpenXR API layer implementing XR_EXT_hand_tracking, Python bindings, a LeapJS-compatible tracking WebSocket server, and the TouchFree touchless interaction tooling for web and Unity. Its ultrasonic haptics SDK is supplied on request rather than published. The developer surface is a locally installed SDK and service, not a hosted HTTP API, so there is no OpenAPI or base URL. In 2025 the company announced it is joining ROLI, the music-technology company.
image: https://avatars.githubusercontent.com/u/51484212?v=4
layout: provider
modified: '2026-09-18'
name: Ultraleap
nav: Providers
network: true
overview: 'Ultraleap is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hand Tracking, Computer Vision, Spatial Computing, and Haptics.


  Ultraleap''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, and 26 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 31.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 31.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ultraleap/ultraleap-2026-10-11T131400.png
security:
- kind: domain-security
  name: Ultraleap Domain Security
  slug: ultraleap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ultraleap
tags:
- Company
- Hand Tracking
- Computer Vision
- Spatial Computing
- Haptics
- Augmented Reality
- Virtual Reality
- Extended Reality
- Gesture Recognition
- OpenXR
- SDK
- Hardware
- Human-Computer Interaction
website: https://www.ultraleap.com/
---
