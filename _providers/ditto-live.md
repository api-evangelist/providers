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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Ditto Agentic Access
  operation_count: 32
  slug: ditto-live-agentic-access
  summary_line: 32 operations · 21 acting
api_count: 3
apis:
- description: Multi-platform embeddable SDK for peer-to-peer and cloud-synced data storage. Supports Swift, Kotlin, Flutter, React Native, JavaScript, .NET/C#, C++, Rust, Go, and Java. Developers use DQL to create,
  name: Ditto SDK
  slug: sdk
- baseURL: https://{app-id}.cloud.dittolive.app
  baseurl_source: declared
  description: Big Peer HTTP API keys
  name: Ditto API Keys API
  slug: ditto-live-api-keys-api
- baseURL: https://{app-id}.cloud.dittolive.app
  baseurl_source: declared
  description: The Apps API from Ditto — 6 operation(s) for apps.
  name: Ditto Apps API
  slug: ditto-live-apps-api
- baseURL: https://{app-id}.cloud.dittolive.app
  baseurl_source: declared
  description: The BigPeerReplication API from Ditto — 2 operation(s) for bigpeerreplication.
  name: Ditto BigPeerReplication API
  slug: ditto-live-bigpeerreplication-api
- baseURL: https://{app-id}.cloud.dittolive.app
  baseurl_source: declared
  description: Apps' data bridges (CDC)
  name: Ditto Data Bridge API
  slug: ditto-live-data-bridge-api
- baseURL: https://{app-id}.cloud.dittolive.app
  baseurl_source: declared
  description: The Store API from Ditto — 5 operation(s) for store.
  name: Ditto Store API
  slug: ditto-live-store-api
- baseURL: https://{app-id}.cloud.dittolive.app
  baseurl_source: declared
  description: The Sync API from Ditto — 1 operation(s) for sync.
  name: Ditto Sync API
  slug: ditto-live-sync-api
artifact_total: 60
collections:
- collection_type: open
  name: Ditto HTTP RPC API Keys API
  slug: open-ditto-live-api-keys-api
- collection_type: open
  name: Ditto HTTP RPC API Keys Apps API
  slug: open-ditto-live-apps-api
- collection_type: open
  name: Ditto HTTP RPC API Keys BigPeerReplication API
  slug: open-ditto-live-bigpeerreplication-api
- collection_type: open
  name: Ditto HTTP RPC API Keys Data Bridge API
  slug: open-ditto-live-data-bridge-api
- collection_type: open
  name: Ditto HTTP RPC API Keys Store API
  slug: open-ditto-live-store-api
- collection_type: open
  name: Ditto HTTP RPC API Keys Sync API
  slug: open-ditto-live-sync-api
common:
- group: design
  href: https://artifacts.apis.io/ditto-live/rules/ditto-live-rules.yml
  title: ''
  type: Spectral
  url: rules/ditto-live-rules.yml
- group: design
  href: https://artifacts.apis.io/ditto-live/rules/ditto-live-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ditto-live-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ditto-live/json-ld/ditto-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ditto-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/ditto-live/vocabulary/ditto-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ditto-live-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ditto-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ditto-live/data-model/ditto-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ditto-live-data-model.yml
- group: build
  href: https://artifacts.apis.io/ditto-live/cli/ditto-live-cli.yml
  title: ''
  type: CLI
  url: cli/ditto-live-cli.yml
- group: operate
  href: https://artifacts.apis.io/ditto-live/changelog/ditto-live-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ditto-live-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ditto.com/
- group: design
  href: https://artifacts.apis.io/ditto-live/errors/ditto-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ditto-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ditto-live/conformance/ditto-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ditto-live-conformance.yml
- group: other
  href: https://artifacts.apis.io/ditto-live/a2a/ditto-live-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ditto-live-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ditto-live/mcp/ditto-live-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ditto-live-mcp.yml
- group: other
  href: https://artifacts.apis.io/ditto-live/hosts/ditto-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ditto-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/ditto-live/vendors/ditto-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ditto-live-vendors.yml
- group: build
  href: https://artifacts.apis.io/ditto-live/packages/ditto-live-packages.yml
  title: ''
  type: SDKs
  url: packages/ditto-live-packages.yml
- group: build
  href: https://artifacts.apis.io/ditto-live/packages/ditto-live-packages.yml
  title: ''
  type: Packages
  url: packages/ditto-live-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ditto.com/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ditto.live/home/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ditto.live/llms.txt
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ditto/overview
- group: other
  href: https://artifacts.apis.io/ditto-live/capabilities/ditto-live-capability-edges.yml
  title: Ditto Business Capability Map
  type: CapabilityMap
  url: capabilities/ditto-live-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ditto-live/agentic-access/ditto-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ditto-live-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ditto-live/security/ditto-live-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ditto-live-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ditto-live/security/ditto-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ditto-live-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ditto-live/authentication/ditto-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ditto-live-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ditto.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ditto.live
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getditto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dittolive
- group: other
  title: ''
  type: X
  url: https://twitter.com/dittolive
- group: company
  title: ''
  type: Blog
  url: https://www.ditto.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ditto.com/pricing/cloud-sync
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ditto.live/changelog
- group: start
  title: ''
  type: Portal
  url: https://portal.ditto.live
- group: commercial
  href: https://artifacts.apis.io/ditto-live/plans/ditto-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ditto-live-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ditto-live/rate-limits/ditto-live-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ditto-live-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ditto-live/finops/ditto-live-finops.yml
  title: ''
  type: FinOps
  url: finops/ditto-live-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ditto.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getditto/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getditto/vsc-es
coverage:
  checked: '2026-12-08'
  detail: Docs are served via Mintlify and render as HTML shells, no machine‑readable spec was found.
  evidence:
  - status: 404
    url: https://docs.ditto.live/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-12'
description: Ditto is a peer-to-peer data sync platform for mobile and edge devices that enables real-time synchronization without requiring a central server, using Bluetooth, WiFi Direct, and LAN transports. The platform ships an embeddable SDK for iOS, Android, Flutter, React Native, JavaScript, .NET/C#, C++, Rust, Go, Java, and Kotlin, and backs it with an optional cloud tier (the "Big Peer") that bridges device meshes to the internet. Developers query and mutate data through DQL (Ditto Query Language) on-device, or via a cloud HTTP API (v5) against per-app endpoints. Ditto targets mission-critical mobile and edge workloads — retail, manufacturing, aviation, healthcare — where connectivity is intermittent or absent.
examples:
- key_count: 2
  name: Ditto Store Execute Request Example
  slug: ditto-live-store-execute-request-example
- key_count: 5
  name: Ditto Store Execute Response Example
  slug: ditto-live-store-execute-response-example
- key_count: 6
  name: Ditto Store Find Request Example
  slug: ditto-live-store-find-request-example
- key_count: 2
  name: Ditto Store Find Response Example
  slug: ditto-live-store-find-response-example
- key_count: 1
  name: Ditto Store Write Request Example
  slug: ditto-live-store-write-request-example
- key_count: 1
  name: Ditto Store Write Response Example
  slug: ditto-live-store-write-response-example
finops:
- has_sources: true
  method: generated
  name: Ditto Finops
  primary_unit: ''
  service_category: Database / Sync
  slug: ditto-live-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ditto-live.png
json_schemas:
- name: AddProviderRequest
  property_count: 2
  slug: ditto-live-add-provider-request
- name: ApiKey
  property_count: 4
  slug: ditto-live-api-key
- name: ApiKey
  property_count: 4
  slug: ditto-live-apikey
- name: App
  property_count: 3
  slug: ditto-live-app
- name: BigPeerReplication
  property_count: 3
  slug: ditto-live-big-peer-replication
- name: BigPeerReplication
  property_count: 3
  slug: ditto-live-bigpeer-replication
- name: CountRequest
  property_count: 3
  slug: ditto-live-count-request
- name: CountResponse
  property_count: 2
  slug: ditto-live-count-response
- name: DataBridgeObject
  property_count: 0
  slug: ditto-live-data-bridge-object
- name: DataBridgeRequest
  property_count: 0
  slug: ditto-live-data-bridge-request
- name: DataBridge
  property_count: 5
  slug: ditto-live-databridge
- name: Document
  property_count: 2
  slug: ditto-live-document
- name: FindByIdRequest
  property_count: 4
  slug: ditto-live-find-by-id-request
- name: FindRequest
  property_count: 9
  slug: ditto-live-find-request
- name: FindRequest
  property_count: 9
  slug: ditto-live-findrequest
- name: FindResponse
  property_count: 2
  slug: ditto-live-findresponse
- name: ListResponse_ApiKey
  property_count: 2
  slug: ditto-live-list-response-api-key
- name: ListResponse_App
  property_count: 2
  slug: ditto-live-list-response-app
- name: ListResponse_DataBridgeObject
  property_count: 0
  slug: ditto-live-list-response-data-bridge-object
- name: QueryRequest
  property_count: 2
  slug: ditto-live-query-request
- name: QueryResponse
  property_count: 7
  slug: ditto-live-query-response
- name: QueryRequest
  property_count: 2
  slug: ditto-live-queryrequest
- name: QueryResponse
  property_count: 7
  slug: ditto-live-queryresponse
- name: RemoteExecuteRequest
  property_count: 2
  slug: ditto-live-remote-execute-request
- name: RemoteExecuteResponse
  property_count: 2
  slug: ditto-live-remote-execute-response
- name: UpdateAppRequest
  property_count: 1
  slug: ditto-live-update-app-request
- name: UpdateBigPeerReplicationRequest
  property_count: 2
  slug: ditto-live-update-big-peer-replication-request
- name: WriteRequest
  property_count: 1
  slug: ditto-live-writerequest
- name: WriteResponse
  property_count: 1
  slug: ditto-live-writeresponse
jsonld:
- class_count: 0
  name: Ditto Live Context
  property_count: 34
  slug: ditto-live-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.ditto.live over HTTP; 3 tools listed.
  name: Ditto MCP Server
  slug: ditto-live
modified: '2026-06-12'
name: Ditto
nav: Providers
network: true
overview: 'Ditto publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Keys API, Apps API, BigPeerReplication API, and 4 more. Tagged areas include Developer Tools, Database, Synchronization, Peer-to-Peer, and Edge Computing.


  The Ditto catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ditto''s developer surface includes CLI, changelog, getting-started guide, API reference, authentication, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: Ditto Plans Pricing
  plan_count: 3
  slug: ditto-live-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Ditto Rate Limits
  slug: ditto-live-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ditto — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ditto-live-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ditto API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 9
  slug: ditto-live-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.71
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 65.7
    developer_ergonomics: 79.5
    discoverability: 65.0
    operational_transparency: 26.2
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 33.3
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ditto-live/ditto-live-2026-06-20T180058.png
security:
- kind: authentication
  name: Ditto Authentication
  slug: ditto-live-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ditto Domain Security
  slug: ditto-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ditto Trust Center
  slug: ditto-live-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 1
skills:
- name: store-api
  slug: ditto-live-store-skill
  url: https://artifacts.apis.io/ditto-live/skills/ditto-live-store-skill.md
slug: ditto-live
tags:
- Developer Tools
- Database
- Synchronization
- Peer-to-Peer
- Edge Computing
- Offline-First
- Mobile
website: https://www.ditto.com
---
