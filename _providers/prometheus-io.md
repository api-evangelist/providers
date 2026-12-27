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
    agent_skills: documented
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
    operation_distinctiveness: false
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Prometheus Agentic Access
  operation_count: 57
  slug: prometheus-io-agentic-access
  summary_line: 57 operations · 14 acting
api_count: 2
apis:
- description: Remote Write is Prometheus' push protocol for shipping scraped samples to long-term storage and analysis backends (Cortex, Thanos, Mimir, VictoriaMetrics, InfluxDB, Datadog, etc.). Snappy-compressed p
  name: Prometheus Remote Write
  slug: prometheus-remote-write
- description: The text-based exposition format that every instrumented target exposes (typically on /metrics) and that the Prometheus server scrapes over HTTP. The format evolved into OpenMetrics, a CNCF Sandbox sp
  name: Prometheus Exposition Format / OpenMetrics
  slug: prometheus-exposition-format
- description: Optional OpenTelemetry Protocol metrics receiver exposed on /api/v1/otlp/v1/metrics when the Prometheus server is started with --web.enable-otlp-receiver. Accepts OTLP/HTTP protobuf payloads from Open
  name: Prometheus OTLP Metrics Receiver
  slug: prometheus-otlp-receiver
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Administrative operations for TSDB management.
  name: Prometheus Admin API
  phrasing_intents:
  - id: deleteSeriesPut
    intent: Delete time series data over a range (PUT)
    question: How do I drop old time series data from Prometheus over a time range?
  - id: deleteSeriesPost
    intent: Delete time series data over a range (POST)
    question: Is there a POST form of the series deletion endpoint?
  - id: cleanTombstonesPut
    intent: Clean tombstones from the TSDB (PUT)
    question: How do I clean up tombstones in the storage using PUT?
  - id: cleanTombstonesPost
    intent: Clean tombstones from the TSDB
    question: What does the POST form of the tombstone cleanup do?
  - id: snapshotPut
    intent: Create a TSDB snapshot (PUT)
    question: How do I take a snapshot of the storage with a PUT request?
  - id: snapshotPost
    intent: Create a TSDB snapshot
    question: Is there a POST form of the snapshot creation?
  phrasing_ops: 6
  slug: prometheus-io-admin-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Everything related to Alertmanager alerts
  name: Prometheus Alert API
  phrasing_intents:
  - id: getAlerts
    intent: List active and silenced alerts
    question: Which alerts are currently firing and which are silenced or inhibited?
  - id: postAlerts
    intent: Send new alerts to Alertmanager
    question: How do I push new alerts into Alertmanager?
  phrasing_ops: 2
  slug: prometheus-io-alert-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: The alertgroup API from Prometheus — 1 operation(s) for alertgroup.
  name: Prometheus Alertgroup API
  phrasing_intents:
  - id: getAlertGroups
    intent: List alert groups
    question: Which alert groups are firing right now?
  phrasing_ops: 1
  slug: prometheus-io-alertgroup-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Query active alerts and alertmanager discovery.
  name: Prometheus Alerts API
  phrasing_intents:
  - id: alerts
    intent: List active alerts
    question: Which alerts are firing right now?
  - id: alertmanagers
    intent: Discover Alertmanager instances
    question: Which Alertmanager instances are Prometheus discovering?
  phrasing_ops: 2
  slug: prometheus-io-alerts-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Query enabled features.
  name: Prometheus Features API
  phrasing_intents:
  - id: get-features
    intent: List Prometheus features
    question: Which features does Prometheus support?
  phrasing_ops: 1
  slug: prometheus-io-features-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: General Alertmanager operations
  name: Prometheus General API
  phrasing_intents:
  - id: getStatus
    intent: Get Alertmanager status
    question: Is my Alertmanager instance up?
  phrasing_ops: 1
  slug: prometheus-io-general-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Query label names and values.
  name: Prometheus Labels API
  phrasing_intents:
  - id: labels
    intent: List label names for a selector
    question: Which label names exist across my metrics?
  - id: labels-post
    intent: List label names for a selector (POST)
    question: Can I POST a series selector to get its label names?
  - id: label-values
    intent: List values of a label
    question: What values does a given label take?
  - id: search-label-names
    intent: Search label names
    question: Which label names match a search term?
  - id: search-label-names-post
    intent: Search label names (POST)
    question: Can I POST search terms to find label names?
  - id: search-label-values
    intent: Search values of a label
    question: Which values of a label match a search term?
  - id: search-label-values-post
    intent: Search label values (POST)
    question: Can I POST a label value search?
  phrasing_ops: 7
  slug: prometheus-io-labels-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Retrieve metric metadata such as type and unit.
  name: Prometheus Metadata API
  phrasing_intents:
  - id: search-metric-names
    intent: Search metric names
    question: How do I find metric names that match a pattern?
  - id: search-metric-names-post
    intent: Search metric names via POST
    question: Can I POST a list of metric names to search?
  - id: get-metadata
    intent: Get metric metadata
    question: What metadata is recorded for a metric?
  phrasing_ops: 3
  slug: prometheus-io-metadata-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Server notifications and events.
  name: Prometheus Notifications API
  phrasing_intents:
  - id: get-notifications
    intent: List notifications
    question: What notifications have been sent?
  phrasing_ops: 1
  slug: prometheus-io-notifications-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: OpenTelemetry Protocol metrics ingestion.
  name: Prometheus Otlp API
  phrasing_intents:
  - id: otlpWrite
    intent: Ingest OpenTelemetry Protocol metrics
    question: How do I send OpenTelemetry metrics over OTLP?
  phrasing_ops: 1
  slug: prometheus-io-otlp-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Query and evaluate PromQL expressions.
  name: Prometheus Query API
  phrasing_intents:
  - id: query
    intent: Evaluate a PromQL instant query
    question: How do I run a PromQL expression against Prometheus right now?
  - id: query-post
    intent: Evaluate a PromQL instant query (POST)
    question: Can I POST a PromQL expression to get an instant result?
  - id: query-range
    intent: Evaluate a PromQL range query
    question: How do I get Prometheus time series over a range of time?
  - id: query-range-post
    intent: Evaluate a PromQL range query (POST)
    question: Can I POST a PromQL range query with a step size?
  - id: query-exemplars
    intent: Query exemplars for a metric
    question: How do I find the exemplars behind a particular metric?
  - id: query-exemplars-post
    intent: Query exemplars for a metric (POST)
    question: Can I POST a PromQL query to get exemplars?
  - id: format-query
    intent: Format a PromQL query
    question: How do I make a PromQL expression readable with proper indentation?
  - id: format-query-post
    intent: Format a PromQL query (POST)
    question: Can I POST a PromQL expression to get it formatted?
  phrasing_ops: 10
  slug: prometheus-io-query-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Everything related to Alertmanager receivers
  name: Prometheus Receiver API
  phrasing_intents:
  - id: getReceivers
    intent: List Alertmanager notification receivers
    question: Which notification receivers are configured in Alertmanager?
  phrasing_ops: 1
  slug: prometheus-io-receiver-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Remote read and write endpoints.
  name: Prometheus Remote API
  phrasing_intents:
  - id: remoteRead
    intent: Read time series data over remote read
    question: How do I federate time series data from a remote read endpoint?
  - id: remoteWrite
    intent: Write metrics to a remote write endpoint
    question: How do I send metrics to a remote write endpoint?
  phrasing_ops: 2
  slug: prometheus-io-remote-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Query recording and alerting rules.
  name: Prometheus Rules API
  phrasing_intents:
  - id: rules
    intent: List alerting and recording rules
    question: Which alerting and recording rules are configured on my Prometheus server?
  phrasing_ops: 1
  slug: prometheus-io-rules-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Query and manage time series.
  name: Prometheus Series API
  phrasing_intents:
  - id: series
    intent: Find time series by label matchers
    question: How do I find all time series matching a label selector?
  - id: series-post
    intent: Find series by label matchers (POST)
    question: Can I POST label matchers to find series instead of using query parameters?
  phrasing_ops: 2
  slug: prometheus-io-series-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Everything related to Alertmanager silences
  name: Prometheus Silence API
  phrasing_intents:
  - id: getSilences
    intent: List silences
    question: Which alert silences are currently active?
  - id: postSilences
    intent: Silence alerts for a period
    question: How do I silence alerts matching a matcher for a set time?
  - id: getSilence
    intent: Get a silence
    question: What are the details of one silence?
  - id: deleteSilence
    intent: Delete a silence
    question: How do I remove a silence?
  phrasing_ops: 4
  slug: prometheus-io-silence-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Retrieve server status and configuration.
  name: Prometheus Status API
  phrasing_intents:
  - id: get-status-config
    intent: Get Prometheus configuration status
    question: What is the current configuration status of my Prometheus instance?
  - id: get-status-runtimeinfo
    intent: Get Prometheus runtime information
    question: What runtime information does Prometheus report about itself?
  - id: get-status-buildinfo
    intent: Get Prometheus build information
    question: Which version and build details does Prometheus report?
  - id: get-status-flags
    intent: Get Prometheus command-line flags
    question: What command-line flags is Prometheus running with?
  - id: status-tsdb
    intent: Get TSDB status
    question: What is the status of the Prometheus time series database?
  - id: status-tsdb-blocks
    intent: Get TSDB block information
    question: Which blocks make up the Prometheus time series database?
  - id: get-status-walreplay
    intent: Get WAL replay status
    question: Has Prometheus replayed its write-ahead log since the last restart?
  - id: get-status-self-metrics
    intent: Get Prometheus self-instrumentation metrics
    question: What metrics does Prometheus expose about itself?
  phrasing_ops: 8
  slug: prometheus-io-status-api
- baseURL: http://localhost:9090/api/v1
  baseurl_source: declared
  description: Retrieve target and scrape pool information.
  name: Prometheus Targets API
  phrasing_intents:
  - id: get-scrape-pools
    intent: List scrape pools
    question: Which scrape pools are configured in Prometheus?
  - id: get-targets
    intent: List targets in a scrape pool
    question: Which targets are up in a given scrape pool?
  - id: get-targets-metadata
    intent: Get target metadata for a metric
    question: What labels and help text does a metric expose on its targets?
  - id: get-targets-relabel-steps
    intent: Apply relabel rules to labels
    question: How would Prometheus relabel a set of labels for a scrape pool?
  phrasing_ops: 4
  slug: prometheus-io-targets-api
artifact_total: 54
collections:
- collection_type: open
  name: Alertmanager API
  slug: open-prometheus-alertmanager-api
- collection_type: open
  name: Alertmanager admin API
  slug: open-prometheus-io-admin-api
- collection_type: open
  name: Alertmanager admin alert API
  slug: open-prometheus-io-alert-api
- collection_type: open
  name: Alertmanager admin alertgroup API
  slug: open-prometheus-io-alertgroup-api
- collection_type: open
  name: Alertmanager admin alerts API
  slug: open-prometheus-io-alerts-api
- collection_type: open
  name: Alertmanager admin features API
  slug: open-prometheus-io-features-api
- collection_type: open
  name: Alertmanager admin general API
  slug: open-prometheus-io-general-api
- collection_type: open
  name: Alertmanager admin labels API
  slug: open-prometheus-io-labels-api
- collection_type: open
  name: Alertmanager admin metadata API
  slug: open-prometheus-io-metadata-api
- collection_type: open
  name: Alertmanager admin notifications API
  slug: open-prometheus-io-notifications-api
- collection_type: open
  name: Alertmanager admin otlp API
  slug: open-prometheus-io-otlp-api
- collection_type: open
  name: Alertmanager admin query API
  slug: open-prometheus-io-query-api
- collection_type: open
  name: Alertmanager admin receiver API
  slug: open-prometheus-io-receiver-api
- collection_type: open
  name: Alertmanager admin remote API
  slug: open-prometheus-io-remote-api
- collection_type: open
  name: Alertmanager admin rules API
  slug: open-prometheus-io-rules-api
- collection_type: open
  name: Alertmanager admin series API
  slug: open-prometheus-io-series-api
- collection_type: open
  name: Alertmanager admin silence API
  slug: open-prometheus-io-silence-api
- collection_type: open
  name: Alertmanager admin status API
  slug: open-prometheus-io-status-api
- collection_type: open
  name: Alertmanager admin targets API
  slug: open-prometheus-io-targets-api
- collection_type: open
  name: Prometheus API
  slug: open-prometheus-server-api
common:
- group: agent
  href: https://artifacts.apis.io/prometheus-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prometheus-io/rules/prometheus-io-rules.yml
  title: ''
  type: Spectral
  url: rules/prometheus-io-rules.yml
- group: design
  href: https://artifacts.apis.io/prometheus-io/rules/prometheus-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/prometheus-io-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/prometheus-io/vocabulary/prometheus-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prometheus-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prometheus-io/data-model/prometheus-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prometheus-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/prometheus-io/authentication/prometheus-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prometheus-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/prometheus-io/errors/prometheus-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prometheus-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prometheus-io/conformance/prometheus-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prometheus-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/prometheus-io/overlays/prometheus-io-admin-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prometheus-io-admin-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/prometheus-io/hosts/prometheus-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prometheus-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/prometheus-io/integrations/prometheus-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/prometheus-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prometheus-io/vendors/prometheus-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prometheus-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/prometheus-io/packages/prometheus-io-packages.yml
  title: ''
  type: Packages
  url: packages/prometheus-io-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prometheus
- group: start
  title: ''
  type: GettingStarted
  url: https://prometheus.io/docs/prometheus/latest/getting_started
- group: other
  href: https://artifacts.apis.io/prometheus-io/capabilities/prometheus-io-capability-edges.yml
  title: Prometheus Business Capability Map
  type: CapabilityMap
  url: capabilities/prometheus-io-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.prometheus.io/
- group: agent
  href: https://artifacts.apis.io/prometheus-io/agentic-access/prometheus-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prometheus-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prometheus-io/security/prometheus-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prometheus-io-domain-security.yml
- group: start
  title: Prometheus Homepage
  type: Portal
  url: https://prometheus.io/
- group: docs
  title: Documentation
  type: Documentation
  url: https://prometheus.io/docs/introduction/overview/
- group: docs
  title: HTTP API Reference
  type: Documentation
  url: https://prometheus.io/docs/prometheus/latest/querying/api/
- group: build
  title: Prometheus GitHub Organization
  type: SourceCode
  url: https://github.com/prometheus
- group: build
  title: prometheus/prometheus
  type: SourceCode
  url: https://github.com/prometheus/prometheus
- group: operate
  title: Releases
  type: ChangeLog
  url: https://github.com/prometheus/prometheus/releases
- group: other
  title: Download
  type: Download
  url: https://prometheus.io/download/
- group: operate
  title: Community
  type: Forums
  url: https://prometheus.io/community/
- group: docs
  title: Glossary
  type: Documentation
  url: https://prometheus.io/docs/introduction/glossary/
- group: company
  title: Blog
  type: Blog
  url: https://prometheus.io/blog/
- group: commercial
  title: CNCF Charter (Governing Body)
  type: TermsOfService
  url: https://github.com/cncf/foundation/blob/main/charter.md
- group: docs
  title: CNCF Project Page
  type: Documentation
  url: https://www.cncf.io/projects/prometheus/
- group: commercial
  title: Project Governance
  type: TermsOfService
  url: https://github.com/prometheus/governance
- group: commercial
  title: License (Apache 2.0)
  type: License
  url: https://github.com/prometheus/prometheus/blob/main/LICENSE
- group: auth
  title: Security Policy
  type: Security
  url: https://github.com/prometheus/prometheus/security/policy
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://github.com/prometheus/prometheus/blob/main/CHANGELOG.md
- group: build
  title: Go Client Library
  type: SDKs
  url: https://github.com/prometheus/client_golang
- group: build
  title: Python Client Library
  type: SDKs
  url: https://github.com/prometheus/client_python
- group: build
  title: Java Client Library
  type: SDKs
  url: https://github.com/prometheus/client_java
- group: build
  title: Ruby Client Library
  type: SDKs
  url: https://github.com/prometheus/client_ruby
- group: build
  title: Rust Client Library
  type: SDKs
  url: https://github.com/prometheus/client_rust
- group: build
  title: Node.js Client Library (community)
  type: SDKs
  url: https://github.com/siimon/prom-client
- group: build
  title: C++ Client Library (community)
  type: SDKs
  url: https://github.com/jupp0r/prometheus-cpp
- group: build
  title: Alertmanager
  type: Tools
  url: https://github.com/prometheus/alertmanager
- group: build
  title: node_exporter
  type: Tools
  url: https://github.com/prometheus/node_exporter
- group: build
  title: blackbox_exporter
  type: Tools
  url: https://github.com/prometheus/blackbox_exporter
- group: build
  title: snmp_exporter
  type: Tools
  url: https://github.com/prometheus/snmp_exporter
- group: build
  title: statsd_exporter
  type: Tools
  url: https://github.com/prometheus/statsd_exporter
- group: build
  title: jmx_exporter
  type: Tools
  url: https://github.com/prometheus/jmx_exporter
- group: build
  title: mysqld_exporter
  type: Tools
  url: https://github.com/prometheus/mysqld_exporter
- group: build
  title: cloudwatch_exporter
  type: Tools
  url: https://github.com/prometheus/cloudwatch_exporter
- group: build
  title: Pushgateway
  type: Tools
  url: https://github.com/prometheus/pushgateway
- group: build
  title: PromLens (PromQL builder)
  type: Tools
  url: https://github.com/prometheus/promlens
- group: build
  title: prom2json
  type: Tools
  url: https://github.com/prometheus/prom2json
- group: docs
  title: OpenMetrics Specification
  type: Documentation
  url: https://github.com/prometheus/OpenMetrics
- group: docs
  title: Design Proposals
  type: Documentation
  url: https://github.com/prometheus/proposals
- group: docs
  title: Installation
  type: Documentation
  url: https://prometheus.io/docs/prometheus/latest/installation/
- group: other
  title: Docker Image
  type: ContainerImage
  url: https://hub.docker.com/r/prom/prometheus
- group: company
  title: CNCF LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/cloud-native-computing-foundation/
- group: company
  title: Twitter / X
  type: Twitter
  url: https://twitter.com/PrometheusIO
- group: commercial
  href: https://artifacts.apis.io/prometheus-io/terms/prometheus-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prometheus-io-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/prometheus-io/data-license/prometheus-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prometheus-io-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Prometheus provides API documentation pages but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://prometheus.io/docs/prometheus/latest/querying/api/
  reason: no-machine-readable-spec
  state: unreadable
created: 2026-05-25 00:00:00+00:00
description: Prometheus is a Cloud Native Computing Foundation graduated open source systems monitoring and alerting toolkit. A Prometheus server scrapes metrics over HTTP from instrumented targets, stores them in an embedded time series database, and lets operators query, alert, and aggregate them with the PromQL query language. The project pairs the Prometheus server with Alertmanager for alert routing and silencing, official client libraries for Go, Java, Python, Ruby, and Rust, and a large ecosystem of exporters (node, blackbox, snmp, statsd, jmx, mysqld, cloudwatch, consul, graphite, memcached, pushgateway, etc.) for pulling metrics out of existing systems. Prometheus also drives the OpenMetrics exposition format and an experimental Remote Write 2.0 protocol for shipping samples to long-term storage backends.
examples:
- key_count: 2
  name: Prometheus Query Example
  slug: prometheus-query-example
- key_count: 2
  name: Prometheus Query Range Example
  slug: prometheus-query-range-example
- key_count: 2
  name: Prometheus Targets Example
  slug: prometheus-targets-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prometheus-io.png
json_schemas:
- name: Prometheus Query Result
  property_count: 6
  slug: prometheus-query-result
- name: Prometheus Scrape Target
  property_count: 2
  slug: prometheus-target
jsonld:
- class_count: 48
  name: Prometheus Io Context
  property_count: 6
  slug: prometheus-io-context
layout: provider
modified: '2026-05-25'
name: Prometheus
nav: Providers
network: true
overview: 'Prometheus publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Admin API, Alert API, Alertgroup API, and 18 more. Tagged areas include Prometheus, Monitoring, Metrics, Observability, and Time Series.


  The Prometheus catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Prometheus'' developer surface includes authentication, getting-started guide, developer portal, documentation, changelog, engineering blog, tooling, and 54 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Prometheus — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: prometheus-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Prometheus API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: prometheus-io-rules
score:
  band: developing
  composite: 46.7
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
    base: 46.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.69
  coverage:
    artifact_dirs: 32
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 63.6
    developer_ergonomics: 71.4
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/prometheus-io/prometheus-io-2026-06-20T192153.png
security:
- kind: authentication
  name: Prometheus Authentication
  slug: prometheus-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Prometheus Domain Security
  slug: prometheus-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: prometheus-io-labels-fetch-values
  slug: prometheus-io-labels-fetch-values
  url: https://artifacts.apis.io/prometheus-io/skills/prometheus-io-labels-fetch-values.md
- name: prometheus-io-silence-create-and-retrieve
  slug: prometheus-io-silence-create-and-retrieve
  url: https://artifacts.apis.io/prometheus-io/skills/prometheus-io-silence-create-and-retrieve.md
slug: prometheus-io
tags:
- Prometheus
- Monitoring
- Metrics
- Observability
- Time Series
- Alerting
- Cloud-Native
- CNCF
- Open Source
- PromQL
- Telemetry
website: https://www.prometheus.io/
---
