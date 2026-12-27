---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Home Connect (BSH appliances) Agentic Access
  operation_count: 46
  slug: home-connect-agentic-access
  summary_line: 46 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Enumerate your home appliances
  name: Home Connect (BSH appliances) Appliances API
  phrasing_intents:
  - id: get_home_appliances
    intent: List all paired home appliances
    question: Which home appliances are paired with my account?
  - id: get_specific_appliance
    intent: Get one home appliance
    question: How do I check the details of a single paired appliance?
  phrasing_ops: 2
  slug: home-connect-appliances-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Send commands
  name: Home Connect (BSH appliances) Commands API
  phrasing_intents:
  - id: get_available_commands
    intent: List commands a home appliance accepts
    question: Which commands can I send to a particular washing machine?
  - id: put_commands
    intent: Send several commands to a home appliance
    question: Can I send multiple commands to a home appliance in one request?
  - id: put_command
    intent: Run one command on a home appliance
    question: How do I start a single program on a washing machine?
  phrasing_ops: 3
  slug: home-connect-commands-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Get value changes via SSE
  name: Home Connect (BSH appliances) Events API
  phrasing_intents:
  - id: get_all_events
    intent: Listen to events from all appliances
    question: How do I get real-time events from every connected home appliance?
  - id: get_events
    intent: Listen to events from one appliance
    question: How do I get real-time events for a single washing machine?
  phrasing_ops: 2
  slug: home-connect-events-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Access the camera in the fridge
  name: Home Connect (BSH appliances) Images API
  phrasing_intents:
  - id: get_images
    intent: List images available for an appliance
    question: Which images can I download for a home appliance?
  - id: get_image
    intent: Get one image of an appliance
    question: How do I fetch a single image from a home appliance?
  phrasing_ops: 2
  slug: home-connect-images-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: 'Get information from Cleaning Robot: maps, rooms, zones, robot position, cleaning summaries'
  name: Home Connect (BSH appliances) Map API
  phrasing_intents:
  - id: get_maps
    intent: List saved cleaning maps of a robot
    question: Which cleaning maps does my robot remember?
  - id: get_map
    intent: Get a map's basic info
    question: What is the basic information for one map on my robot?
  - id: get_map_occupancy_grid
    intent: Get a map's raw grid layout
    question: How do I get the raw grid layout of a robot map?
  - id: get_map_layout
    intent: Get a map's vector walls and doors
    question: Where are the walls and doors on my robot's map?
  - id: get_map_cleaning_status
    intent: Get how far a map is cleaned
    question: Which parts of the saved map have already been cleaned?
  - id: get_map_detected_objects
    intent: List objects detected on a map
    question: What stains or pets has my robot detected on a map?
  - id: get_map_detected_object
    intent: Get one detected object on a map
    question: Can I look up a single detected object by its ID?
  - id: get_map_rooms
    intent: List rooms defined on a map
    question: Which rooms are defined on my robot's map?
  phrasing_ops: 15
  slug: home-connect-map-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Start, select, monitor and stop programs
  name: Home Connect (BSH appliances) Programs API
  phrasing_intents:
  - id: get_all_programs
    intent: List all programs of a home appliance
    question: What programs does my washing machine support?
  - id: get_available_programs
    intent: List programs currently available on a home appliance
    question: Which programs can I start right now on my oven?
  - id: get_available_program
    intent: Get one program available on a home appliance
    question: What are the settings of a specific program on my dishwasher?
  - id: get_active_program
    intent: Get the program currently running on a home appliance
    question: Which program is my oven currently running?
  - id: start_program
    intent: Start a program on a home appliance
    question: How do I start a program on my washing machine?
  - id: stop_program
    intent: Stop the program running on a home appliance
    question: How do I stop a program that is already running on my oven?
  - id: get_active_program_options
    intent: Get the options of the running program
    question: What options are set on the program my oven is currently running?
  - id: set_active_program_options
    intent: Set all options of the running program
    question: How do I change every option of a program that is already running?
  phrasing_ops: 16
  slug: home-connect-programs-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Get and set settings
  name: Home Connect (BSH appliances) Settings API
  phrasing_intents:
  - id: get_settings
    intent: List a home appliance's settings
    question: What settings can I read from a home appliance?
  - id: set_settings
    intent: Set several settings on a home appliance
    question: How do I change multiple settings on a home appliance at once?
  - id: get_setting
    intent: Get one setting value
    question: What is the current value of a single setting on a home appliance?
  - id: set_setting
    intent: Set one setting value
    question: How do I change a single setting on a home appliance?
  phrasing_ops: 4
  slug: home-connect-settings-api
- baseURL: https://api.home-connect.com
  baseurl_source: declared
  description: Get status
  name: Home Connect (BSH appliances) Status API
  phrasing_intents:
  - id: get_status
    intent: Get a home appliance's status keys
    question: What status keys does a home appliance support?
  - id: get_status_value
    intent: Get one status value of an appliance
    question: What is the current door state of a home appliance?
  phrasing_ops: 2
  slug: home-connect-status-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/home-connect/capabilities/home-connect-capability-edges.yml
  title: Home Connect (BSH appliances) Business Capability Map
  type: CapabilityMap
  url: capabilities/home-connect-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/home-connect/vendors/home-connect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/home-connect-vendors.yml
- group: agent
  href: https://artifacts.apis.io/home-connect/agentic-access/home-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/home-connect-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/home-connect/rules/home-connect-rules.yml
  title: ''
  type: Spectral
  url: rules/home-connect-rules.yml
- group: design
  href: https://artifacts.apis.io/home-connect/vocabulary/home-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/home-connect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/home-connect/data-model/home-connect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/home-connect-data-model.yml
- group: design
  href: https://artifacts.apis.io/home-connect/errors/home-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/home-connect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/home-connect/conformance/home-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/home-connect-conformance.yml
- group: other
  href: https://artifacts.apis.io/home-connect/hosts/home-connect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/home-connect-hosts.yml
- group: build
  href: https://artifacts.apis.io/home-connect/packages/home-connect-packages.yml
  title: ''
  type: SDKs
  url: packages/home-connect-packages.yml
- group: build
  href: https://artifacts.apis.io/home-connect/packages/home-connect-packages.yml
  title: ''
  type: Packages
  url: packages/home-connect-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.home-connect.com/global/service/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.home-connect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.home-connect.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.home-connect.com/general
- group: auth
  href: https://artifacts.apis.io/home-connect/scopes/home-connect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/home-connect-scopes.yml
- group: auth
  href: https://artifacts.apis.io/home-connect/authentication/home-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/home-connect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/home-connect/security/home-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/home-connect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home-connect.com/
created: '2026-10-28'
description: Home Connect, part of BSH Hausgeräte, offers a platform that connects smart home appliances to users via mobile apps and services. Their website describes a solution that lets you monitor and control appliances such as ovens, dishwashers, and coffee machines from anywhere, providing status updates, remote operation, and integration with smart home ecosystems. The service supports multiple brands under the BSH group and focuses on energy efficiency and convenience for consumers.
layout: provider
modified: '2026-10-28'
name: Home Connect (BSH appliances)
nav: Providers
network: true
overview: 'Home Connect (BSH appliances) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Appliances API, Commands API, Events API, and 5 more. Tagged areas include Smart Home, Appliances, and Connected Devices.


  The Home Connect (BSH appliances) catalog on APIs.io includes 1 Spectral governance ruleset.


  Home Connect (BSH appliances)''s developer surface includes documentation, API reference, authentication, and 16 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Home Connect (BSH appliances) API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: home-connect-rules
scopes:
- name: Home Connect (BSH appliances) Scopes
  scope_count: 63
  slug: home-connect-scopes
  summary_line: 63 scopes · authorizationCode
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 52.7
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/home-connect/home-connect-2026-11-03T133427.png
security:
- kind: authentication
  name: Home Connect (BSH appliances) Authentication
  slug: home-connect-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Home Connect (BSH appliances) Domain Security
  slug: home-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: home-connect
tags:
- Smart Home
- Appliances
- Connected Devices
website: https://home-connect.com/
---
