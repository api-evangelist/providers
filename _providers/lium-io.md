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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 220
  human_in_the_loop: 12
  name: Lium Agentic Access
  operation_count: 407
  slug: lium-io-agentic-access
  summary_line: 407 operations · 220 acting · 12 human-in-the-loop
api_count: 2
apis:
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Auth API from Lium — 38 operation(s) for auth.
  name: Lium Auth API
  slug: lium-io-auth-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Default Jobs API from Lium — 5 operation(s) for default jobs.
  name: Lium Default Jobs API
  slug: lium-io-default-jobs-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: 🌐 **General APIs** - Basic platform endpoints that the frontend app accesses. Uses JWT authentication.
  name: Lium General APIs with JWT API
  slug: lium-io-general-apis-with-jwt-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Health API from Lium — 1 operation(s) for health.
  name: Lium Health API
  slug: lium-io-health-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Lium Miner Portal APIs API from Lium — 1 operation(s) for lium miner portal apis.
  name: Lium Lium Miner Portal APIs API
  slug: lium-io-lium-miner-portal-apis-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Machine Requests API from Lium — 5 operation(s) for machine requests.
  name: Lium Machine Requests API
  slug: lium-io-machine-requests-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Machines API from Lium — 2 operation(s) for machines.
  name: Lium Machines API
  slug: lium-io-machines-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The miners API from Lium — 10 operation(s) for miners.
  name: Lium Miners API
  slug: lium-io-miners-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Nodes API from Lium — 27 operation(s) for nodes.
  name: Lium Nodes API
  slug: lium-io-nodes-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Notifications API from Lium — 8 operation(s) for notifications.
  name: Lium Notifications API
  slug: lium-io-notifications-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Payments API from Lium — 2 operation(s) for payments.
  name: Lium Payments API
  slug: lium-io-payments-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Penalties API from Lium — 2 operation(s) for penalties.
  name: Lium Penalties API
  slug: lium-io-penalties-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Provider Earnings API from Lium — 9 operation(s) for provider earnings.
  name: Lium Provider Earnings API
  slug: lium-io-provider-earnings-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Provider Ledger API from Lium — 2 operation(s) for provider ledger.
  name: Lium Provider Ledger API
  slug: lium-io-provider-ledger-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Provider Payout API from Lium — 2 operation(s) for provider payout.
  name: Lium Provider Payout API
  slug: lium-io-provider-payout-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Public API from Lium — 1 operation(s) for public.
  name: Lium Public API
  slug: lium-io-public-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: ⚙️ **Public Provider APIs** - Open endpoints for providers and validators in the network. No authentication required.
  name: Lium Public APIs For Providers API
  slug: lium-io-public-apis-for-providers-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Public demand feed API from Lium — 1 operation(s) for public demand feed.
  name: Lium Public demand feed API
  slug: lium-io-public-demand-feed-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Public launch statistics API from Lium — 1 operation(s) for public launch statistics.
  name: Lium Public launch statistics API
  slug: lium-io-public-launch-statistics-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Public nodes feed API from Lium — 1 operation(s) for public nodes feed.
  name: Lium Public nodes feed API
  slug: lium-io-public-nodes-feed-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Public stats feed API from Lium — 1 operation(s) for public stats feed.
  name: Lium Public stats feed API
  slug: lium-io-public-stats-feed-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: 🔐 **Authenticated APIs** - Endpoints requiring API key authentication for user-specific operations. Add `X-API-Key` in the header to authenticate.
  name: Lium Support API Key Authentication API
  slug: lium-io-support-api-key-authentication-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Team API from Lium — 5 operation(s) for team.
  name: Lium Team API
  slug: lium-io-team-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Validators API from Lium — 3 operation(s) for validators.
  name: Lium Validators API
  slug: lium-io-validators-api
- baseURL: https://lium.io/api
  baseurl_source: declared
  description: The Workspaces API from Lium — 11 operation(s) for workspaces.
  name: Lium Workspaces API
  slug: lium-io-workspaces-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/lium-io/capabilities/lium-io-capability-edges.yml
  title: Lium Business Capability Map
  type: CapabilityMap
  url: capabilities/lium-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lium-io/agentic-access/lium-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lium-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lium-io/rules/lium-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lium-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lium-io/json-ld/lium-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lium-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lium-io/vocabulary/lium-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lium-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lium-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lium-io/data-model/lium-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lium-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/lium-io/conventions/lium-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lium-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lium-io/conventions/lium-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lium-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lium-io/security/lium-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lium-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lium-io/authentication/lium-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lium-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/lium-io/errors/lium-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lium-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lium-io/conformance/lium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lium-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lium-io/llms/lium-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lium-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lium-io/mcp/lium-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lium-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lium-io/well-known/lium-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lium-io-security.txt
- group: agent
  href: https://artifacts.apis.io/lium-io/well-known/lium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lium-io/hosts/lium-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lium-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lium-io/vendors/lium-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lium-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/lium-io/packages/lium-io-packages.yml
  title: ''
  type: SDKs
  url: packages/lium-io-packages.yml
- group: build
  href: https://artifacts.apis.io/lium-io/packages/lium-io-packages.yml
  title: ''
  type: Packages
  url: packages/lium-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lium.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lium.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lium.io/pricing
- group: start
  title: ''
  type: Login
  url: https://lium.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Datura-ai
- group: company
  title: ''
  type: Blog
  url: https://lium.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lium.io/providers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lium.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lium.io/developers/api.md
- group: auth
  href: https://artifacts.apis.io/lium-io/security/lium-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lium-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lium-io/security/lium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lium-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lium.io/
created: '2026-11-17'
description: Lium is a GPU rental marketplace that provides on‑demand access to NVIDIA H100, H200, B200, RTX 4090 and other GPU pods. Users can rent compute resources by the second, with billing per‑second, and providers set their own pricing. The platform emphasizes agent‑first compute, offering a CLI and API for automated provisioning, and targets AI developers, researchers, and enterprises needing scalable GPU power.
image: https://lium.io/og-card.jpg
json_schemas:
- name: BackupLogResponse
  property_count: 36
  slug: lium-io-backup-log-response
- name: ExecutorDetailResponse
  property_count: 54
  slug: lium-io-executor-detail-response
- name: ExecutorPodResponse
  property_count: 20
  slug: lium-io-executor-pod-response
- name: ExecutorResponse
  property_count: 56
  slug: lium-io-executor-response
- name: Executor
  property_count: 41
  slug: lium-io-executor
- name: MachineRequestWithRequesterDto
  property_count: 16
  slug: lium-io-machine-request-with-requester-dto
- name: MinerExecutor
  property_count: 24
  slug: lium-io-miner-executor
- name: NodeListingResponse
  property_count: 14
  slug: lium-io-node-listing-response
- name: PauseNewRentalsResponse
  property_count: 57
  slug: lium-io-pause-new-rentals-response
- name: PodDetailResponse
  property_count: 62
  slug: lium-io-pod-detail-response
- name: PodListItemResponse
  property_count: 54
  slug: lium-io-pod-list-item-response
- name: Pod
  property_count: 63
  slug: lium-io-pod
jsonld:
- class_count: 120
  name: Lium Io Context
  property_count: 484
  slug: lium-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.lium.io.
  name: Lium MCP Server
  slug: lium-io-mcp-yml
modified: '2026-11-17'
name: Lium
nav: Providers
network: true
overview: 'Lium publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Auth API, Default Jobs API, General APIs with JWT API, and 22 more. Tagged areas include GPU, Marketplace, Artificial Intelligence, Compute, and Cloud.


  The Lium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lium''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 27 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Lium API Rules
  rule_count: 51
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 18
  slug: lium-io-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lium-io/lium-io-2026-12-08T224946.png
security:
- kind: authentication
  name: Lium Authentication
  slug: lium-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lium Domain Security
  slug: lium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lium Vulnerability Disclosure
  slug: lium-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: lium-io-create-and-authenticate-user
  slug: lium-io-create-and-authenticate-user
  url: https://artifacts.apis.io/lium-io/skills/lium-io-create-and-authenticate-user.md
- name: lium-io-notifications-mark-read
  slug: lium-io-notifications-mark-read
  url: https://artifacts.apis.io/lium-io/skills/lium-io-notifications-mark-read.md
- name: lium-io-update-payout-address
  slug: lium-io-update-payout-address
  url: https://artifacts.apis.io/lium-io/skills/lium-io-update-payout-address.md
slug: lium-io
tags:
- GPU
- Marketplace
- Artificial Intelligence
- Compute
- Cloud
website: https://lium.io/
---
