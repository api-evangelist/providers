---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Akri Agentic Access
  operation_count: 1
  slug: akri-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Prometheus metrics endpoints for Akri Agent, Controller, and broker pods
  name: Akri Metrics API
  slug: akri-metrics-api
artifact_total: 52
collections:
- collection_type: open
  name: Akri Metrics API
  slug: open-akri-metrics-api
common:
- group: commercial
  href: https://artifacts.apis.io/akri/plans/akri-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akri-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akri/rate-limits/akri-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akri-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akri/finops/akri-finops.yml
  title: ''
  type: FinOps
  url: finops/akri-finops.yml
- group: company
  title: ''
  type: Website
  url: https://akri.sh
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/project-akri/akri/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/project-akri/akri/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/project-akri/akri/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/project-akri/akri/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/project-akri/akri/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/akri/agentic-access/akri-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akri-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akri/security/akri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akri-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/project-akri
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/project-akri/akri
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akri.sh/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akri.sh/user-guide/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/project-akri/akri/blob/main/CHANGELOG.md
- group: build
  title: Helm Chart
  type: SDKs
  url: https://artifacthub.io/packages/helm/akri-helm-charts/akri
- group: build
  title: Example Brokers and Applications
  type: CodeExamples
  url: https://github.com/project-akri/examples
- group: build
  title: Discovery Handler Template (Rust)
  type: SDKs
  url: https://github.com/project-akri/akri-discovery-handler-template
- group: design
  href: https://artifacts.apis.io/akri/rules/akri-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/akri-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/akri/vocabulary/akri-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/akri-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/akri/json-ld/akri-akri-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akri-akri-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.akri.sh/llms.txt
- group: commercial
  href: https://artifacts.apis.io/akri/terms/akri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akri-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/akri/data-license/akri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akri-data-license.yml
created: '2025-01-01'
description: Akri is a CNCF Sandbox project that exposes heterogeneous leaf devices (such as IP cameras and USB devices) as resources in a Kubernetes cluster. It enables dynamic discovery and utilization of IoT edge devices through protocol-specific Discovery Handlers for ONVIF, OPC UA, and udev, with automatic workload scheduling and high availability.
examples:
- key_count: 3
  name: Akri Akri Broker Pod Count Example
  slug: akri-akri-broker-pod-count-example
- key_count: 4
  name: Akri Akri Configuration Example
  slug: akri-akri-configuration-example
- key_count: 3
  name: Akri Akri Discovery Response Result Example
  slug: akri-akri-discovery-response-result-example
- key_count: 3
  name: Akri Akri Discovery Response Time Example
  slug: akri-akri-discovery-response-time-example
- key_count: 3
  name: Akri Akri Instance Count Example
  slug: akri-akri-instance-count-example
- key_count: 4
  name: Akri Akri Instance Example
  slug: akri-akri-instance-example
features:
- description: Automatically discovers heterogeneous leaf devices (IP cameras, USB devices, industrial sensors) across Kubernetes cluster nodes using protocol-specific Discovery Handlers.
  name: Dynamic Device Discovery
- description: Discovers IP cameras via ONVIF standards and RTSP streams, with filtering by IP address, MAC address, ONVIF scopes, and device UUIDs.
  name: ONVIF Discovery Handler
- description: Discovers industrial automation servers and Local Discovery Servers via OPC UA protocol, supporting x509 certificate authentication for secure connections.
  name: OPC UA Discovery Handler
- description: Discovers locally attached hardware (USB devices, cameras, microphones) on Linux nodes using udev rules with kernel device name and capability filtering.
  name: udev Discovery Handler
- description: Automatically schedules broker Pods or Jobs per discovered device based on Akri Configuration specifications, managing the full workload lifecycle.
  name: Automatic Workload Scheduling
- description: Multiple nodes can access a single leaf device, ensuring service continuity if a node fails. Supports multi-node device reservation.
  name: High Availability
- description: 'Two CRDs: configurations.akri.sh for discovery specification and instances.akri.sh representing each discovered device as a Kubernetes resource.'
  name: Kubernetes Custom Resources
- description: Community can implement custom Discovery Handlers as DaemonSets using the akri-discovery-handler-template, enabling support for any device protocol.
  name: Extensible Discovery Handler Framework
- description: Built-in Prometheus metrics on port 8080 for instance count, discovery response results, discovery latency, and broker pod count, with Grafana visualization support.
  name: Prometheus Metrics
- description: Supports Linux nodes on amd64, arm64v8, and arm32v7 architectures with Kubernetes v1.16+, K3s, and MicroK8s distributions.
  name: Multi-Architecture Support
finops:
- has_sources: false
  method: generated
  name: Akri Finops
  primary_unit: request
  service_category: API
  slug: akri-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akri.png
integrations:
- description: Native Prometheus metrics integration via ServiceMonitor and PodMonitor custom resources, with Grafana visualization support.
  name: Prometheus
- description: Official Helm chart packaging for deploying Akri Controller, Agent DaemonSet, and Discovery Handler DaemonSets.
  name: Helm
- description: Extends the Kubernetes Device Plugin Framework with edge-specific capabilities for heterogeneous leaf device management.
  name: Kubernetes Device Plugin Framework
- description: Built-in ONVIF protocol support for discovering and managing standards-compliant IP cameras and video devices.
  name: ONVIF
- description: Built-in OPC UA protocol support for industrial automation device discovery with certificate-based security.
  name: OPC UA
- description: Built-in udev integration for discovering locally attached hardware devices on Linux Kubernetes nodes.
  name: Linux udev
- description: CNCF Sandbox project integrating with cloud native tooling including K3s, MicroK8s, and standard Kubernetes distributions.
  name: CNCF Ecosystem
json_schemas:
- name: AkriBrokerPodCount
  property_count: 3
  slug: akri-akri-broker-pod-count
- name: AkriConfiguration
  property_count: 4
  slug: akri-akri-configuration
- name: AkriDiscoveryResponseResult
  property_count: 3
  slug: akri-akri-discovery-response-result
- name: AkriDiscoveryResponseTime
  property_count: 3
  slug: akri-akri-discovery-response-time
- name: AkriInstanceCount
  property_count: 3
  slug: akri-akri-instance-count
- name: AkriInstance
  property_count: 4
  slug: akri-akri-instance
- name: PrometheusMetrics
  property_count: 0
  slug: akri-prometheus-metrics
json_structures:
- name: Akri Akri Broker Pod Count Structure
  property_count: 3
  slug: akri-akri-broker-pod-count-structure
- name: Akri Akri Configuration Structure
  property_count: 4
  slug: akri-akri-configuration-structure
- name: Akri Akri Discovery Response Result Structure
  property_count: 3
  slug: akri-akri-discovery-response-result-structure
- name: Akri Akri Discovery Response Time Structure
  property_count: 3
  slug: akri-akri-discovery-response-time-structure
- name: Akri Akri Instance Count Structure
  property_count: 3
  slug: akri-akri-instance-count-structure
- name: Akri Akri Instance Structure
  property_count: 4
  slug: akri-akri-instance-structure
- name: Akri Prometheus Metrics Structure
  property_count: 0
  slug: akri-prometheus-metrics-structure
jsonld:
- class_count: 6
  name: Akri Akri Context
  property_count: 19
  slug: akri-akri-context
layout: provider
modified: '2026-09-16'
name: Akri
nav: Providers
network: true
overview: 'Akri is listed with 1 API on the [APIs.io](https://apis.io/) network: Metrics API. Tagged areas include Device Management, Edge Computing, IoT, Kubernetes, and CNCF.


  The Akri catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Akri''s developer surface includes documentation, getting-started guide, changelog, code examples, and 21 more developer resources.'
plans:
- name: Akri Plans Pricing
  plan_count: 3
  slug: akri-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Akri Rate Limits
  slug: akri-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Akri — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: akri-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Akri API Rules
  rule_count: 27
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 14
  slug: akri-spectral-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 4.45
      facet: open_source
      score: 75.0
      weight: 0.1
    base: 30.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 32.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/akri/akri-2026-06-20T171456.png
security:
- kind: domain-security
  name: Akri Domain Security
  slug: akri-domain-security
  summary_line: TLSv1.3 · HSTS
slug: akri
tags:
- Device Management
- Edge Computing
- IoT
- Kubernetes
- CNCF
- Open Source
- OPC UA
- ONVIF
- udev
use_cases:
- description: Expose and manage IoT leaf devices such as IP cameras and USB sensors as first-class Kubernetes resources for edge computing workloads.
  name: Edge IoT Device Management
- description: Connect industrial OPC UA servers and automation equipment to Kubernetes clusters for real-time monitoring and control workflows.
  name: Industrial Automation Integration
- description: Deploy ONVIF-compliant IP camera brokers automatically as cameras are discovered, enabling distributed computer vision processing.
  name: Computer Vision at the Edge
- description: Automatically schedule GPU, FPGA, or specialized hardware workloads based on real-time device availability across cluster nodes.
  name: Dynamic Hardware Resource Scheduling
- description: Manage fleets of diverse edge devices with different protocols from a single Kubernetes control plane using unified Configuration resources.
  name: Heterogeneous Device Fleet Management
website: https://akri.sh
---
