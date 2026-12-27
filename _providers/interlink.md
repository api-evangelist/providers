---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    operation_distinctiveness: distinct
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
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Interlink Agentic Access
  operation_count: 15
  slug: interlink-agentic-access
  summary_line: 15 operations · 11 acting
api_count: 3
apis:
- baseURL: https://api.interlink-project.dev
  baseurl_source: declared
  description: The Create API from Interlink, for create.
  name: Interlink Create API
  slug: interlink-create-api
- baseURL: https://api.interlink-project.dev
  baseurl_source: declared
  description: The CreatePodGroup API from Interlink, for createpodgroup.
  name: Interlink Create Pod Group API
  slug: interlink-createpodgroup-api
- baseURL: https://api.interlink-project.dev
  baseurl_source: declared
  description: The Delete API from Interlink, for delete.
  name: Interlink Delete API
  slug: interlink-delete-api
- baseURL: https://api.interlink-project.dev
  baseurl_source: declared
  description: The GetLogs API from Interlink, for getlogs.
  name: Interlink Get Logs API
  slug: interlink-getlogs-api
- baseURL: https://api.interlink-project.dev
  baseurl_source: declared
  description: The Pinglink API from Interlink, for pinglink.
  name: Interlink Pinglink API
  slug: interlink-pinglink-api
- baseURL: https://api.interlink-project.dev
  baseurl_source: declared
  description: The Status API from Interlink, for status.
  name: Interlink Status API
  slug: interlink-status-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/interlink/agentic-access/interlink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/interlink-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/interlink/rules/interlink-rules.yml
  title: ''
  type: Spectral
  url: rules/interlink-rules.yml
- group: design
  href: https://artifacts.apis.io/interlink/json-ld/interlink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/interlink-context.jsonld
- group: design
  href: https://artifacts.apis.io/interlink/vocabulary/interlink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/interlink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/interlink/data-model/interlink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/interlink-data-model.yml
- group: auth
  href: https://artifacts.apis.io/interlink/authentication/interlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interlink-authentication.yml
- group: design
  href: https://artifacts.apis.io/interlink/errors/interlink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/interlink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/interlink/conformance/interlink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interlink-conformance.yml
- group: other
  href: https://artifacts.apis.io/interlink/hosts/interlink-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/interlink-hosts.yml
- group: other
  href: https://artifacts.apis.io/interlink/vendors/interlink-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/interlink-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://interlink-project.dev/docs/guides/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://interlink-project.dev/docs/cookbook/edge
- group: auth
  href: https://artifacts.apis.io/interlink/security/interlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interlink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interlink-project.dev/#__docusaurus_skipToContent_fallback
- group: build
  title: ''
  type: GitHub
  url: https://github.com/interlink-hq/interLink
- group: docs
  title: ''
  type: Documentation
  url: https://interlink-hq.github.io/interLink/docs/intro
created: '2025-01-01'
description: interLink is an abstraction layer that extends the Kubernetes Virtual Kubelet interface, enabling pods to execute on remote resources such as HPC batch systems (SLURM, HTCondor), virtual machines, remote Kubernetes clusters, and serverless platforms. It comprises a Virtual Kubelet that converts pod execution requests into remote API calls and a modular interLink API Server with provider-specific sidecar plugins, with built-in OpenTelemetry observability, TLS/mTLS, and OAuth2 authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/interlink.png
json_schemas:
- name: InterlinkLogStruct
  property_count: 5
  slug: interlink-interlink-log-struct
- name: InterlinkPingResponse
  property_count: 3
  slug: interlink-interlink-ping-response
- name: InterlinkPodCreateRequests
  property_count: 5
  slug: interlink-interlink-pod-create-requests
- name: InterlinkPodStatus
  property_count: 8
  slug: interlink-interlink-pod-status
- name: InterlinkRetrievedPodData
  property_count: 4
  slug: interlink-interlink-retrieved-pod-data
- name: V1Pod
  property_count: 5
  slug: interlink-v1-pod
jsonld:
- class_count: 120
  name: Interlink Context
  property_count: 346
  slug: interlink-context
layout: provider
modified: '2026-04-28'
name: Interlink
nav: Providers
network: true
overview: 'Interlink publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Create API, Create Pod Group API, Delete API, and 3 more. Tagged areas include HPC, Kubernetes, Multi-Cluster, Networking, and Virtual Kubelet.


  The Interlink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Interlink''s developer surface includes authentication, API reference, getting-started guide, GitHub presence, documentation, and 11 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Interlink API Rules
  rule_count: 23
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 5
  slug: interlink-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 26.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 5.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/interlink/interlink-2026-06-20T183447.png
security:
- kind: authentication
  name: Interlink Authentication
  slug: interlink-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Interlink Domain Security
  slug: interlink-domain-security
  summary_line: TLSv1.3 · HSTS
slug: interlink
tags:
- HPC
- Kubernetes
- Multi-Cluster
- Networking
- Virtual Kubelet
website: https://interlink-project.dev/#__docusaurus_skipToContent_fallback
---
