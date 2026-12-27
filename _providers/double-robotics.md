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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local developer API for the Double 3 telepresence robot. Commands and events are exchanged as JSON packets over a standard Unix domain socket with the core D3 system service (Ubuntu 18.04, aarch64). A
  name: Double 3 SDK
  slug: double-3-sdk
- description: REST API for Double fleet management data — robots, users, call logs, and visitor passes. API keys and reference documentation are issued through the Fleet Management account portal.
  name: Fleet REST API
  slug: fleet-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.doublerobotics.com/stories/
- group: company
  title: ''
  type: Website
  url: https://www.doublerobotics.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/doublerobotics/d3-sdk/issues
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.doublerobotics.com/developer.html
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/doublerobotics/d3-sdk/blob/master/docs/API.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doublerobotics
- group: start
  title: ''
  type: Login
  url: https://drive.doublerobotics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doublerobotics.com/privacy.html
- group: build
  href: https://artifacts.apis.io/double-robotics/packages/double-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/double-robotics-packages.yml
- group: build
  href: https://artifacts.apis.io/double-robotics/packages/double-robotics-packages.yml
  title: ''
  type: SDKs
  url: packages/double-robotics-packages.yml
- group: auth
  href: https://artifacts.apis.io/double-robotics/authentication/double-robotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/double-robotics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/double-robotics/security/double-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/double-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/double-robotics/llms/double-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/double-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/double-robotics/privacy/double-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/double-robotics-privacy-policy.yml
created: '2026-07-17'
description: 'Double Robotics builds telepresence robots for hybrid work and education, best known for the self-driving Double 3 videoconferencing robot and the earlier iPad-based Double 2. Its developer program spans three surfaces: the Double 3 SDK (a local command-and-event API exposed over a Unix domain socket on the robot, covering base movement, navigation, PTZ cameras, depth sensors, WebRTC calling, and standby/sidebar apps), iOS SDKs for the Double 2 (Basic Control and Camera Kit), and a Fleet REST API for programmatic access to fleet-management data such as robots, users, call logs, and visitor passes. Added to the API Evangelist network from VC-portfolio discovery and enriched against the company''s public developer surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/double-robotics.png
layout: provider
modified: '2026-10-06'
name: Double Robotics
nav: Providers
network: true
overview: 'Double Robotics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telepresence, Robotics, Video Conferencing, and Hybrid Work.


  Double Robotics'' developer surface includes engineering blog, documentation, authentication, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 19.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/double-robotics/double-robotics-2026-07-25T212319.png
security:
- kind: authentication
  name: Double Robotics Authentication
  slug: double-robotics-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Double Robotics Domain Security
  slug: double-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: double-robotics
tags:
- Company
- Telepresence
- Robotics
- Video Conferencing
- Hybrid Work
- SDK
- Fleet Management
- Hardware
website: https://www.doublerobotics.com/
---
