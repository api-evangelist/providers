---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: verified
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 4
  name: Etcd Agentic Access
  operation_count: 38
  slug: etcd-agentic-access
  summary_line: 38 operations · 38 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: The etcd v3 API is a gRPC-based interface providing key-value operations (put, get, delete, range), watch streams for change notifications, lease management for TTL-based keys, cluster membership mana
  name: etcd gRPC API
  slug: etcd-grpc-api
- description: The etcd concurrency API provides distributed primitives built on top of the core key-value store, including distributed mutexes (locks), leader election, and software transactional memory (STM). Thes
  name: etcd Concurrency API
  slug: etcd-concurrency-api
- description: etcd exposes a Prometheus-compatible metrics endpoint that provides operational insights into the etcd cluster, including request rates, latency histograms, disk I/O statistics, Raft state, and cluste
  name: etcd Metrics API
  slug: etcd-metrics-api
- description: The original etcd v2 API exposed a RESTful HTTP interface for key-value operations using a hierarchical directory structure. This API has been deprecated in favor of the v3 gRPC API and was removed fr
  name: etcd v2 HTTP API
  slug: etcd-v2-api
- baseURL_template: http://{host}:{port}/v3
  baseurl_source: spec_template
  description: Authentication and authorization management for users and roles
  name: Etcd Auth API
  slug: etcd-auth-api
- baseURL_template: http://{host}:{port}/v3
  baseurl_source: spec_template
  description: Cluster membership management including member add, remove, and list
  name: Etcd Cluster API
  slug: etcd-cluster-api
- baseURL_template: http://{host}:{port}/v3
  baseurl_source: spec_template
  description: Key-value store operations including put, get, delete, and range queries
  name: Etcd KV API
  slug: etcd-kv-api
- baseURL_template: http://{host}:{port}/v3
  baseurl_source: spec_template
  description: Lease management for TTL-based key expiration
  name: Etcd Lease API
  slug: etcd-lease-api
- baseURL_template: http://{host}:{port}/v3
  baseurl_source: spec_template
  description: Maintenance operations including snapshots, defragmentation, and status
  name: Etcd Maintenance API
  slug: etcd-maintenance-api
- baseURL_template: http://{host}:{port}/v3
  baseurl_source: spec_template
  description: Watch operations for streaming key change notifications
  name: Etcd Watch API
  slug: etcd-watch-api
artifact_total: 102
collections:
- collection_type: open
  name: etcd HTTP Gateway Auth API
  slug: open-etcd-auth-api
- collection_type: open
  name: etcd HTTP Gateway Auth Cluster API
  slug: open-etcd-cluster-api
- collection_type: open
  name: etcd HTTP Gateway API
  slug: open-etcd-http-gateway
- collection_type: open
  name: etcd HTTP Gateway Auth KV API
  slug: open-etcd-kv-api
- collection_type: open
  name: etcd HTTP Gateway Auth Lease API
  slug: open-etcd-lease-api
- collection_type: open
  name: etcd HTTP Gateway Auth Maintenance API
  slug: open-etcd-maintenance-api
- collection_type: open
  name: etcd HTTP Gateway Auth Watch API
  slug: open-etcd-watch-api
common:
- group: commercial
  href: https://artifacts.apis.io/etcd/plans/etcd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/etcd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/etcd/rate-limits/etcd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/etcd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/etcd/finops/etcd-finops.yml
  title: ''
  type: FinOps
  url: finops/etcd-finops.yml
- group: other
  href: https://artifacts.apis.io/etcd/capabilities/etcd-capability-edges.yml
  title: Etcd Business Capability Map
  type: CapabilityMap
  url: capabilities/etcd-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/etcd-io/etcd/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/etcd-io/etcd/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/etcd-io/etcd/blob/main/.github/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/etcd-io/etcd/blob/main/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/etcd-io/etcd/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/etcd-io/etcd/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/etcd/agentic-access/etcd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/etcd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/etcd/security/etcd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etcd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/etcd/authentication/etcd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etcd-authentication.yml
- group: docs
  href: https://artifacts.apis.io/etcd/json-schema/etcd-key-value-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/etcd-key-value-schema.json
- group: design
  href: https://artifacts.apis.io/etcd/json-ld/etcd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/etcd-context.jsonld
- group: company
  title: etcd Website
  type: Website
  url: https://etcd.io
- group: docs
  title: etcd Documentation
  type: Documentation
  url: https://etcd.io/docs/
- group: start
  title: etcd Getting Started
  type: GettingStarted
  url: https://etcd.io/docs/v3.5/quickstart/
- group: build
  title: etcd GitHub Organization
  type: GitHubOrganization
  url: https://github.com/etcd-io
- group: build
  title: etcd GitHub Repository
  type: GitHubRepository
  url: https://github.com/etcd-io/etcd
- group: company
  title: etcd Blog
  type: Blog
  url: https://etcd.io/blog/
- group: operate
  title: etcd Community
  type: Community
  url: https://etcd.io/community/
- group: operate
  title: etcd Changelog
  type: ChangeLog
  url: https://github.com/etcd-io/etcd/blob/main/CHANGELOG/
- group: auth
  title: etcd Security
  type: Security
  url: https://github.com/etcd-io/etcd/blob/main/security/SECURITY.md
- group: operate
  title: etcd Support
  type: Support
  url: https://etcd.io/community/
- group: operate
  title: etcd Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/etcd
- group: commercial
  href: https://artifacts.apis.io/etcd/data-license/etcd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/etcd-data-license.yml
created: '2026-03-16'
description: etcd is a CNCF graduated distributed, reliable key-value store used as the backing store for all Kubernetes cluster data. It provides strong consistency guarantees using the Raft consensus algorithm, supporting watch operations, lease-based TTLs, and atomic compare-and-swap transactions. etcd is designed for high availability and stores critical configuration data for distributed systems.
finops:
- has_sources: true
  method: generated
  name: Etcd Finops
  primary_unit: ''
  service_category: Distributed Systems / Key-Value Store
  slug: etcd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/etcd.png
json_schemas:
- name: AlarmMember
  property_count: 2
  slug: etcd-alarmmember
- name: AlarmRequest
  property_count: 3
  slug: etcd-alarmrequest
- name: AlarmResponse
  property_count: 2
  slug: etcd-alarmresponse
- name: AuthDisableResponse
  property_count: 1
  slug: etcd-authdisableresponse
- name: AuthEnableResponse
  property_count: 1
  slug: etcd-authenableresponse
- name: AuthenticateRequest
  property_count: 2
  slug: etcd-authenticaterequest
- name: AuthenticateResponse
  property_count: 2
  slug: etcd-authenticateresponse
- name: AuthRoleAddRequest
  property_count: 1
  slug: etcd-authroleaddrequest
- name: AuthRoleAddResponse
  property_count: 1
  slug: etcd-authroleaddresponse
- name: AuthRoleDeleteRequest
  property_count: 1
  slug: etcd-authroledeleterequest
- name: AuthRoleDeleteResponse
  property_count: 1
  slug: etcd-authroledeleteresponse
- name: AuthRoleGetRequest
  property_count: 1
  slug: etcd-authrolegetrequest
- name: AuthRoleGetResponse
  property_count: 2
  slug: etcd-authrolegetresponse
- name: AuthRoleGrantPermissionRequest
  property_count: 2
  slug: etcd-authrolegrantpermissionrequest
- name: AuthRoleGrantPermissionResponse
  property_count: 1
  slug: etcd-authrolegrantpermissionresponse
- name: AuthRoleListResponse
  property_count: 2
  slug: etcd-authrolelistresponse
- name: AuthRoleRevokePermissionRequest
  property_count: 3
  slug: etcd-authrolerevokepermissionrequest
- name: AuthRoleRevokePermissionResponse
  property_count: 1
  slug: etcd-authrolerevokepermissionresponse
- name: AuthUserAddRequest
  property_count: 4
  slug: etcd-authuseraddrequest
- name: AuthUserAddResponse
  property_count: 1
  slug: etcd-authuseraddresponse
- name: AuthUserChangePasswordRequest
  property_count: 3
  slug: etcd-authuserchangepasswordrequest
- name: AuthUserChangePasswordResponse
  property_count: 1
  slug: etcd-authuserchangepasswordresponse
- name: AuthUserDeleteRequest
  property_count: 1
  slug: etcd-authuserdeleterequest
- name: AuthUserDeleteResponse
  property_count: 1
  slug: etcd-authuserdeleteresponse
- name: AuthUserGetRequest
  property_count: 1
  slug: etcd-authusergetrequest
- name: AuthUserGetResponse
  property_count: 2
  slug: etcd-authusergetresponse
- name: AuthUserGrantRoleRequest
  property_count: 2
  slug: etcd-authusergrantrolerequest
- name: AuthUserGrantRoleResponse
  property_count: 1
  slug: etcd-authusergrantroleresponse
- name: AuthUserListResponse
  property_count: 2
  slug: etcd-authuserlistresponse
- name: AuthUserRevokeRoleRequest
  property_count: 2
  slug: etcd-authuserrevokerolerequest
- name: AuthUserRevokeRoleResponse
  property_count: 1
  slug: etcd-authuserrevokeroleresponse
- name: CompactionRequest
  property_count: 2
  slug: etcd-compactionrequest
- name: CompactionResponse
  property_count: 1
  slug: etcd-compactionresponse
- name: Compare
  property_count: 9
  slug: etcd-compare
- name: DefragmentResponse
  property_count: 1
  slug: etcd-defragmentresponse
- name: DeleteRangeRequest
  property_count: 3
  slug: etcd-deleterangerequest
- name: DeleteRangeResponse
  property_count: 3
  slug: etcd-deleterangeresponse
- name: Error
  property_count: 3
  slug: etcd-error
- name: HashResponse
  property_count: 2
  slug: etcd-hashresponse
- name: etcd Key-Value Store
  property_count: 0
  slug: etcd-key-value
- name: KeyValue
  property_count: 6
  slug: etcd-keyvalue
- name: LeaseGrantRequest
  property_count: 2
  slug: etcd-leasegrantrequest
- name: LeaseGrantResponse
  property_count: 4
  slug: etcd-leasegrantresponse
- name: LeaseKeepAliveRequest
  property_count: 1
  slug: etcd-leasekeepaliverequest
- name: LeaseKeepAliveResponse
  property_count: 3
  slug: etcd-leasekeepaliveresponse
- name: LeaseLeasesResponse
  property_count: 2
  slug: etcd-leaseleasesresponse
- name: LeaseRevokeRequest
  property_count: 1
  slug: etcd-leaserevokerequest
- name: LeaseRevokeResponse
  property_count: 1
  slug: etcd-leaserevokeresponse
- name: LeaseTimeToLiveRequest
  property_count: 2
  slug: etcd-leasetimetoliverequest
- name: LeaseTimeToLiveResponse
  property_count: 5
  slug: etcd-leasetimetoliveresponse
- name: Member
  property_count: 5
  slug: etcd-member
- name: MemberAddRequest
  property_count: 2
  slug: etcd-memberaddrequest
- name: MemberAddResponse
  property_count: 3
  slug: etcd-memberaddresponse
- name: MemberListResponse
  property_count: 2
  slug: etcd-memberlistresponse
- name: MemberPromoteRequest
  property_count: 1
  slug: etcd-memberpromoterequest
- name: MemberPromoteResponse
  property_count: 2
  slug: etcd-memberpromoteresponse
- name: MemberRemoveRequest
  property_count: 1
  slug: etcd-memberremoverequest
- name: MemberRemoveResponse
  property_count: 2
  slug: etcd-memberremoveresponse
- name: MemberUpdateRequest
  property_count: 2
  slug: etcd-memberupdaterequest
- name: MemberUpdateResponse
  property_count: 2
  slug: etcd-memberupdateresponse
- name: MoveLeaderRequest
  property_count: 1
  slug: etcd-moveleaderrequest
- name: MoveLeaderResponse
  property_count: 1
  slug: etcd-moveleaderresponse
- name: Permission
  property_count: 3
  slug: etcd-permission
- name: PutRequest
  property_count: 6
  slug: etcd-putrequest
- name: PutResponse
  property_count: 2
  slug: etcd-putresponse
- name: RangeRequest
  property_count: 13
  slug: etcd-rangerequest
- name: RangeResponse
  property_count: 4
  slug: etcd-rangeresponse
- name: RequestOp
  property_count: 4
  slug: etcd-requestop
- name: ResponseHeader
  property_count: 4
  slug: etcd-responseheader
- name: StatusResponse
  property_count: 10
  slug: etcd-statusresponse
- name: TxnRequest
  property_count: 3
  slug: etcd-txnrequest
- name: TxnResponse
  property_count: 3
  slug: etcd-txnresponse
- name: WatchCreateRequest
  property_count: 8
  slug: etcd-watchcreaterequest
- name: WatchEvent
  property_count: 3
  slug: etcd-watchevent
- name: WatchRequest
  property_count: 2
  slug: etcd-watchrequest
- name: WatchResponse
  property_count: 8
  slug: etcd-watchresponse
json_structures:
- name: Etcd Structure
  property_count: 0
  slug: etcd-structure
jsonld:
- class_count: 0
  name: Etcd Context
  property_count: 9
  slug: etcd-context
layout: provider
modified: '2026-05-19'
name: Etcd
nav: Providers
network: true
overview: 'Etcd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Cluster API, KV API, and 7 more. Tagged areas include Cloud-Native, Consensus, Distributed Systems, Graduated, and Key-Value Store.


  The Etcd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Etcd''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, support, Stack Overflow tag, and 20 more developer resources.'
plans:
- name: Etcd Plans Pricing
  plan_count: 1
  slug: etcd-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Etcd Rate Limits
  slug: etcd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Etcd — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: etcd-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 6.19
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 38.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 60.4
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 100.0
  previous_composite: 49.1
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
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/etcd/etcd-2026-06-20T180830.png
security:
- kind: authentication
  name: Etcd Authentication
  slug: etcd-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Etcd Domain Security
  slug: etcd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: etcd
tags:
- Cloud-Native
- Consensus
- Distributed Systems
- Graduated
- Key-Value Store
- Kubernetes
website: https://etcd.io
---
