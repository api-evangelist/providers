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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Vineyard Agentic Access
  operation_count: 10
  slug: vineyard-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- description: The Vineyard Kubernetes Operator manages vineyard cluster lifecycle and orchestrates shared objects on Kubernetes. It defines CRDs including Vineyardd, Sidecar, GlobalObject, LocalObject, Backup, Reco
  name: Vineyard Kubernetes Operator
  slug: vineyard-kubernetes-operator
- baseURL_template: ipc://{socket}
  baseurl_source: spec_template
  description: Low-level blob storage operations
  name: Vineyard Blobs API
  slug: vineyard-blobs-api
- baseURL_template: ipc://{socket}
  baseurl_source: spec_template
  description: Connect to and disconnect from a vineyard server
  name: Vineyard Connection API
  slug: vineyard-connection-api
- baseURL_template: ipc://{socket}
  baseurl_source: spec_template
  description: Inspect and manage object metadata
  name: Vineyard Metadata API
  slug: vineyard-metadata-api
- baseURL_template: ipc://{socket}
  baseurl_source: spec_template
  description: Associate human-readable names with object IDs
  name: Vineyard Names API
  slug: vineyard-names-api
- baseURL_template: ipc://{socket}
  baseurl_source: spec_template
  description: Store and retrieve in-memory objects
  name: Vineyard Objects API
  slug: vineyard-objects-api
- baseURL_template: ipc://{socket}
  baseurl_source: spec_template
  description: Persist objects for cross-instance visibility
  name: Vineyard Persistence API
  slug: vineyard-persistence-api
artifact_total: 31
collections:
- collection_type: open
  name: Vineyard Python Client Blobs API
  slug: open-vineyard-blobs-api
- collection_type: open
  name: Vineyard Python Client Blobs Connection API
  slug: open-vineyard-connection-api
- collection_type: open
  name: Vineyard Python Client Blobs Metadata API
  slug: open-vineyard-metadata-api
- collection_type: open
  name: Vineyard Python Client Blobs Names API
  slug: open-vineyard-names-api
- collection_type: open
  name: Vineyard Python Client Blobs Objects API
  slug: open-vineyard-objects-api
- collection_type: open
  name: Vineyard Python Client Blobs Persistence API
  slug: open-vineyard-persistence-api
- collection_type: open
  name: Vineyard Python Client API
  slug: open-vineyard-python-client
common:
- group: commercial
  href: https://artifacts.apis.io/vineyard/plans/vineyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vineyard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vineyard/rate-limits/vineyard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vineyard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vineyard/finops/vineyard-finops.yml
  title: ''
  type: FinOps
  url: finops/vineyard-finops.yml
- group: agent
  href: https://artifacts.apis.io/vineyard/agentic-access/vineyard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vineyard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vineyard/security/vineyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vineyard-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vineyard-vines
- group: company
  title: ''
  type: Website
  url: https://v6d.io/
- group: docs
  title: ''
  type: Documentation
  url: https://v6d.io/docs.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/v6d-io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/v6d-io/v6d
- group: start
  title: ''
  type: GettingStarted
  url: https://v6d.io/notes/getting-started.html
- group: docs
  href: https://artifacts.apis.io/vineyard/json-schema/vineyard-object-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vineyard-object-schema.json
- group: docs
  href: https://artifacts.apis.io/vineyard/json-schema/vineyard-metadata-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vineyard-metadata-schema.json
- group: design
  href: https://artifacts.apis.io/vineyard/json-ld/vineyard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vineyard-context.jsonld
- group: design
  href: https://artifacts.apis.io/vineyard/vocabulary/vineyard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vineyard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vineyard/rules/vineyard-rules.yml
  title: ''
  type: SpectralRules
  url: rules/vineyard-rules.yml
crds:
- name: backup crd
  url: https://artifacts.apis.io/vineyard/crd/backup-crd.yaml
- name: globalobject crd
  url: https://artifacts.apis.io/vineyard/crd/globalobject-crd.yaml
- name: localobject crd
  url: https://artifacts.apis.io/vineyard/crd/localobject-crd.yaml
- name: operation crd
  url: https://artifacts.apis.io/vineyard/crd/operation-crd.yaml
- name: recover crd
  url: https://artifacts.apis.io/vineyard/crd/recover-crd.yaml
- name: sidecar crd
  url: https://artifacts.apis.io/vineyard/crd/sidecar-crd.yaml
- name: vineyardd crd
  url: https://artifacts.apis.io/vineyard/crd/vineyardd-crd.yaml
created: '2025'
description: Vineyard (v6d) is an in-memory immutable data manager developed under CNCF TAG-Storage. It provides efficient zero-copy data sharing across distributed systems for big data analytics, machine learning, and data-intensive workflows. Vineyard enables seamless object sharing between computation engines through a metadata-payload separation architecture, supporting Python, C++, Rust, and Go clients. The Vineyard Operator provides Kubernetes-native deployment with CRDs for managing clusters, sidecars, backups, and data operations.
examples:
- key_count: 2
  name: Vineyard Connect To Server Example
  slug: vineyard-connect-to-server-example
- key_count: 2
  name: Vineyard Get By Name Example
  slug: vineyard-get-by-name-example
- key_count: 2
  name: Vineyard Get Object Example
  slug: vineyard-get-object-example
- key_count: 2
  name: Vineyard Get Object Metadata Example
  slug: vineyard-get-object-metadata-example
- key_count: 2
  name: Vineyard Put Name Example
  slug: vineyard-put-name-example
- key_count: 2
  name: Vineyard Put Object Example
  slug: vineyard-put-object-example
finops:
- has_sources: false
  method: generated
  name: Vineyard Finops
  primary_unit: request
  service_category: API
  slug: vineyard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vineyard.png
json_schemas:
- name: Vineyard Object Metadata
  property_count: 9
  slug: vineyard-metadata
- name: Vineyard Object
  property_count: 9
  slug: vineyard-object
json_structures:
- name: Vineyard Object Structure
  property_count: 0
  slug: vineyard-object-structure
jsonld:
- class_count: 0
  name: Vineyard Context
  property_count: 24
  slug: vineyard-context
layout: provider
modified: '2026-05-19'
name: Vineyard
nav: Providers
network: true
overview: 'Vineyard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Blobs API, Connection API, Metadata API, and 4 more. Tagged areas include Big Data, CNCF, Cloud-Native, Data Engineering, and Distributed Systems.


  The Vineyard catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vineyard''s developer surface includes documentation, GitHub presence, getting-started guide, and 13 more developer resources.'
plans:
- name: Vineyard Plans Pricing
  plan_count: 3
  slug: vineyard-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Vineyard Rate Limits
  slug: vineyard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vineyard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vineyard-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Vineyard API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: vineyard-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 55.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 27.6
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
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vineyard/vineyard-2026-06-20T201035.png
security:
- kind: domain-security
  name: Vineyard Domain Security
  slug: vineyard-domain-security
  summary_line: TLSv1.3
slug: vineyard
tags:
- Big Data
- CNCF
- Cloud-Native
- Data Engineering
- Distributed Systems
- In-Memory Storage
- Kubernetes
- Machine Learning
- Metadata Management
- Python
- Zero-Copy
website: https://v6d.io/
---
