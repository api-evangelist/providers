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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 191
  human_in_the_loop: 10
  name: Apache NiFi Agentic Access
  operation_count: 377
  slug: apache-nifi-agentic-access
  summary_line: 377 operations · 191 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: NiFi Registry provides a central location for storage and management of shared NiFi flow resources, enabling versioned flows across NiFi environments. It provides its own REST API for managing buckets
  name: Apache NiFi Registry
  slug: apache-nifi-registry
- description: MiNiFi is a lightweight agent for edge data collection that is a subproject of NiFi. MiNiFi C++ (nifi-minifi-cpp) provides a small-footprint agent for IoT edge data collection with local processing an
  name: Apache MiNiFi
  slug: apache-minifi
- description: Authentication and access token management
  name: Apache NiFi Access API
  slug: apache-nifi-access-api
- description: Manage connections between processors
  name: Apache NiFi Connections API
  slug: apache-nifi-connections-api
- description: Manage shared controller services
  name: Apache NiFi Controller Services API
  slug: apache-nifi-controller-services-api
- description: Read overall flow status and process group hierarchy
  name: Apache NiFi Flow API
  slug: apache-nifi-flow-api
- description: The Authentication API from Apache NiFi — 1 operation(s) for authentication.
  name: Apache NiFi Authentication API
  slug: apache-nifi-authentication-api
- description: The Connectors API from Apache NiFi — 37 operation(s) for connectors.
  name: Apache NiFi Connectors API
  slug: apache-nifi-connectors-api
- description: The Controller API from Apache NiFi — 34 operation(s) for controller.
  name: Apache NiFi Controller API
  slug: apache-nifi-controller-api
- description: The Counters API from Apache NiFi — 2 operation(s) for counters.
  name: Apache NiFi Counters API
  slug: apache-nifi-counters-api
- description: The DataTransfer API from Apache NiFi — 5 operation(s) for datatransfer.
  name: Apache NiFi Data Transfer API
  slug: apache-nifi-datatransfer-api
- description: The FlowFileQueues API from Apache NiFi — 6 operation(s) for flowfilequeues.
  name: Apache NiFi Flow File Queues API
  slug: apache-nifi-flowfilequeues-api
- description: The Funnels API from Apache NiFi — 1 operation(s) for funnels.
  name: Apache NiFi Funnels API
  slug: apache-nifi-funnels-api
- description: The InputPorts API from Apache NiFi — 3 operation(s) for inputports.
  name: Apache NiFi Input Ports API
  slug: apache-nifi-inputports-api
- description: The Labels API from Apache NiFi — 1 operation(s) for labels.
  name: Apache NiFi Labels API
  slug: apache-nifi-labels-api
- description: The OutputPorts API from Apache NiFi — 3 operation(s) for outputports.
  name: Apache NiFi Output Ports API
  slug: apache-nifi-outputports-api
- description: The ParameterContexts API from Apache NiFi — 8 operation(s) for parametercontexts.
  name: Apache NiFi Parameter Contexts API
  slug: apache-nifi-parametercontexts-api
- description: The ParameterProviders API from Apache NiFi — 12 operation(s) for parameterproviders.
  name: Apache NiFi Parameter Providers API
  slug: apache-nifi-parameterproviders-api
- description: The Policies API from Apache NiFi — 3 operation(s) for policies.
  name: Apache NiFi Policies API
  slug: apache-nifi-policies-api
- description: The ProcessGroups API from Apache NiFi — 22 operation(s) for processgroups.
  name: Apache NiFi Process Groups API
  slug: apache-nifi-processgroups-api
- description: The Processors API from Apache NiFi — 14 operation(s) for processors.
  name: Apache NiFi Processors API
  slug: apache-nifi-processors-api
- description: The Provenance API from Apache NiFi — 5 operation(s) for provenance.
  name: Apache NiFi Provenance API
  slug: apache-nifi-provenance-api
- description: The ProvenanceEvents API from Apache NiFi — 6 operation(s) for provenanceevents.
  name: Apache NiFi Provenance Events API
  slug: apache-nifi-provenanceevents-api
- description: The RemoteProcessGroups API from Apache NiFi — 9 operation(s) for remoteprocessgroups.
  name: Apache NiFi Remote Process Groups API
  slug: apache-nifi-remoteprocessgroups-api
- description: The ReportingTasks API from Apache NiFi — 9 operation(s) for reportingtasks.
  name: Apache NiFi Reporting Tasks API
  slug: apache-nifi-reportingtasks-api
- description: The Resources API from Apache NiFi — 1 operation(s) for resources.
  name: Apache NiFi Resources API
  slug: apache-nifi-resources-api
- description: The SiteToSite API from Apache NiFi — 2 operation(s) for sitetosite.
  name: Apache NiFi Site To Site API
  slug: apache-nifi-sitetosite-api
- description: The Snippets API from Apache NiFi — 2 operation(s) for snippets.
  name: Apache NiFi Snippets API
  slug: apache-nifi-snippets-api
- description: The SystemDiagnostics API from Apache NiFi — 2 operation(s) for systemdiagnostics.
  name: Apache NiFi System Diagnostics API
  slug: apache-nifi-systemdiagnostics-api
- description: The Tenants API from Apache NiFi — 5 operation(s) for tenants.
  name: Apache NiFi Tenants API
  slug: apache-nifi-tenants-api
- description: The Versions API from Apache NiFi — 13 operation(s) for versions.
  name: Apache NiFi Versions API
  slug: apache-nifi-versions-api
artifact_total: 68
collections:
- collection_type: open
  name: Apache NiFi REST Access API
  slug: open-apache-nifi-access-api
- collection_type: open
  name: Apache NiFi REST Access Connections API
  slug: open-apache-nifi-connections-api
- collection_type: open
  name: Apache NiFi REST Access Controller Services API
  slug: open-apache-nifi-controller-services-api
- collection_type: open
  name: Apache NiFi REST Access Flow API
  slug: open-apache-nifi-flow-api
- collection_type: open
  name: Apache NiFi REST API
  slug: open-apache-nifi
common:
- group: commercial
  href: https://artifacts.apis.io/apache-nifi/plans/apache-nifi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-nifi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-nifi/rate-limits/apache-nifi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-nifi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-nifi/finops/apache-nifi-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-nifi-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-nifi/capabilities/apache-nifi-capability-edges.yml
  title: Apache NiFi Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-nifi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/nifi/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/nifi/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/nifi/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-nifi/agentic-access/apache-nifi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-nifi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-nifi/security/apache-nifi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-nifi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-nifi/security/apache-nifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-nifi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-nifi/authentication/apache-nifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-nifi-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-nifi
- group: start
  title: ''
  type: Portal
  url: https://nifi.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/nifi
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/nifi-minifi-cpp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/nifi-api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/nifi-site
- group: other
  title: ''
  type: Wiki
  url: https://cwiki.apache.org/confluence/display/NIFI
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/browse/NIFI
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/apachenifi/shared_invite/zt-11njbtkdx-ZRU8FKYSWoEHRJetidy0zA
- group: company
  title: ''
  type: Blog
  url: https://nifi.apache.org/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: commercial
  href: https://artifacts.apis.io/apache-nifi/terms/apache-nifi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-nifi-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-nifi/data-license/apache-nifi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-nifi-data-license.yml
created: '2026-03-16'
description: Apache NiFi is a dataflow management system designed to automate the flow of data between systems. It provides a web-based user interface for designing, controlling, and monitoring data flows with real-time operational control, data provenance tracking, and support for hundreds of processors. NiFi Version 2 is the current major version with enhanced security and performance.
features:
- description: Browser-based drag-and-drop interface for designing, controlling, and monitoring data flows without coding.
  name: Visual Dataflow Designer
- description: Complete lineage tracking of every piece of data that flows through the system from ingestion to destination.
  name: Data Provenance Tracking
- description: Extensive library of processors for data ingestion, transformation, routing, and delivery to diverse systems and cloud platforms.
  name: Hundreds of Built-in Processors
- description: Loss-tolerant and guaranteed delivery options with configurable prioritization and backpressure control.
  name: Guaranteed Delivery
- description: Comprehensive JWT-authenticated REST API for programmatic management of all NiFi resources and operations.
  name: REST API
- description: Version control for data flows via NiFi Registry, enabling flow promotion across development, test, and production environments.
  name: Flow Versioning
- description: Fine-grained multi-tenant authorization with HTTPS, TLS, and SSH support for secure deployments.
  name: Multi-Tenant Security
- description: Zero-master cluster architecture for high-availability and load-balanced dataflow execution.
  name: Clustering
- description: Externalize configuration using parameter contexts that can be applied across multiple processors and process groups.
  name: Parameter Contexts
- description: Lightweight MiNiFi agents for edge data collection at IoT endpoints, managed centrally from NiFi.
  name: MiNiFi Edge Agents
finops:
- has_sources: false
  method: generated
  name: Apache NiFi Finops
  primary_unit: request
  service_category: API
  slug: apache-nifi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-nifi.png
integrations:
- description: Native ConsumeKafka and PublishKafka processors for streaming data between NiFi and Kafka topics.
  name: Apache Kafka
- description: PutS3Object and FetchS3Object processors for reading and writing data to AWS S3 buckets.
  name: Amazon S3
- description: PutAzureBlobStorage and FetchAzureBlobStorage processors for Azure cloud storage integration.
  name: Azure Blob Storage
- description: Native GCS processors for reading and writing Google Cloud Storage objects.
  name: Google Cloud Storage
- description: PutMongo and GetMongo processors for reading and writing documents to MongoDB collections.
  name: MongoDB
- description: PutElasticsearchRecord and FetchElasticsearch processors for indexing and querying Elasticsearch.
  name: Elasticsearch
- description: Native Salesforce processors for querying and publishing data to Salesforce CRM.
  name: Salesforce
- description: ConsumeMQTT and PublishMQTT processors for IoT messaging protocol support.
  name: Apache MQTT
layout: provider
modified: '2026-04-19'
name: Apache NiFi
nav: Providers
network: true
overview: 'Apache NiFi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Access API, Connections API, Controller Services API, and 28 more. Tagged areas include Data Integration, Dataflows, ETL, IoT, and Streaming.


  The Apache NiFi catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache NiFi''s developer surface includes authentication, developer portal, engineering blog, and 24 more developer resources.'
plans:
- name: Apache NiFi Plans Pricing
  plan_count: 3
  slug: apache-nifi-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Apache NiFi Rate Limits
  slug: apache-nifi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Apache NiFi API Rules
  rule_count: 65
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 19
  slug: apache-nifi-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: base
      contribution: 3.62
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 53.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-nifi/apache-nifi-2026-06-20T172124.png
security:
- kind: authentication
  name: Apache NiFi Authentication
  slug: apache-nifi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache NiFi Domain Security
  slug: apache-nifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache NiFi Vulnerability Disclosure
  slug: apache-nifi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-nifi
tags:
- Data Integration
- Dataflows
- ETL
- IoT
- Streaming
- Data Pipeline
use_cases:
- description: Build pipelines ingesting data from files, databases, message queues, cloud storage, and APIs into data lakes and warehouses.
  name: Data Ingestion Pipelines
- description: Collect and route security telemetry, logs, and threat intelligence feeds for SIEM and analytics platforms.
  name: Cybersecurity Data Collection
- description: Deploy MiNiFi agents at IoT edge locations to collect, filter, and forward sensor data to central NiFi clusters.
  name: IoT Edge Data Collection
- description: Build event streaming pipelines consuming from Kafka, Kinesis, and other message brokers for real-time data processing.
  name: Real-Time Event Streaming
- description: Build data preparation and vector database ingestion pipelines for generative AI and RAG applications.
  name: Generative AI Data Pipelines
- description: Move and transform data between AWS, Azure, and GCP services with built-in cloud processor libraries.
  name: Cloud Data Integration
website: https://www.apache.org/
---
