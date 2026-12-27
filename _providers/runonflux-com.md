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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 1
  name: Flux Agentic Access
  operation_count: 361
  slug: runonflux-com-agentic-access
  summary_line: 361 operations · 61 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Decentralized Application Management** Comprehensive endpoints for deploying, managing, and monitoring decentralized applications (dApps) on the Flux network. These APIs handle the complete applicat'
  name: Flux Apps API
  slug: runonflux-com-apps-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Hardened Node Operating System** Endpoints exposed only by nodes running ArcaneOS, the hardened FluxOS appliance image. They cover attested configuration synchronisation, where the node''s identity k'
  name: Flux Arcane OS API
  slug: runonflux-com-arcaneos-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Authentication & Authorization Endpoints** Essential API endpoints for secure authentication and authorization with the Flux network. These endpoints handle login phrase generation, message signing '
  name: Flux Authentication API
  slug: runonflux-com-authentication-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Application Backup & Recovery** Comprehensive backup and disaster recovery endpoints for Flux applications and data. These APIs provide automated backup creation, version management, and restoration'
  name: Flux Backup/Restore API
  slug: runonflux-com-backup-restore-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Node Performance & Benchmarking** Endpoints for monitoring and managing Flux node performance benchmarks. These APIs provide access to hardware specifications, performance metrics, benchmark results'
  name: Flux Benchmark API
  slug: runonflux-com-benchmark-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Flux Daemon Operations** Core blockchain daemon endpoints for interacting with the underlying Flux blockchain node. These endpoints provide access to blockchain data, mining information, network sta'
  name: Flux Daemon API
  slug: runonflux-com-daemon-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Blockchain Explorer Services** Blockchain exploration endpoints providing detailed access to on-chain data, transaction history, address information, and network analytics. These APIs power blockcha'
  name: Flux Explorer API
  slug: runonflux-com-explorer-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Flux Network Operations** Core network endpoints for interacting with the broader Flux decentralized network. These APIs provide access to network statistics, node information, consensus data, and n'
  name: Flux Flux API
  slug: runonflux-com-flux-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Decentralized File Sharing** Advanced file sharing and storage endpoints built on the Flux decentralized network. FluxShare provides secure, distributed file storage with redundancy, encryption, and'
  name: Flux Fluxshare API
  slug: runonflux-com-fluxshare-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Identity & User Management** Comprehensive identity management endpoints that handle user authentication, authorization levels, and identity verification across multiple blockchain addresses (Bitcoi'
  name: Flux ID API
  slug: runonflux-com-id-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**File System Operations & Utilities** Low-level file system operation endpoints providing essential I/O utilities for application development and system administration. These APIs offer direct file m'
  name: Flux IO Utils API
  slug: runonflux-com-ioutils-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Wallet Payment Callbacks** A rendezvous between a web page and a wallet it opens. The page mints a payment id on a node, listens on that node''s `/ws/payment/<paymentId>` WebSocket, and gives the wal'
  name: Flux Payments API
  slug: runonflux-com-payments-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Distributed File Synchronization** Endpoints for managing Syncthing-based distributed file synchronization services. These APIs enable secure, decentralized file sharing and synchronization across F'
  name: Flux Syncthing API
  slug: runonflux-com-syncthing-api
- baseURL: https://api.runonflux.io
  baseurl_source: declared
  description: '**Persistent Storage Management** Advanced volume and persistent storage management endpoints for containerized applications. These APIs provide comprehensive file system operations, storage allocatio'
  name: Flux Volume Browser API
  slug: runonflux-com-volume-browser-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/runonflux-com/capabilities/runonflux-com-capability-edges.yml
  title: Flux Business Capability Map
  type: CapabilityMap
  url: capabilities/runonflux-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/runonflux-com/agentic-access/runonflux-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runonflux-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/runonflux-com/rules/runonflux-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runonflux-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runonflux-com/json-ld/runonflux-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runonflux-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runonflux-com/vocabulary/runonflux-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runonflux-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runonflux-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runonflux-com/data-model/runonflux-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runonflux-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/runonflux-com/errors/runonflux-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runonflux-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runonflux-com/conformance/runonflux-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runonflux-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runonflux-com/llms/runonflux-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runonflux-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/runonflux-com/well-known/runonflux-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runonflux-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runonflux-com/hosts/runonflux-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runonflux-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/runonflux-com/vendors/runonflux-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runonflux-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runonflux.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runonflux.com/status/all
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runonflux.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runonflux
- group: company
  title: ''
  type: Blog
  url: https://runonflux.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runonflux.com/fluxcloud/register-new-app/custom-domain-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runonflux.com/
- group: auth
  href: https://artifacts.apis.io/runonflux-com/authentication/runonflux-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runonflux-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runonflux-com/security/runonflux-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runonflux-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runonflux.com/
created: '2026-11-24'
description: Flux is a decentralized cloud computing platform that provides a globally distributed network of user‑operated nodes for scalable, censorship‑resistant compute. It offers services such as FluxCloud, FluxNodes, and FluxAI, enabling developers to deploy applications, rent GPU resources, and run blockchain validators. The platform emphasizes low‑cost, high‑availability infrastructure across 66+ countries, with extensive documentation and community support.
image: https://runonflux.com/images/og-image.jpg?v=2
json_schemas:
- name: appname
  property_count: 13
  slug: runonflux-com-appname
- name: appspecification
  property_count: 11
  slug: runonflux-com-appspecification
- name: containerinfo
  property_count: 0
  slug: runonflux-com-containerinfo
- name: fluxnodestatus
  property_count: 16
  slug: runonflux-com-fluxnodestatus
- name: getbenchmarks
  property_count: 21
  slug: runonflux-com-getbenchmarks
- name: operation
  property_count: 8
  slug: runonflux-com-operation
jsonld:
- class_count: 23
  name: Runonflux Com Context
  property_count: 131
  slug: runonflux-com-context
layout: provider
modified: '2026-11-24'
name: Flux
nav: Providers
network: true
overview: 'Flux publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Apps API, Arcane OS API, Authentication API, and 11 more. Tagged areas include Decentralized, Cloud Computing, Web3, Infrastructure, and Open Source.


  The Flux catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flux''s developer surface includes engineering blog, getting-started guide, documentation, authentication, and 19 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Flux API Rules
  rule_count: 72
  severity_counts:
    error: 53
    hint: 0
    info: 7
    warn: 12
  slug: runonflux-com-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Flux Authentication
  slug: runonflux-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Flux Domain Security
  slug: runonflux-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: runonflux-com-authenticate-user
  slug: runonflux-com-authenticate-user
  url: https://artifacts.apis.io/runonflux-com/skills/runonflux-com-authenticate-user.md
- name: runonflux-com-manage-flux-daemon
  slug: runonflux-com-manage-flux-daemon
  url: https://artifacts.apis.io/runonflux-com/skills/runonflux-com-manage-flux-daemon.md
- name: runonflux-com-payments-create-and-verify
  slug: runonflux-com-payments-create-and-verify
  url: https://artifacts.apis.io/runonflux-com/skills/runonflux-com-payments-create-and-verify.md
- name: runonflux-com-start-app
  slug: runonflux-com-start-app
  url: https://artifacts.apis.io/runonflux-com/skills/runonflux-com-start-app.md
slug: runonflux-com
tags:
- Decentralized
- Cloud Computing
- Web3
- Infrastructure
- Open Source
website: https://runonflux.com/
---
