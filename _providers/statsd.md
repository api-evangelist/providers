---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: StatsD Agentic Access
  operation_count: 10
  slug: statsd-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: The StatsD wire protocol is a UTF-8, line-oriented, UDP-by-default packet format used to push application metrics from clients to a StatsD daemon. Each line takes the form `bucket:value|type[|@sample_
  name: StatsD Wire Protocol
  slug: statsd-wire-protocol
- description: DogStatsD is the Datadog Agent's StatsD-compatible ingestion protocol. It is a strict superset of the StatsD wire format that adds first-class tag syntax (`|#k:v,k:v`), histogram (`|h`) and distributi
  name: DogStatsD Wire Protocol
  slug: dogstatsd-wire-protocol
- baseURL_template: tcp://{host}:{port}
  baseurl_source: spec_template
  description: Runtime Configuration Inspection
  name: StatsD Configuration API
  slug: statsd-configuration-api
- baseURL_template: tcp://{host}:{port}
  baseurl_source: spec_template
  description: Inspect Or Delete Counters
  name: StatsD Counters API
  slug: statsd-counters-api
- baseURL_template: tcp://{host}:{port}
  baseurl_source: spec_template
  description: Inspect Or Delete Gauges
  name: StatsD Gauges API
  slug: statsd-gauges-api
- baseURL_template: tcp://{host}:{port}
  baseurl_source: spec_template
  description: Health Check Control
  name: StatsD Health API
  slug: statsd-health-api
- baseURL_template: tcp://{host}:{port}
  baseurl_source: spec_template
  description: Inspect Aggregated In-Memory State
  name: StatsD Stats API
  slug: statsd-stats-api
- baseURL_template: tcp://{host}:{port}
  baseurl_source: spec_template
  description: Inspect Or Delete Timers
  name: StatsD Timers API
  slug: statsd-timers-api
artifact_total: 40
asyncapis:
- description: The DogStatsD wire protocol — Datadog's StatsD-compatible ingestion format. A strict superset of vanilla StatsD that adds first-class tag syntax (`|#k:v,k:v`), histogram (`|h`) and distribution (`|d`)
  name: DogStatsD Wire Protocol
  slug: dogstatsd-wire-protocol-asyncapi
- description: 'The StatsD wire protocol: a UTF-8, line-oriented, UDP-by-default text format used by application code to push metrics to a StatsD daemon for in-memory aggregation. Each datagram contains one or more l'
  name: StatsD Wire Protocol
  slug: statsd-wire-protocol-asyncapi
collections:
- collection_type: open
  name: StatsD Admin Interface
  slug: open-statsd-admin-interface
- collection_type: open
  name: StatsD Admin Interface Configuration API
  slug: open-statsd-configuration-api
- collection_type: open
  name: StatsD Admin Interface Configuration Counters API
  slug: open-statsd-counters-api
- collection_type: open
  name: StatsD Admin Interface Configuration Gauges API
  slug: open-statsd-gauges-api
- collection_type: open
  name: StatsD Admin Interface Configuration Health API
  slug: open-statsd-health-api
- collection_type: open
  name: StatsD Admin Interface Configuration Stats API
  slug: open-statsd-stats-api
- collection_type: open
  name: StatsD Admin Interface Configuration Timers API
  slug: open-statsd-timers-api
common:
- group: other
  href: https://artifacts.apis.io/statsd/capabilities/statsd-capability-edges.yml
  title: StatsD Business Capability Map
  type: CapabilityMap
  url: capabilities/statsd-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/statsd/statsd/blob/master/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/statsd/agentic-access/statsd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statsd-agentic-access.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/statsd/statsd
- group: commercial
  title: ''
  type: License
  url: https://github.com/statsd/statsd/blob/master/LICENSE
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/statsd/statsd/blob/master/CHANGELOG.md
- group: docs
  title: ''
  type: ContributorGuide
  url: https://github.com/statsd/statsd/blob/master/CONTRIBUTING.md
- group: other
  title: ''
  type: Wiki
  url: https://github.com/statsd/statsd/wiki
- group: other
  title: ''
  type: ProtocolSpec
  url: https://github.com/b/statsd_spec
- group: start
  title: ''
  type: PackageRegistry
  url: https://www.npmjs.com/package/statsd
- group: operate
  title: ''
  type: Issues
  url: https://github.com/statsd/statsd/issues
- group: build
  title: node-statsd-client (Node.js)
  type: SDKs
  url: https://github.com/msiebuhr/node-statsd-client
- group: build
  title: pystatsd (Python)
  type: SDKs
  url: https://github.com/jsocol/pystatsd
- group: build
  title: Py-Statsd (Python)
  type: SDKs
  url: https://github.com/sivy/py-statsd
- group: build
  title: python-statsd (Python)
  type: SDKs
  url: https://github.com/WoLpH/python-statsd
- group: build
  title: Django-Statsd (Python)
  type: SDKs
  url: https://github.com/WoLpH/django-statsd
- group: build
  title: statsd-instrument (Ruby, Shopify)
  type: SDKs
  url: https://github.com/Shopify/statsd-instrument
- group: build
  title: reinh/statsd (Ruby)
  type: SDKs
  url: https://github.com/reinh/statsd
- group: build
  title: java-statsd-client (Java)
  type: SDKs
  url: https://github.com/youdevise/java-statsd-client
- group: build
  title: statsd-netty (Java)
  type: SDKs
  url: https://github.com/flozano/statsd-netty
- group: build
  title: go-statsd (Go)
  type: SDKs
  url: https://github.com/smira/go-statsd
- group: build
  title: go-statsd-client (Go)
  type: SDKs
  url: https://github.com/cactus/go-statsd-client
- group: build
  title: quipo/statsd (Go)
  type: SDKs
  url: https://github.com/quipo/statsd
- group: build
  title: thephpleague/statsd (PHP)
  type: SDKs
  url: https://github.com/thephpleague/statsd
- group: build
  title: statsd-php (PHP)
  type: SDKs
  url: https://github.com/domnikl/statsd-php
- group: build
  title: JustEat.StatsD (.NET)
  type: SDKs
  url: https://github.com/justeat/JustEat.StatsD
- group: build
  title: graphite-client (.NET)
  type: SDKs
  url: https://github.com/peschuster/graphite-client
- group: build
  title: Net::Statsd (Perl)
  type: SDKs
  url: https://github.com/cosimo/perl5-net-statsd
- group: build
  title: Etsy::StatsD (Perl)
  type: SDKs
  url: https://github.com/sanbeg/Etsy-Statsd
- group: build
  title: Metrics::Any::Adapter::Statsd (Perl)
  type: SDKs
  url: https://metacpan.org/pod/Metrics::Any::Adapter::Statsd
- group: build
  title: datadogpy (Python — DogStatsD)
  type: SDKs
  url: https://github.com/DataDog/datadogpy
- group: other
  title: DogStatsD (Datadog Agent — Go)
  type: AlternativeServer
  url: https://docs.datadoghq.com/developers/dogstatsd/
- group: other
  title: Telegraf StatsD input plugin (Go)
  type: AlternativeServer
  url: https://github.com/influxdata/telegraf/tree/master/plugins/inputs/statsd
- group: other
  title: Stripe Veneur (Go — archived 2025-04)
  type: AlternativeServer
  url: https://github.com/stripe/veneur
- group: other
  title: Atlassian gostatsd (Go)
  type: AlternativeServer
  url: https://github.com/atlassian/gostatsd
- group: other
  title: GitHub brubeck (C)
  type: AlternativeServer
  url: https://github.com/github/brubeck
- group: other
  title: statsite (C)
  type: AlternativeServer
  url: https://github.com/armon/statsite
- group: other
  title: statsd-c (C)
  type: AlternativeServer
  url: https://github.com/jbuchbinder/statsd-c
- group: other
  title: statsdcc (C++ — Wayfair)
  type: AlternativeServer
  url: https://github.com/wayfair/statsdcc
- group: other
  title: bioyino (Rust — Avito)
  type: AlternativeServer
  url: https://github.com/avito-tech/bioyino
- group: other
  title: bitly statsdaemon (Go)
  type: AlternativeServer
  url: https://github.com/bitly/statsdaemon
- group: other
  title: vimeo statsdaemon (Go)
  type: AlternativeServer
  url: https://github.com/vimeo/statsdaemon
- group: other
  title: gographite (Go)
  type: AlternativeServer
  url: https://github.com/amir/gographite
- group: other
  title: netdata (C)
  type: AlternativeServer
  url: https://github.com/netdata/netdata
- group: other
  title: Graphite (bundled)
  type: Backend
  url: https://github.com/statsd/statsd/blob/master/docs/graphite.md
- group: other
  title: Console (bundled)
  type: Backend
  url: https://github.com/statsd/statsd/blob/master/docs/backend.md
- group: other
  title: Repeater (bundled)
  type: Backend
  url: https://github.com/statsd/statsd/blob/master/docs/backend.md
- group: other
  title: AWS CloudWatch
  type: Backend
  url: https://github.com/camitz/aws-cloudwatch-statsd-backend
- group: other
  title: InfluxDB
  type: Backend
  url: https://github.com/bernd/statsd-influxdb-backend
- group: other
  title: Datadog
  type: Backend
  url: https://github.com/DataDog/statsd-datadog-backend
- group: other
  title: OpenTSDB
  type: Backend
  url: https://github.com/emurphy/statsd-opentsdb-backend
- group: other
  title: Stackdriver
  type: Backend
  url: https://github.com/jjneely/statsd-stackdriver-backend
- group: other
  title: Elasticsearch
  type: Backend
  url: https://github.com/markkimsal/statsd-elasticsearch-backend
- group: build
  title: Graphite
  type: Integrations
  url: https://graphiteapp.org/
- group: build
  title: Datadog
  type: Integrations
  url: https://www.datadoghq.com/
- group: build
  title: InfluxDB
  type: Integrations
  url: https://www.influxdata.com/
- group: build
  title: CloudWatch
  type: Integrations
  url: https://aws.amazon.com/cloudwatch/
- group: build
  title: SignalFx
  type: Integrations
  url: https://www.splunk.com/en_us/products/observability.html
- group: commercial
  href: https://artifacts.apis.io/statsd/terms/statsd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/statsd-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/statsd/data-license/statsd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/statsd-data-license.yml
created: '2024-01-01'
description: StatsD is the network daemon and UDP-based line protocol for application metrics, originally written at Etsy and now maintained at github.com/statsd/statsd. A StatsD client emits short text packets — counters, gauges, timers, histograms, sets, and meters — to a daemon that aggregates them in memory and flushes derived series to a backend such as Graphite, InfluxDB, Datadog, CloudWatch, or any of 30+ third-party sinks. The wire format is the canonical contract; dozens of language clients and several alternative servers (DogStatsD, Telegraf, gostatsd, brubeck, statsite, Veneur, bioyino) speak it with small, well-documented dialect extensions for tags, histograms, events, and service checks.
examples:
- key_count: 3
  name: Dogstatsd Distribution Example
  slug: dogstatsd-distribution-example
- key_count: 3
  name: Dogstatsd Event Example
  slug: dogstatsd-event-example
- key_count: 3
  name: Dogstatsd Service Check Example
  slug: dogstatsd-service-check-example
- key_count: 3
  name: Dogstatsd Tagged Counter Example
  slug: dogstatsd-tagged-counter-example
- key_count: 5
  name: StatsD Admin Stats Example
  slug: statsd-admin-stats-example
- key_count: 3
  name: StatsD Counter Example
  slug: statsd-counter-example
- key_count: 3
  name: StatsD Counter Sampled Example
  slug: statsd-counter-sampled-example
- key_count: 3
  name: StatsD Gauge Delta Example
  slug: statsd-gauge-delta-example
- key_count: 3
  name: StatsD Gauge Example
  slug: statsd-gauge-example
- key_count: 4
  name: StatsD Histogram Example
  slug: statsd-histogram-example
- key_count: 3
  name: StatsD Multi Metric Packet Example
  slug: statsd-multi-metric-packet-example
- key_count: 3
  name: StatsD Set Example
  slug: statsd-set-example
- key_count: 4
  name: StatsD Timer Example
  slug: statsd-timer-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/statsd.png
json_schemas:
- name: DogStatsD Event
  property_count: 9
  slug: dogstatsd-event
- name: DogStatsD Service Check
  property_count: 7
  slug: dogstatsd-service-check
- name: StatsD Metric Instance
  property_count: 10
  slug: statsd-metric-instance
- name: StatsD Metric Line
  property_count: 0
  slug: statsd-metric-line
json_structures:
- name: StatsD Metric Instance Structure
  property_count: 0
  slug: statsd-metric-instance-structure
jsonld:
- class_count: 0
  name: Statsd Context
  property_count: 8
  slug: statsd-context
layout: provider
modified: '2026-05-23'
name: StatsD
nav: Providers
network: true
overview: 'StatsD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Wire Protocol, DogStatsD Wire Protocol, Configuration API, and 5 more. Tagged areas include Aggregation, Daemon, DogStatsD, Line Protocol, and Metrics.


  The StatsD catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  StatsD''s developer surface includes GitHub presence, changelog, and 58 more developer resources.'
random_paper: 19
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: StatsD — admin interface rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 4
  slug: statsd-admin-interface-rules
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: StatsD — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: statsd-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: StatsD — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: statsd-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: base
      contribution: 0.88
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 62.7
    developer_ergonomics: 25.6
    discoverability: 51.8
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 40.0
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/statsd/statsd-2026-06-20T194527.png
slug: statsd
tags:
- Aggregation
- Daemon
- DogStatsD
- Line Protocol
- Metrics
- Observability
- Open Source
- StatsD
- TCP
- UDP
- Wire Protocol
---
