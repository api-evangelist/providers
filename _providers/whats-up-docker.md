---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Welcome to the WUD REST API documentation.
  name: WUD REST API
  slug: wud-rest-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Application metadata and health.
  name: What's Up Docker App API
  phrasing_intents:
  - id: getAppInfos
    intent: Get the Whats-Up-Docker app info
    question: What version is my Whats-Up-Docker app running?
  phrasing_ops: 1
  slug: whats-up-docker-app-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Authentication strategies, user session, login, and logout.
  name: What's Up Docker Authentication API
  phrasing_intents:
  - id: getStrategies
    intent: List available login strategies
    question: Which login strategies does Whats Up Docker support?
  - id: login
    intent: Log in a user
    question: How do I sign in to Whats Up Docker?
  - id: logout
    intent: Log out the current user
    question: How do I sign out of Whats Up Docker?
  - id: getUser
    intent: Get the current user
    question: Who am I logged in as?
  - id: getAuthentications
    intent: List all authentication providers
    question: Which authentication providers are configured?
  - id: getAuthentication
    intent: Get one authentication provider
    question: How do I view a single configured login provider?
  phrasing_ops: 6
  slug: whats-up-docker-authentication-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Inspect, monitor, update, and manage containers.
  name: What's Up Docker Containers API
  phrasing_intents:
  - id: getContainers
    intent: List monitored containers
    question: Which containers are currently monitored?
  - id: watchContainers
    intent: Start watching all containers
    question: How do I start watching every container for updates?
  - id: getContainer
    intent: Get a container's details
    question: What are the details of one container?
  - id: deleteContainer
    intent: Delete a container
    question: How do I delete a container I no longer need?
  - id: watchContainer
    intent: Start watching a container
    question: How do I start watching a single container for updates?
  - id: snoozeContainer
    intent: Snooze a container's update
    question: How do I pause update notifications for a container?
  - id: unsnoozeContainer
    intent: Resume a container's update notifications
    question: How do I turn update notifications back on for a container?
  - id: getContainerTriggers
    intent: List a container's triggers
    question: What triggers are configured for a container?
  phrasing_ops: 9
  slug: whats-up-docker-containers-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Real-time Server-Sent Events (SSE) stream.
  name: What's Up Docker Events API
  phrasing_intents:
  - id: getEvents
    intent: Subscribe to server-sent events
    question: How do I stream Whats-Up-Docker events in real time?
  phrasing_ops: 1
  slug: whats-up-docker-events-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Application logs and diagnostics.
  name: What's Up Docker Logs API
  phrasing_intents:
  - id: getLog
    intent: Get the monitoring log
    question: Where can I see the monitoring log?
  phrasing_ops: 1
  slug: whats-up-docker-logs-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Inspect and manage container registries.
  name: What's Up Docker Registries API
  phrasing_intents:
  - id: postApiRegistriesByNameEvents
    intent: Receive registry push notifications
    question: How do I send a registry push notification to a watched repository?
  - id: getRegistries
    intent: List monitored registries
    question: Which registries are monitored?
  - id: getRegistry
    intent: Get a monitored registry
    question: What are the details of one monitored registry?
  phrasing_ops: 3
  slug: whats-up-docker-registries-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Server configuration and status.
  name: What's Up Docker Server API
  phrasing_intents:
  - id: getServer
    intent: Get the Whats-Up-Docker server configuration
    question: What configuration is the Whats-Up-Docker server running with?
  phrasing_ops: 1
  slug: whats-up-docker-server-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Persistent storage management and inspection.
  name: What's Up Docker Store API
  phrasing_intents:
  - id: getStore
    intent: Get the store configuration
    question: What is the current store configuration?
  phrasing_ops: 1
  slug: whats-up-docker-store-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Inspect and manually execute notification and action triggers.
  name: What's Up Docker Triggers API
  phrasing_intents:
  - id: getTriggers
    intent: List all triggers
    question: What triggers are configured in Whats Up Docker?
  - id: getTrigger
    intent: Get a trigger
    question: How do I look up one trigger by type and name?
  - id: runTrigger
    intent: Run a trigger manually
    question: Can I fire a trigger manually instead of waiting for its condition?
  phrasing_ops: 3
  slug: whats-up-docker-triggers-api
- baseURL: http://localhost:3000
  baseurl_source: spec
  description: Inspect and manage container watchers.
  name: What's Up Docker Watchers API
  phrasing_intents:
  - id: getWatchers
    intent: List all container watchers
    question: Which containers are currently being watched?
  - id: getWatcher
    intent: Get a specific container watcher
    question: How do I check the settings of one watched container?
  phrasing_ops: 2
  slug: whats-up-docker-watchers-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/whats-up-docker/capabilities/whats-up-docker-capability-edges.yml
  title: What's Up Docker Business Capability Map
  type: CapabilityMap
  url: capabilities/whats-up-docker-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/whats-up-docker/rules/whats-up-docker-rules.yml
  title: ''
  type: Spectral
  url: rules/whats-up-docker-rules.yml
- group: design
  href: https://artifacts.apis.io/whats-up-docker/json-ld/whats-up-docker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whats-up-docker-context.jsonld
- group: design
  href: https://artifacts.apis.io/whats-up-docker/vocabulary/whats-up-docker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whats-up-docker-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whats-up-docker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whats-up-docker/data-model/whats-up-docker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whats-up-docker-data-model.yml
- group: design
  href: https://artifacts.apis.io/whats-up-docker/errors/whats-up-docker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whats-up-docker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whats-up-docker/conformance/whats-up-docker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whats-up-docker-conformance.yml
- group: other
  href: https://artifacts.apis.io/whats-up-docker/hosts/whats-up-docker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whats-up-docker-hosts.yml
- group: other
  href: https://artifacts.apis.io/whats-up-docker/vendors/whats-up-docker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whats-up-docker-vendors.yml
- group: auth
  href: https://artifacts.apis.io/whats-up-docker/security/whats-up-docker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whats-up-docker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getwud.app/
- group: docs
  title: ''
  type: Documentation
  url: https://getwud.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://getwud.app/docs/api/reference/wud-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://getwud.app/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getwud
coverage:
  checked: '2026-10-28'
  detail: Provider's documentation only offers a generic self‑hosted OpenAPI spec without a base URL, none of which belongs to the hosted service.
  evidence:
  - status: 200
    url: https://getwud.app/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: WUD – What's up Docker? is an open‑source tool that continuously monitors containers across Docker, Kubernetes and other orchestrators, detects new image versions, and can notify or automatically trigger updates. It offers a lightweight, configurable watcher, supports multiple registries, provides a REST API, and can be run as a Docker container. The project is maintained by the WUD community and hosted on GitHub.
image: https://getwud.app/img/wud-logo-512.png
jsonld:
- class_count: 4
  name: Whats Up Docker Context
  property_count: 33
  slug: whats-up-docker-context
layout: provider
modified: '2026-10-28'
name: What's Up Docker
nav: Providers
network: true
overview: 'What''s Up Docker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including App API, Authentication API, Containers API, and 8 more. Tagged areas include Company, Container Management, Docker, Kubernetes, and Open Source.


  The What''s Up Docker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  What''s Up Docker''s developer surface includes documentation, API reference, getting-started guide, and 13 more developer resources.'
plans:
- name: What's Up Docker Plans Pricing
  plan_count: 0
  slug: whats-up-docker-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: What's Up Docker Rate Limits
  slug: whats-up-docker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: What's Up Docker API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: whats-up-docker-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.38
  coverage:
    artifact_dirs: 31
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 43.5
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whats-up-docker/whats-up-docker-2026-11-03T150140.png
security:
- kind: authentication
  name: What's Up Docker Authentication
  slug: whats-up-docker-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: What's Up Docker Domain Security
  slug: whats-up-docker-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: authentication
  slug: whats-up-docker-authentication
  url: https://artifacts.apis.io/whats-up-docker/skills/whats-up-docker-authentication.md
- name: container-management
  slug: whats-up-docker-container-management
  url: https://artifacts.apis.io/whats-up-docker/skills/whats-up-docker-container-management.md
slug: whats-up-docker
tags:
- Company
- Container Management
- Docker
- Kubernetes
- Open Source
- Automation
website: https://getwud.app/
---
