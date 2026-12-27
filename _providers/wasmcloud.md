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
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The wasmCloud control interface provides a NATS-based API for managing the wasmCloud lattice. It supports operations for starting and stopping actors and providers, establishing links between componen
  name: wasmCloud Control Interface API
  slug: wasmcloud-control-api
- description: 'wadm provides a declarative application deployment API for wasmCloud. Applications are defined as YAML manifests specifying components, capability providers, and their links. wadm manages the desired '
  name: wasmCloud Application Deployment Manager (wadm) API
  slug: wasmcloud-wadm-api
- description: wash (WAsmcloud SHell) is the comprehensive command-line tool for developing, building, deploying, and managing wasmCloud applications and WebAssembly components. It bundles a wasmCloud host, NATS ser
  name: wasmCloud wash CLI
  slug: wasmcloud-wash-cli
- description: 'wasmCloud interfaces are defined using WebAssembly Interface Type (WIT), the open standard interface description language maintained as part of the W3C WebAssembly Component Model. wasmCloud supports '
  name: wasmCloud WIT Interfaces
  slug: wasmcloud-interfaces
- description: 'The wasmCloud Kubernetes Operator enables running wasmCloud infrastructure natively on Kubernetes clusters. It deploys wasmCloud hosts as Kubernetes workloads and bridges the Kubernetes control plane '
  name: wasmCloud Kubernetes Operator
  slug: wasmcloud-kubernetes-operator
artifact_total: 21
asyncapis:
- description: AsyncAPI specification for the wasmCloud Control Interface, a NATS-based API for managing the wasmCloud lattice. Operators and tooling (wash CLI, wasmCloud dashboard, wadm) interact with wasmCloud hos
  name: wasmCloud Control Interface API
  slug: wasmcloud-control-asyncapi
- description: The wasmCloud lattice event system publishes CloudEvents-format messages to NATS subjects describing the lifecycle of components, capability providers, links, and hosts within a wasmCloud lattice. All
  name: wasmCloud Lattice Events
  slug: wasmcloud-lattice-events-asyncapi
- description: The wasmCloud Application Deployment Manager (wadm) API is exposed entirely as a NATS service using a subject-per-operation model. All API requests and responses are JSON-encoded and published on subj
  name: wasmCloud wadm Application Deployment Manager API
  slug: wasmcloud-wadm-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/wasmcloud/plans/wasmcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wasmcloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wasmcloud/rate-limits/wasmcloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wasmcloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wasmcloud/finops/wasmcloud-finops.yml
  title: ''
  type: FinOps
  url: finops/wasmcloud-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wasmCloud/wadm/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/wasmCloud/wadm/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/wasmCloud/wadm/blob/main/SECURITY.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/wasmCloud/wadm/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/wasmcloud/security/wasmcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wasmcloud-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wasmcloud
- group: company
  title: ''
  type: Website
  url: https://wasmcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://wasmcloud.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://wasmcloud.com/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://wasmcloud.com/blog/
- group: operate
  title: ''
  type: Community
  url: https://wasmcloud.com/community/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wasmCloud
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/wasmCloud/wasmCloud
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/wasmcloud/wasmcloud/releases
- group: operate
  title: ''
  type: Slack
  url: https://slack.wasmcloud.com/
- group: docs
  href: https://artifacts.apis.io/wasmcloud/asyncapi/wasmcloud-control-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/wasmcloud-control-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/wasmcloud/asyncapi/wasmcloud-wadm-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/wasmcloud-wadm-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/wasmcloud/asyncapi/wasmcloud-lattice-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/wasmcloud-lattice-events-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/wasmcloud/json-schema/wasmcloud-manifest-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/wasmcloud-manifest-schema.json
- group: docs
  href: https://artifacts.apis.io/wasmcloud/json-schema/wasmcloud-oam-manifest-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/wasmcloud-oam-manifest-schema.json
- group: design
  href: https://artifacts.apis.io/wasmcloud/json-ld/wasmcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wasmcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/wasmcloud/json-structure/wasmcloud-oam-manifest-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/wasmcloud-oam-manifest-structure.json
- group: design
  href: https://artifacts.apis.io/wasmcloud/vocabulary/wasmcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wasmcloud-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_hosts.yaml
  title: ''
  type: KubernetesCRD
  url: crd/runtime.wasmcloud.dev_hosts.yaml
- group: other
  href: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_artifacts.yaml
  title: ''
  type: KubernetesCRD
  url: crd/runtime.wasmcloud.dev_artifacts.yaml
- group: other
  href: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_workloads.yaml
  title: ''
  type: KubernetesCRD
  url: crd/runtime.wasmcloud.dev_workloads.yaml
- group: other
  href: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_workloaddeployments.yaml
  title: ''
  type: KubernetesCRD
  url: crd/runtime.wasmcloud.dev_workloaddeployments.yaml
- group: other
  href: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_workloadreplicasets.yaml
  title: ''
  type: KubernetesCRD
  url: crd/runtime.wasmcloud.dev_workloadreplicasets.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://wasmcloud.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/wasmcloud/terms/wasmcloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wasmcloud-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/wasmcloud/data-license/wasmcloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wasmcloud-data-license.yml
crds:
- name: runtime.wasmcloud.dev artifacts
  url: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_artifacts.yaml
- name: runtime.wasmcloud.dev hosts
  url: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_hosts.yaml
- name: runtime.wasmcloud.dev workloaddeployments
  url: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_workloaddeployments.yaml
- name: runtime.wasmcloud.dev workloadreplicasets
  url: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_workloadreplicasets.yaml
- name: runtime.wasmcloud.dev workloads
  url: https://artifacts.apis.io/wasmcloud/crd/runtime.wasmcloud.dev_workloads.yaml
created: '2026-03-16'
description: wasmCloud is a CNCF incubating platform for building, managing, and scaling distributed applications using WebAssembly components. It provides a runtime that manages the lifecycle of WebAssembly actors and capability providers, enabling developers to write portable business logic that connects to infrastructure capabilities like HTTP servers, messaging, key-value stores, and databases through a declarative linking model based on WebAssembly Interface Types (WIT).
examples:
- key_count: 4
  name: wasmCloud Link Definition Example
  slug: wasmcloud-link-definition-example
- key_count: 3
  name: wasmCloud Oam Manifest Example
  slug: wasmcloud-oam-manifest-example
- key_count: 4
  name: wasmCloud Scale Component Example
  slug: wasmcloud-scale-component-example
finops:
- has_sources: false
  method: generated
  name: wasmCloud Finops
  primary_unit: request
  service_category: API
  slug: wasmcloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wasmcloud.png
json_schemas:
- name: wasmCloud OAM Application Manifest
  property_count: 4
  slug: wasmcloud-manifest
- name: wasmCloud OAM Application Manifest
  property_count: 4
  slug: wasmcloud-oam-manifest
json_structures:
- name: wasmCloud Oam Manifest Structure
  property_count: 0
  slug: wasmcloud-oam-manifest-structure
jsonld:
- class_count: 8
  name: Wasmcloud Context
  property_count: 35
  slug: wasmcloud-context
layout: provider
modified: '2026-05-03'
name: wasmCloud
nav: Providers
network: true
overview: 'wasmCloud is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Control Interface API, Application Deployment Manager (wadm) API, and 3 more. Tagged areas include Cloud-Native, CNCF, Distributed Systems, Incubating, and Runtime.


  The wasmCloud catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  wasmCloud''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 30 more developer resources.'
plans:
- name: wasmCloud Plans Pricing
  plan_count: 3
  slug: wasmcloud-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: wasmCloud Rate Limits
  slug: wasmcloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: wasmCloud — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 7
  slug: wasmcloud-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: wasmCloud — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: wasmcloud-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 1.98
      facet: open_source
      score: 60.0
      weight: 0.1
    base: 40.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 63.0
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 60.0
  previous_composite: 41.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wasmcloud/wasmcloud-2026-06-20T201238.png
security:
- kind: domain-security
  name: wasmCloud Domain Security
  slug: wasmcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wasmcloud
tags:
- Cloud-Native
- CNCF
- Distributed Systems
- Incubating
- Runtime
- Wasm
- WebAssembly
- WIT
- Real-Time
website: https://wasmcloud.com
---
