---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: partial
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 3
  name: Unleash Live Agentic Access
  operation_count: 52
  slug: unleashlive-agentic-access
  summary_line: 52 operations · 26 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Media Drive is a GraphQL-based API for managing files, folders and media assets, with queries for reading media items and mutations to create, update, move, rename or delete them. All operations are P
  name: Unleash Live Media Drive API
  slug: unleash-live-media-drive-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Retrieve AI-generated analytics data.
  name: Unleash Live Analytics API
  slug: unleashlive-analytics-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Read AI and human annotations attached to Media Drive items, and the annotation sets that group them.
  name: Unleash Live Annotations API
  slug: unleashlive-annotations-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Retrieve and manage drone flight log files.
  name: Unleash Live Flight Logs API
  slug: unleashlive-flight-logs-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Manage jobs — high-level containers that group tasks.
  name: Unleash Live Jobs API
  slug: unleashlive-jobs-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Create and manage UAV flight missions.
  name: Unleash Live Missions API
  slug: unleashlive-missions-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Manage individual units of work within jobs.
  name: Unleash Live Tasks API
  slug: unleashlive-tasks-api
- baseURL: https://api.unleashlive.com
  baseurl_source: declared
  description: Start, stop, and observe live video streams; manage channels that group devices for sharing; mint WebRTC tokens and external-stream JWTs.
  name: Unleash Live Live Streams API
  slug: unleashlive-live-streams-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/unleashlive/agentic-access/unleashlive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unleashlive-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/rules/unleashlive-rules.yml
  title: ''
  type: Spectral
  url: rules/unleashlive-rules.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/json-ld/unleashlive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unleashlive-context.jsonld
- group: design
  href: https://artifacts.apis.io/unleashlive/vocabulary/unleashlive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unleashlive-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unleashlive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/data-model/unleashlive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unleashlive-data-model.yml
- group: build
  href: https://artifacts.apis.io/unleashlive/cli/unleashlive-cli.yml
  title: ''
  type: CLI
  url: cli/unleashlive-cli.yml
- group: operate
  href: https://artifacts.apis.io/unleashlive/changelog/unleashlive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unleashlive-changelog.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/conventions/unleashlive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unleashlive-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unleashlive/authentication/unleashlive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unleashlive-authentication.yml
- group: operate
  href: https://artifacts.apis.io/unleashlive/lifecycle/unleashlive-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/unleashlive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/lifecycle/unleashlive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unleashlive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/errors/unleashlive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unleashlive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unleashlive/conformance/unleashlive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unleashlive-conformance.yml
- group: other
  href: https://artifacts.apis.io/unleashlive/overlays/unleashlive-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unleashlive-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unleashlive/llms/unleashlive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unleashlive-llms.txt
- group: other
  href: https://artifacts.apis.io/unleashlive/hosts/unleashlive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unleashlive-hosts.yml
- group: build
  href: https://artifacts.apis.io/unleashlive/integrations/unleashlive-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unleashlive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unleashlive/vendors/unleashlive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unleashlive-vendors.yml
- group: build
  href: https://artifacts.apis.io/unleashlive/packages/unleashlive-packages.yml
  title: ''
  type: SDKs
  url: packages/unleashlive-packages.yml
- group: build
  href: https://artifacts.apis.io/unleashlive/packages/unleashlive-packages.yml
  title: ''
  type: Packages
  url: packages/unleashlive-packages.yml
- group: auth
  href: https://artifacts.apis.io/unleashlive/security/unleashlive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unleashlive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unleashlive.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.unleashlive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unleashlive.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.unleashlive.com/api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unleashlive.com/api-documentation/authentication/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.unleashlive.com/
- group: operate
  title: ''
  type: Support
  url: https://unleashlive.com/company/contact/
- group: company
  title: ''
  type: Blog
  url: https://unleashlive.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://unleashlive.com/releases/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unleashlive
- group: build
  title: ''
  type: CodeSamples
  url: https://github.com/unleashlive/samples
- group: start
  title: ''
  type: Login
  url: https://cloud.unleashlive.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unleashlive.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unleashlive.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unleash-live/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@unleashlive
- group: other
  title: ''
  type: X
  url: https://x.com/unleashlive
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/unleashlive
created: '2026-12-24'
description: Unleash Live (Unleash Live Pty Ltd, Australia) is a computer vision platform for infrastructure operators. It brings drone, dock, fixed-camera, live-video, RGB and thermal visual data together in one system and deploys AI analytics at enterprise scale across energy, mining, oil and gas, and transport. Its products are Orb for automated inspections, Prism for continuous site monitoring, Mobius for building custom computer vision AI Apps, and a library of ready-made AI Apps. Developers get documented APIs for Media Drive, Missions, Flight Logs, Analytics and Jobs & Tasks, plus a Stream CLI that connects RTMP/RTSP streams for real-time analysis.
image: https://unleashlive.com/og-default.png
json_schemas:
- name: Annotation
  property_count: 24
  slug: unleashlive-annotation
- name: AnnotationSetMeta
  property_count: 6
  slug: unleashlive-annotation-set-meta
- name: AnnotationSummaryRow
  property_count: 8
  slug: unleashlive-annotation-summary-row
- name: FlightLogFile
  property_count: 21
  slug: unleashlive-flight-log-file
- name: MissionPoint
  property_count: 14
  slug: unleashlive-mission-point
- name: Mission
  property_count: 17
  slug: unleashlive-mission
jsonld:
- class_count: 16
  name: Unleashlive Context
  property_count: 97
  slug: unleashlive-context
layout: provider
modified: '2026-12-24'
name: Unleash Live
nav: Providers
network: true
overview: 'Unleash Live publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Analytics API, Annotations API, Flight Logs API, and 5 more. Tagged areas include Company, Computer Vision, Artificial Intelligence, Drones, and Video Analytics.


  The Unleash Live catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unleash Live''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: Unleash Live Plans Pricing
  plan_count: 0
  slug: unleashlive-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Unleash Live Rate Limits
  slug: unleashlive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Unleash Live API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: unleashlive-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 13.2
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.61
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unleash Live Authentication
  slug: unleashlive-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Unleash Live Domain Security
  slug: unleashlive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: dispatch-inspection-job
  slug: unleashlive-dispatch-inspection-job
  url: https://artifacts.apis.io/unleashlive/skills/unleashlive-dispatch-inspection-job.md
- name: export-flight-logs
  slug: unleashlive-export-flight-logs
  url: https://artifacts.apis.io/unleashlive/skills/unleashlive-export-flight-logs.md
- name: plan-drone-mission
  slug: unleashlive-plan-drone-mission
  url: https://artifacts.apis.io/unleashlive/skills/unleashlive-plan-drone-mission.md
- name: pull-analytics-data
  slug: unleashlive-pull-analytics-data
  url: https://artifacts.apis.io/unleashlive/skills/unleashlive-pull-analytics-data.md
- name: restream-live-video
  slug: unleashlive-restream-live-video
  url: https://artifacts.apis.io/unleashlive/skills/unleashlive-restream-live-video.md
slug: unleashlive
tags:
- Company
- Computer Vision
- Artificial Intelligence
- Drones
- Video Analytics
- Infrastructure Inspection
- Energy
- Mining
website: https://unleashlive.com/
---
