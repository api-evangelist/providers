---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Quix Agentic Access
  operation_count: 16
  slug: quix-agentic-access
  summary_line: 16 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://reader-{environmentId}.cloud.quix.io/hub
  baseurl_source: declared
  description: Subscribe to live parameter data, events, definitions, active streams, topic metrics, and raw packages from Quix topics in real time over a Microsoft SignalR hub (WebSockets, with Long Polling fallbac
  name: Quix Streaming Reader API (Real-time)
  slug: streaming-reader-api
- description: Apache 2.0 open source Python library (pip install quixstreams) for building containerized stream-processing applications on Apache Kafka, using a declarative StreamingDataFrame and an Application run
  name: Quix Streams (Open Source)
  slug: quix-streams-oss
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Declare parameter and event metadata for a stream (Streaming Writer API).
  name: Quix Definitions API
  slug: quix-definitions-api
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Manage and monitor service deployments (Portal API).
  name: Quix Deployments API
  slug: quix-deployments-api
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Publish discrete events into a stream (Streaming Writer API).
  name: Quix Event Data API
  slug: quix-event-data-api
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Publish time-series parameter data into a stream (Streaming Writer API).
  name: Quix Parameter Data API
  slug: quix-parameter-data-api
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Create and close streams within a topic (Streaming Writer API).
  name: Quix Streams API
  slug: quix-streams-api
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Manage Kafka topics in a workspace (Portal API).
  name: Quix Topics API
  slug: quix-topics-api
- baseURL: https://writer-{environmentId}.cloud.quix.io
  baseurl_source: declared
  description: Manage Quix Cloud workspaces / environments (Portal API).
  name: Quix Workspaces API
  slug: quix-workspaces-api
artifact_total: 25
asyncapis:
- description: AsyncAPI 2.6 description of the Quix **Streaming Reader API**, a real-time, bidirectional surface delivered over a **Microsoft SignalR hub**. SignalR negotiates the best available transport and, for t
  name: Quix Streaming Reader API (SignalR / WebSocket)
  slug: quix-asyncapi
collections:
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions API
  slug: open-quix-definitions-api
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions Deployments API
  slug: open-quix-deployments-api
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions Event Data API
  slug: open-quix-event-data-api
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions Parameter Data API
  slug: open-quix-parameter-data-api
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions Streams API
  slug: open-quix-streams-api
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions Topics API
  slug: open-quix-topics-api
- collection_type: open
  name: Quix Cloud HTTP APIs Definitions Workspaces API
  slug: open-quix-workspaces-api
- collection_type: open
  name: Quix Cloud HTTP APIs
  slug: open-quix
common:
- group: agent
  href: https://artifacts.apis.io/quix/agentic-access/quix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quix/security/quix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quix/authentication/quix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quix-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quixio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quix
- group: company
  title: ''
  type: Website
  url: https://quix.io/
- group: docs
  title: ''
  type: Documentation
  url: https://quix.io/docs/
- group: commercial
  href: https://artifacts.apis.io/quix/plans/quix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quix/rate-limits/quix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quix/finops/quix-finops.yml
  title: ''
  type: FinOps
  url: finops/quix-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://quix.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/quixio/webinar-AI
created: '2026-06-21'
description: Quix is a Python-native stream-processing platform for real-time data and ML. It pairs Quix Streams - an open source (Apache 2.0) Python library for building containerized stream-processing applications on Apache Kafka - with Quix Cloud, a fully managed platform offering managed Kafka, Kubernetes deployments, and a set of HTTP and SignalR/WebSocket APIs for writing data in, reading data out in real time, and managing workspaces, topics, and deployments.
finops:
- has_sources: true
  method: generated
  name: Quix Finops
  primary_unit: ''
  service_category: Analytics
  slug: quix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quix.png
layout: provider
modified: '2026-06-21'
name: Quix
nav: Providers
network: true
overview: 'Quix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Streaming Reader API (Real-time), Definitions API, Deployments API, and 6 more. Tagged areas include Stream Processing, Real-Time, Kafka, Python, and Streaming Data.


  The Quix catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Quix''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Quix Plans Pricing
  plan_count: 4
  slug: quix-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Quix Rate Limits
  slug: quix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 37
  extends:
  - spectral:asyncapi
  name: Quix — asyncapi rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: quix-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quix/quix-2026-08-17T081431.png
security:
- kind: authentication
  name: Quix Authentication
  slug: quix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quix Domain Security
  slug: quix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quix
tags:
- Stream Processing
- Real-Time
- Kafka
- Python
- Streaming Data
website: https://quix.io/
---
