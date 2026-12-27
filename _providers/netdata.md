---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Netdata Agentic Access
  operation_count: 7
  slug: netdata-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.netdata.cloud
  baseurl_source: declared
  description: Everything related to alerts
  name: Netdata Alerts API
  phrasing_intents:
  - id: evaluate-rrule
    intent: Preview when a silencing rule would fire
    question: Can I test an RRule for a silencing rule before saving it?
  - id: create-silencing-rule
    intent: Silence alerts for a time window
    question: How do I silence alerts for a recurring maintenance window?
  - id: update-silencing-rule
    intent: Change an existing silencing rule
    question: Can I extend the end time of a silencing rule I already made?
  - id: get-silencing-rules
    intent: List silencing rules
    question: Which silencing rules are in effect for my space?
  - id: delete-silencing-rules
    intent: Delete silencing rules
    question: How do I permanently remove silencing rules?
  - id: get-room-alerts-misconfigured
    intent: Find misconfigured alerts for a room
    question: Why are some alerts firing too often in a room?
  phrasing_ops: 6
  slug: netdata-alerts-api
- baseURL: https://app.netdata.cloud
  baseurl_source: declared
  description: Everything related to chart instances - DO NOT USE IN NEW CODE - use contexts instead
  name: Netdata Charts API
  phrasing_intents:
  - id: post-scope-data
    intent: Query time series data for a room
    question: How do I pull time series data for a room in a space?
  phrasing_ops: 1
  slug: netdata-charts-api
artifact_total: 58
collections:
- collection_type: postman
  name: Netdata agent API
  slug: postman-netdata-agent-api
- collection_type: postman
  name: Netdata agent alerts API
  slug: postman-netdata-alerts-api
- collection_type: postman
  name: Netdata agent authentication API
  slug: postman-netdata-authentication-api
- collection_type: postman
  name: Netdata agent badges API
  slug: postman-netdata-badges-api
- collection_type: postman
  name: Netdata agent charts API
  slug: postman-netdata-charts-api
- collection_type: postman
  name: Netdata agent claiming API
  slug: postman-netdata-claiming-api
- collection_type: postman
  name: Netdata agent config API
  slug: postman-netdata-config-api
- collection_type: postman
  name: Netdata agent contexts API
  slug: postman-netdata-contexts-api
- collection_type: postman
  name: Netdata agent data API
  slug: postman-netdata-data-api
- collection_type: postman
  name: Netdata agent dyncfg API
  slug: postman-netdata-dyncfg-api
- collection_type: postman
  name: Netdata agent functions API
  slug: postman-netdata-functions-api
- collection_type: postman
  name: Netdata agent management API
  slug: postman-netdata-management-api
- collection_type: postman
  name: Netdata agent nodes API
  slug: postman-netdata-nodes-api
- collection_type: postman
  name: Netdata agent registry API
  slug: postman-netdata-registry-api
- collection_type: postman
  name: Netdata agent settings API
  slug: postman-netdata-settings-api
- collection_type: postman
  name: Netdata agent streaming API
  slug: postman-netdata-streaming-api
- collection_type: postman
  name: Netdata agent variables API
  slug: postman-netdata-variables-api
- collection_type: postman
  name: Netdata agent versions API
  slug: postman-netdata-versions-api
- collection_type: postman
  name: Netdata agent webrtc API
  slug: postman-netdata-webrtc-api
- collection_type: postman
  name: Netdata agent weights API
  slug: postman-netdata-weights-api
- collection_type: open
  name: Netdata agent API
  slug: open-netdata-agent-api
- collection_type: open
  name: Netdata agent alerts API
  slug: open-netdata-alerts-api
- collection_type: open
  name: Netdata agent authentication API
  slug: open-netdata-authentication-api
- collection_type: open
  name: Netdata agent badges API
  slug: open-netdata-badges-api
- collection_type: open
  name: Netdata agent charts API
  slug: open-netdata-charts-api
- collection_type: open
  name: Netdata agent claiming API
  slug: open-netdata-claiming-api
- collection_type: open
  name: Netdata agent config API
  slug: open-netdata-config-api
- collection_type: open
  name: Netdata agent contexts API
  slug: open-netdata-contexts-api
- collection_type: open
  name: Netdata agent data API
  slug: open-netdata-data-api
- collection_type: open
  name: Netdata agent dyncfg API
  slug: open-netdata-dyncfg-api
- collection_type: open
  name: Netdata agent functions API
  slug: open-netdata-functions-api
- collection_type: open
  name: Netdata agent management API
  slug: open-netdata-management-api
- collection_type: open
  name: Netdata agent nodes API
  slug: open-netdata-nodes-api
- collection_type: open
  name: Netdata agent registry API
  slug: open-netdata-registry-api
- collection_type: open
  name: Netdata agent settings API
  slug: open-netdata-settings-api
- collection_type: open
  name: Netdata agent streaming API
  slug: open-netdata-streaming-api
- collection_type: open
  name: Netdata agent variables API
  slug: open-netdata-variables-api
- collection_type: open
  name: Netdata agent versions API
  slug: open-netdata-versions-api
- collection_type: open
  name: Netdata agent webrtc API
  slug: open-netdata-webrtc-api
- collection_type: open
  name: Netdata agent weights API
  slug: open-netdata-weights-api
common:
- group: other
  href: https://artifacts.apis.io/netdata/capabilities/netdata-capability-edges.yml
  title: Netdata Business Capability Map
  type: CapabilityMap
  url: capabilities/netdata-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/netdata/overview
- group: agent
  href: https://artifacts.apis.io/netdata/agentic-access/netdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netdata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netdata/security/netdata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netdata-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netdata/security/netdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netdata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netdata/authentication/netdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netdata-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.netdata.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.netdata.cloud/docs/developer-and-contributor-corner/rest-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/netdata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netdata-cloud
- group: other
  title: ''
  type: X
  url: https://x.com/netdatahq
- group: company
  title: ''
  type: Blog
  url: https://www.netdata.cloud/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.netdata.cloud/docs/netdata-agent/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.netdata.cloud/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.netdata.cloud/
- group: design
  href: https://artifacts.apis.io/netdata/vocabulary/netdata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netdata-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/netdata/json-ld/netdata-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/netdata-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/netdata/plans/netdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netdata/rate-limits/netdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netdata/finops/netdata-finops.yml
  title: ''
  type: FinOps
  url: finops/netdata-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netdata/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netdata/ai-viewer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netdata/plugin-ipc
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/netdata/netdata
created: '2026-06-12'
description: Netdata is a real-time infrastructure monitoring and observability platform that collects per-second metrics from physical servers, virtual machines, cloud deployments, Kubernetes clusters, and IoT devices. It provides a REST API for querying metrics, alerts, and configuration on individual nodes (Agent API) as well as a Cloud API for programmatic access to Netdata Cloud resources including spaces, rooms, and nodes across distributed infrastructure. Authentication uses Bearer tokens generated from the Netdata Cloud account settings, with scopes controlling access to agent UI, Grafana plugin, MCP, and full API access. The platform includes AI-powered troubleshooting, role-based access control, and supports both cloud-hosted and on-premises deployments.
examples:
- key_count: 5
  name: Netdata Alerts Example
  slug: netdata-alerts-example
- key_count: 9
  name: Netdata Charts List Example
  slug: netdata-charts-list-example
- key_count: 19
  name: Netdata Data Query Example
  slug: netdata-data-query-example
- key_count: 20
  name: Netdata Node Info Example
  slug: netdata-node-info-example
finops:
- has_sources: true
  method: generated
  name: Netdata Finops
  primary_unit: ''
  service_category: Monitoring and Observability
  slug: netdata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netdata.png
json_schemas:
- name: Netdata Alert
  property_count: 13
  slug: netdata-alert
- name: Netdata Chart
  property_count: 13
  slug: netdata-chart
- name: Netdata Node
  property_count: 18
  slug: netdata-node
jsonld:
- class_count: 15
  name: Netdata Context
  property_count: 34
  slug: netdata-context
layout: provider
modified: '2026-06-12'
name: Netdata
nav: Providers
network: true
overview: 'Netdata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Alerts API and Charts API. Tagged areas include Monitoring, Observability, Infrastructure, Metrics, and Alerts.


  The Netdata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Netdata''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 19 more developer resources.'
plans:
- name: Netdata Plans Pricing
  plan_count: 3
  slug: netdata-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Netdata Rate Limits
  slug: netdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Netdata — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: netdata-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 67.6
    developer_ergonomics: 30.7
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netdata/netdata-2026-06-20T190147.png
security:
- kind: authentication
  name: Netdata Authentication
  slug: netdata-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Netdata Domain Security
  slug: netdata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Netdata Trust Center
  slug: netdata-trust-center
  summary_line: SOC 2, ISO 27001
slug: netdata
tags:
- Monitoring
- Observability
- Infrastructure
- Metrics
- Alerts
- Real-Time
- APM
- DevOps
website: https://www.netdata.cloud/
---
