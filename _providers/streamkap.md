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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Streamkap Agentic Access
  operation_count: 32
  slug: streamkap-agentic-access
  summary_line: 32 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Obtain and refresh access tokens and manage credentials.
  name: Streamkap Authentication API
  slug: streamkap-authentication-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Discover available connector types.
  name: Streamkap Connectors API
  slug: streamkap-connectors-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Configure and manage sink destinations.
  name: Streamkap Destinations API
  slug: streamkap-destinations-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Manage Kafka users and permissions.
  name: Streamkap Kafka Access API
  slug: streamkap-kafka-access-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Manage CDC pipelines and their lifecycle.
  name: Streamkap Pipelines API
  slug: streamkap-pipelines-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Configure source connectors and snapshots.
  name: Streamkap Sources API
  slug: streamkap-sources-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Create and manage resource tags.
  name: Streamkap Tags API
  slug: streamkap-tags-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Manage underlying Kafka topics.
  name: Streamkap Topics API
  slug: streamkap-topics-api
- baseURL: https://api.streamkap.com/api
  baseurl_source: declared
  description: Deploy and manage in-stream transforms.
  name: Streamkap Transforms API
  slug: streamkap-transforms-api
artifact_total: 28
collections:
- collection_type: open
  name: Streamkap Authentication API
  slug: open-streamkap-authentication-api
- collection_type: open
  name: Streamkap Authentication Connectors API
  slug: open-streamkap-connectors-api
- collection_type: open
  name: Streamkap Authentication Destinations API
  slug: open-streamkap-destinations-api
- collection_type: open
  name: Streamkap Authentication Kafka Access API
  slug: open-streamkap-kafka-access-api
- collection_type: open
  name: Streamkap Authentication Pipelines API
  slug: open-streamkap-pipelines-api
- collection_type: open
  name: Streamkap Authentication Sources API
  slug: open-streamkap-sources-api
- collection_type: open
  name: Streamkap Authentication Tags API
  slug: open-streamkap-tags-api
- collection_type: open
  name: Streamkap Authentication Topics API
  slug: open-streamkap-topics-api
- collection_type: open
  name: Streamkap Authentication Transforms API
  slug: open-streamkap-transforms-api
- collection_type: open
  name: Streamkap API
  slug: open-streamkap
common:
- group: other
  href: https://artifacts.apis.io/streamkap/capabilities/streamkap-capability-edges.yml
  title: Streamkap Business Capability Map
  type: CapabilityMap
  url: capabilities/streamkap-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://streamkap.com/blog
- group: other
  href: https://artifacts.apis.io/streamkap/a2a/streamkap-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/streamkap-a2a.yml
- group: agent
  href: https://artifacts.apis.io/streamkap/agentic-access/streamkap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamkap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/streamkap/security/streamkap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/streamkap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/streamkap/security/streamkap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamkap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/streamkap/authentication/streamkap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamkap-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streamkap-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/streamkap
- group: company
  title: ''
  type: Website
  url: https://streamkap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.streamkap.com
- group: commercial
  href: https://artifacts.apis.io/streamkap/plans/streamkap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamkap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/streamkap/rate-limits/streamkap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/streamkap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/streamkap/finops/streamkap-finops.yml
  title: ''
  type: FinOps
  url: finops/streamkap-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/streamkap-com/streamkap-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://streamkap.com/.well-known/agent-skills/index.json
created: '2026-07-01'
description: Streamkap is a real-time streaming ETL and change data capture (CDC) platform built on Apache Kafka and Apache Flink. It streams data from operational databases (PostgreSQL, MySQL, MongoDB, SQL Server, Oracle) to cloud warehouses, lakes, and other destinations with sub-second latency, and its REST API lets teams provision and operate sources, destinations, pipelines, transforms, and Kafka access programmatically.
finops:
- has_sources: true
  method: generated
  name: Streamkap Finops
  primary_unit: ''
  service_category: Analytics
  slug: streamkap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.streamkap.com over HTTP.
  name: Streamkap MCP Server
  slug: streamkap
modified: '2026-10-06'
name: Streamkap
nav: Providers
network: true
overview: 'Streamkap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Connectors API, Destinations API, and 6 more. Tagged areas include Streaming, ETL, Change Data Capture, Kafka, and Flink.


  The Streamkap catalog on APIs.io includes 1 Spectral governance ruleset.


  Streamkap''s developer surface includes engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Streamkap Plans Pricing
  plan_count: 4
  slug: streamkap-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Streamkap Rate Limits
  slug: streamkap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Streamkap API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: streamkap-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.1
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 2.0
    developer_ergonomics: 30.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 19.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/streamkap/streamkap-2026-09-02T161001.png
security:
- kind: authentication
  name: Streamkap Authentication
  slug: streamkap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Streamkap Domain Security
  slug: streamkap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Streamkap Trust Center
  slug: streamkap-trust-center
  summary_line: SOC 2, ISO 27001
slug: streamkap
tags:
- Streaming
- ETL
- Change Data Capture
- Kafka
- Flink
- Data Integration
- Real-Time
- A2A
website: https://streamkap.com/
---
