---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 253
  human_in_the_loop: 17
  name: StreamSets Agentic Access
  operation_count: 561
  slug: streamsets-agentic-access
  summary_line: 561 operations · 253 acting · 17 human-in-the-loop
api_count: 24
apis:
- description: 'REST API for IBM StreamSets Control Hub — the cloud-native control plane for designing, deploying, orchestrating, and monitoring StreamSets data pipelines and jobs across engines. Programmatic access '
  name: StreamSets Control Hub API
  slug: streamsets-control-hub-api
- baseURL: https://na01.hub.streamsets.com/notification/rest
  baseurl_source: declared
  description: The alerts API from StreamSets — 7 operation(s) for alerts.
  name: StreamSets Alerts API
  slug: streamsets-alerts-api
- baseURL: https://na01.hub.streamsets.com/notification/rest
  baseurl_source: declared
  description: The bannedEmails API from StreamSets — 3 operation(s) for bannedemails.
  name: StreamSets Banned Emails API
  slug: streamsets-bannedemails-api
- baseURL: https://na01.hub.streamsets.com/connection/rest
  baseurl_source: declared
  description: The connection API from StreamSets — 7 operation(s) for connection.
  name: StreamSets Connection API
  slug: streamsets-connection-api
- baseURL: https://na01.hub.streamsets.com/connection/rest
  baseurl_source: declared
  description: The connections API from StreamSets — 11 operation(s) for connections.
  name: StreamSets Connections API
  slug: streamsets-connections-api
- baseURL: https://na01.hub.streamsets.com/provisioning/rest
  baseurl_source: declared
  description: The csp API from StreamSets — 100 operation(s) for csp.
  name: StreamSets Csp API
  slug: streamsets-csp-api
- baseURL: https://na01.hub.streamsets.com/notification/rest
  baseurl_source: declared
  description: The el API from StreamSets — 3 operation(s) for el.
  name: StreamSets El API
  slug: streamsets-el-api
- baseURL: https://na01.hub.streamsets.com/notification/rest
  baseurl_source: declared
  description: The events API from StreamSets — 3 operation(s) for events.
  name: StreamSets Events API
  slug: streamsets-events-api
- baseURL: https://na01.hub.streamsets.com/notification/rest
  baseurl_source: declared
  description: The eventsubs API from StreamSets — 9 operation(s) for eventsubs.
  name: StreamSets Eventsubs API
  slug: streamsets-eventsubs-api
- baseURL: https://na01.hub.streamsets.com/notification/rest
  baseurl_source: declared
  description: The externalActions API from StreamSets — 3 operation(s) for externalactions.
  name: StreamSets External Actions API
  slug: streamsets-externalactions-api
- baseURL: https://na01.hub.streamsets.com/jobrunner/rest
  baseurl_source: declared
  description: The jobRunner API from StreamSets — 99 operation(s) for jobrunner.
  name: StreamSets Job Runner API
  slug: streamsets-jobrunner-api
- baseURL: https://na01.hub.streamsets.com/provisioning/rest
  baseurl_source: declared
  description: The legacy API from StreamSets — 27 operation(s) for legacy.
  name: StreamSets Legacy API
  slug: streamsets-legacy-api
- baseURL: https://na01.hub.streamsets.com/messaging/rest
  baseurl_source: declared
  description: The messaging API from StreamSets — 9 operation(s) for messaging.
  name: StreamSets Messaging API
  slug: streamsets-messaging-api
- baseURL: https://na01.hub.streamsets.com/pipelinestore/rest
  baseurl_source: declared
  description: The pipelineStore API from StreamSets — 54 operation(s) for pipelinestore.
  name: StreamSets Pipeline Store API
  slug: streamsets-pipelinestore-api
- baseURL: https://na01.hub.streamsets.com/scheduler/rest
  baseurl_source: declared
  description: The scheduler API from StreamSets — 10 operation(s) for scheduler.
  name: StreamSets Scheduler API
  slug: streamsets-scheduler-api
- baseURL: https://na01.hub.streamsets.com/security/rest
  baseurl_source: declared
  description: The security API from StreamSets — 63 operation(s) for security.
  name: StreamSets Security API
  slug: streamsets-security-api
- baseURL: https://na01.hub.streamsets.com/sequencing/rest
  baseurl_source: declared
  description: The sequencing API from StreamSets — 22 operation(s) for sequencing.
  name: StreamSets Sequencing API
  slug: streamsets-sequencing-api
- baseURL: https://na01.hub.streamsets.com/sla/rest
  baseurl_source: declared
  description: The sla API from StreamSets — 12 operation(s) for sla.
  name: StreamSets Sla API
  slug: streamsets-sla-api
- baseURL: https://na01.hub.streamsets.com/topology/rest
  baseurl_source: declared
  description: The topologies API from StreamSets — 19 operation(s) for topologies.
  name: StreamSets Topologies API
  slug: streamsets-topologies-api
- baseURL: https://na01.hub.streamsets.com/timeseries/rest
  baseurl_source: declared
  description: The Time Series API from StreamSets — 6 operation(s) for time series.
  name: StreamSets Time Series API
  slug: streamsets-time-series-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/streamsets/capabilities/streamsets-capability-edges.yml
  title: StreamSets Business Capability Map
  type: CapabilityMap
  url: capabilities/streamsets-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/streamsets/llms/streamsets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamsets-llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ibm.com/search?q=getting%20started
- group: agent
  href: https://artifacts.apis.io/streamsets/agentic-access/streamsets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamsets-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/streamsets/plans/streamsets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamsets-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streamsets/rules/streamsets-rules.yml
  title: ''
  type: Spectral
  url: rules/streamsets-rules.yml
- group: design
  href: https://artifacts.apis.io/streamsets/vocabulary/streamsets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streamsets-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/streamsets/data-model/streamsets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streamsets-data-model.yml
- group: design
  href: https://artifacts.apis.io/streamsets/errors/streamsets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streamsets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streamsets/conformance/streamsets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamsets-conformance.yml
- group: auth
  href: https://artifacts.apis.io/streamsets/well-known/streamsets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/streamsets-security.txt
- group: agent
  href: https://artifacts.apis.io/streamsets/well-known/streamsets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streamsets-well-known.yml
- group: other
  href: https://artifacts.apis.io/streamsets/hosts/streamsets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streamsets-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamsets/vendors/streamsets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streamsets-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IBM
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/streamsets/security/streamsets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/streamsets-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ibm.com/trust/security-psirt
- group: auth
  href: https://artifacts.apis.io/streamsets/security/streamsets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamsets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/streamsets
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ibm.com/products/streamsets
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/streamsets
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/streamsets/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/support
- group: start
  title: ''
  type: SignUp
  url: https://cloud.streamsets.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.streamsets.com/
- group: build
  href: https://artifacts.apis.io/streamsets/packages/streamsets-packages.yml
  title: ''
  type: Packages
  url: packages/streamsets-packages.yml
- group: build
  href: https://artifacts.apis.io/streamsets/packages/streamsets-packages.yml
  title: ''
  type: SDKs
  url: packages/streamsets-packages.yml
- group: design
  href: https://artifacts.apis.io/streamsets/lifecycle/streamsets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/streamsets-lifecycle.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/us-en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/legal
created: '2026-07-17'
description: StreamSets, now part of IBM, is a DataOps platform for building, running, and operating smart data pipelines for streaming, batch, and change-data-capture workloads across hybrid and multi-cloud environments. Its flagship products — Control Hub (the cloud-native control plane), Data Collector, and Transformer — let data engineers design pipelines once and run them anywhere, with drift detection that keeps pipelines resilient as schemas and infrastructure change. StreamSets exposes a Control Hub REST API and an official Python SDK so teams can automate pipeline design, deployment, job orchestration, and monitoring as code. Originally founded in 2014 and backed by Battery Ventures and DCVC, StreamSets was acquired by Software AG and is now delivered as IBM StreamSets.
image: https://www.ibm.com/products/streamsets
layout: provider
modified: '2026-11-25'
name: StreamSets
nav: Providers
network: true
overview: 'StreamSets publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Alerts API, Banned Emails API, Connection API, and 17 more. Tagged areas include Company, Data Integration, DataOps, Data Pipeline, and ETL.


  The StreamSets catalog on APIs.io includes 1 Spectral governance ruleset.


  StreamSets'' developer surface includes getting-started guide, documentation, pricing, support, signup flow, and 26 more developer resources.'
plans:
- name: StreamSets Plans Pricing
  plan_count: 3
  slug: streamsets-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: StreamSets Rate Limits
  slug: streamsets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: StreamSets API Rules
  rule_count: 34
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 12
  slug: streamsets-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 39.1
    developer_ergonomics: 41.9
    discoverability: 89.3
    operational_transparency: 33.3
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/streamsets/streamsets-2026-09-02T161011.png
security:
- kind: domain-security
  name: StreamSets Domain Security
  slug: streamsets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StreamSets Vulnerability Disclosure
  slug: streamsets-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: streamsets
tags:
- Company
- Data Integration
- DataOps
- Data Pipeline
- ETL
- Streaming Data
- Change Data Capture
- Data Engineering
website: https://www.ibm.com/products/streamsets
---
