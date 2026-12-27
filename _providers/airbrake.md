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
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Airbrake Agentic Access
  operation_count: 27
  slug: airbrake-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- description: REST API for submitting error notices, managing projects, tracking deployments, querying notices and groups, and uploading source maps. Authentication uses project keys, user keys, or time-limited use
  name: Airbrake API
  slug: api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Activities API from Airbrake — 2 operation(s) for activities.
  name: Airbrake Activities API
  phrasing_intents:
  - id: listActivities
    intent: List a project's activities
    question: What has happened in my Airbrake project recently?
  - id: projectStats
    intent: Get project statistics
    question: How many errors and deploys has my project had?
  phrasing_ops: 2
  slug: airbrake-activities-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Deploys API from Airbrake — 2 operation(s) for deploys.
  name: Airbrake Deploys API
  phrasing_intents:
  - id: listDeploys
    intent: List deploys for a project
    question: What deploys have been recorded for my project?
  - id: createDeploy
    intent: Record a deploy for a project
    question: How do I record a new deployment in Airbrake?
  - id: showDeploy
    intent: Get one deploy for a project
    question: How do I look up a single deploy in a project?
  phrasing_ops: 3
  slug: airbrake-deploys-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Groups API from Airbrake — 6 operation(s) for groups.
  name: Airbrake Groups API
  phrasing_intents:
  - id: listAllGroups
    intent: List error groups across all projects
    question: Which error groups are showing up across all my Airbrake projects?
  - id: listGroups
    intent: List error groups in a project
    question: How do I see the grouped errors in one project?
  - id: showGroup
    intent: Show one error group
    question: What details are in a single grouped error?
  - id: deleteGroup
    intent: Delete an error group
    question: Can I delete a grouped error so it stops appearing?
  - id: muteGroup
    intent: Mute an error group
    question: Can I silence a grouped error so it stops alerting?
  - id: unmuteGroup
    intent: Unmute an error group
    question: Can I turn alerts back on for a muted error group?
  - id: groupStats
    intent: Get statistics for an error group
    question: How many times has a grouped error occurred?
  phrasing_ops: 7
  slug: airbrake-groups-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The iOS Crash Reports API from Airbrake — 1 operation(s) for ios crash reports.
  name: Airbrake iOS Crash Reports API
  phrasing_intents:
  - id: createIosReport
    intent: Report an iOS crash
    question: How do I send an iOS crash report to Airbrake?
  phrasing_ops: 1
  slug: airbrake-ios-crash-reports-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Notices API from Airbrake — 3 operation(s) for notices.
  name: Airbrake Notices API
  phrasing_intents:
  - id: createNotice
    intent: Report an error occurrence
    question: How do I send an error occurrence to Airbrake?
  - id: listNotices
    intent: List error occurrences in a group
    question: Which error occurrences are in a particular error group?
  - id: showNoticeStatus
    intent: Check an error occurrence's status
    question: Has a specific error occurrence been processed yet?
  phrasing_ops: 3
  slug: airbrake-notices-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Performance API from Airbrake — 4 operation(s) for performance.
  name: Airbrake Performance API
  phrasing_intents:
  - id: putRoutesStats
    intent: Submit route performance stats
    question: How do I send route performance metrics to Airbrake?
  - id: putRoutesBreakdowns
    intent: Submit routes execution breakdowns
    question: Can I send an execution breakdown of every route in my app?
  - id: putQueriesStats
    intent: Submit database query stats
    question: How do I send database query performance metrics?
  - id: putQueuesStats
    intent: Submit queue performance stats
    question: How do I send queue performance metrics?
  phrasing_ops: 4
  slug: airbrake-performance-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Projects API from Airbrake — 2 operation(s) for projects.
  name: Airbrake Projects API
  phrasing_intents:
  - id: listProjects
    intent: List error monitoring projects
    question: Which projects are set up in my Airbrake account?
  - id: showProject
    intent: Show an error monitoring project
    question: What are the settings of one project?
  phrasing_ops: 2
  slug: airbrake-projects-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Sessions API from Airbrake — 1 operation(s) for sessions.
  name: Airbrake Sessions API
  phrasing_intents:
  - id: createSession
    intent: Create a user token for login
    question: How do I generate a user token to log in to Airbrake?
  phrasing_ops: 1
  slug: airbrake-sessions-api
- baseURL: https://api.airbrake.io/api/v4
  baseurl_source: declared
  description: The Source Maps API from Airbrake — 2 operation(s) for source maps.
  name: Airbrake Source Maps API
  phrasing_intents:
  - id: listSourceMaps
    intent: List source maps for a project
    question: Which source maps are uploaded to my project?
  - id: createSourceMap
    intent: Upload a source map
    question: How do I upload a source map so errors can be minified?
  - id: showSourceMap
    intent: Get one source map
    question: What are the details of a single source map?
  - id: deleteSourceMap
    intent: Delete a source map
    question: How do I remove a source map from a project?
  phrasing_ops: 4
  slug: airbrake-source-maps-api
artifact_total: 24
collections:
- collection_type: open
  name: Airbrake REST Activities API
  slug: open-airbrake-activities-api
- collection_type: open
  name: Airbrake REST Activities Deploys API
  slug: open-airbrake-deploys-api
- collection_type: open
  name: Airbrake REST Activities Groups API
  slug: open-airbrake-groups-api
- collection_type: open
  name: Airbrake REST Activities iOS Crash Reports API
  slug: open-airbrake-ios-crash-reports-api
- collection_type: open
  name: Airbrake REST Activities Notices API
  slug: open-airbrake-notices-api
- collection_type: open
  name: Airbrake REST Activities Performance API
  slug: open-airbrake-performance-api
- collection_type: open
  name: Airbrake REST Activities Projects API
  slug: open-airbrake-projects-api
- collection_type: open
  name: Airbrake REST Activities Sessions API
  slug: open-airbrake-sessions-api
- collection_type: open
  name: Airbrake REST Activities Source Maps API
  slug: open-airbrake-source-maps-api
- collection_type: open
  name: Airbrake REST API
  slug: open-airbrake
common:
- group: other
  href: https://artifacts.apis.io/airbrake/capabilities/airbrake-capability-edges.yml
  title: Airbrake Business Capability Map
  type: CapabilityMap
  url: capabilities/airbrake-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/airbrake/agentic-access/airbrake-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airbrake-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airbrake/security/airbrake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airbrake-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airbrake/authentication/airbrake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airbrake-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airbrake
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airbrake-io
- group: company
  title: ''
  type: Website
  url: https://www.airbrake.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airbrake.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airbrake.io/pricing
- group: start
  title: ''
  type: Signup
  url: https://airbrake.io/account/new
created: '2026-05-11'
description: Airbrake is an error monitoring and application performance management platform that captures exceptions, deployments, and performance traces across web, mobile, and backend applications using language-specific notifier libraries. The platform aggregates errors with smart grouping, routing alerts to engineering teams, and provides deploy tracking and source map management for stack trace deminification. The Airbrake REST API exposes error notices, projects, deployments, and groups using query parameter API keys.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airbrake.png
layout: provider
modified: '2026-05-11'
name: Airbrake
nav: Providers
network: true
overview: 'Airbrake publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activities API, Deploys API, Groups API, and 7 more. Tagged areas include Error Monitoring, Application Performance Monitoring, Observability, DevOps, and Logging.


  The Airbrake catalog on APIs.io includes 1 Spectral governance ruleset.


  Airbrake''s developer surface includes authentication, documentation, pricing, signup flow, and 6 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Airbrake API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: airbrake-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airbrake/airbrake-2026-06-20T171417.png
security:
- kind: authentication
  name: Airbrake Authentication
  slug: airbrake-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Airbrake Domain Security
  slug: airbrake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airbrake
tags:
- Error Monitoring
- Application Performance Monitoring
- Observability
- DevOps
- Logging
- Exception Tracking
website: https://www.airbrake.io
---
