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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 134
  human_in_the_loop: 15
  name: AI Arena Agentic Access
  operation_count: 248
  slug: ai-arena-agentic-access
  summary_line: 248 operations · 134 acting · 15 human-in-the-loop
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: Price books, plans, credits and invoices
  name: AI Arena Billing API
  slug: ai-arena-billing-api
- baseURL: /
  baseurl_source: spec
  description: Model/environment compatibility and perturbation catalogs
  name: AI Arena Catalog API
  slug: ai-arena-catalog-api
- baseURL: /
  baseurl_source: spec
  description: The Clusters API from AI Arena, for clusters.
  name: AI Arena Clusters API
  slug: ai-arena-clusters-api
- baseURL: /
  baseurl_source: spec
  description: Organization storage connections (Hugging Face, S3, GCS)
  name: AI Arena Connections API
  slug: ai-arena-connections-api
- baseURL: /
  baseurl_source: spec
  description: Website contact form
  name: AI Arena Contact API
  slug: ai-arena-contact-api
- baseURL: /
  baseurl_source: spec
  description: Evaluation execution and results
  name: AI Arena Evaluations API
  slug: ai-arena-evaluations-api
- baseURL: /
  baseurl_source: spec
  description: Registry repos as browsable, runnable models and environments
  name: AI Arena Hub API
  slug: ai-arena-hub-api
- baseURL: /
  baseurl_source: spec
  description: Current caller context
  name: AI Arena Identity API
  slug: ai-arena-identity-api
- baseURL: /
  baseurl_source: spec
  description: External product integrations
  name: AI Arena Integrations API
  slug: ai-arena-integrations-api
- baseURL: /
  baseurl_source: spec
  description: Platform organization provisioning
  name: AI Arena Organizations API
  slug: ai-arena-organizations-api
- baseURL: /
  baseurl_source: spec
  description: Platform administration
  name: AI Arena Platform API
  slug: ai-arena-platform-api
- baseURL: /
  baseurl_source: spec
  description: 'Saved selections for launching evaluations: whole-evaluation presets plus reusable model and environment picks'
  name: AI Arena Presets API
  slug: ai-arena-presets-api
- baseURL: /
  baseurl_source: spec
  description: Evaluation project organization
  name: AI Arena Projects API
  slug: ai-arena-projects-api
- baseURL: /
  baseurl_source: spec
  description: Managed container registry integration
  name: AI Arena Registry API
  slug: ai-arena-registry-api
- baseURL: /
  baseurl_source: spec
  description: Service health and discovery
  name: AI Arena System API
  slug: ai-arena-system-api
artifact_total: 92
asyncapis:
- description: ''
  name: Ai Arena Webhooks
  slug: ai-arena-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/ai-arena/agentic-access/ai-arena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ai-arena-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ai-arena/rules/ai-arena-rules.yml
  title: ''
  type: Spectral
  url: rules/ai-arena-rules.yml
- group: design
  href: https://artifacts.apis.io/ai-arena/json-ld/ai-arena-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ai-arena-context.jsonld
- group: design
  href: https://artifacts.apis.io/ai-arena/vocabulary/ai-arena-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai-arena-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ai-arena/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ai-arena/asyncapi/ai-arena-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ai-arena-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ai-arena/data-model/ai-arena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai-arena-data-model.yml
- group: design
  href: https://artifacts.apis.io/ai-arena/errors/ai-arena-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai-arena-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ai-arena/mcp/ai-arena-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ai-arena-mcp.yml
- group: other
  href: https://artifacts.apis.io/ai-arena/hosts/ai-arena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-arena-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-arena/vendors/ai-arena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-arena-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiarena.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rlmesh.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rlmesh.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rlmesh.dev/en/v0.1.0-rc.2/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rlmesh.dev/en/v0.1.0-rc.2/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArenaX-Labs
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@aiarena
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.rlmesh.dev/en/v0.1.0-rc.2/compatibility/
- group: other
  href: https://artifacts.apis.io/ai-arena/grpc/ai-arena-grpc.yml
  title: ''
  type: Protobuf
  url: grpc/ai-arena-grpc.yml
- group: build
  href: https://artifacts.apis.io/ai-arena/cli/ai-arena-cli.yml
  title: ''
  type: CLI
  url: cli/ai-arena-cli.yml
- group: operate
  href: https://artifacts.apis.io/ai-arena/changelog/ai-arena-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-arena-changelog.yml
- group: design
  href: https://artifacts.apis.io/ai-arena/lifecycle/ai-arena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ai-arena-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.rlmesh.dev/en/v0.1.0-rc.2/compatibility/
- group: design
  href: https://artifacts.apis.io/ai-arena/conformance/ai-arena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-arena-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ai-arena/authentication/ai-arena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai-arena-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ai-arena/security/ai-arena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-arena-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ArenaX-Labs/rlmesh/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/ai-arena/security/ai-arena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-arena-domain-security.yml
created: '2026-07-17'
description: 'AI Arena is a web3/AI gaming company built by ArenaX Labs, backed by Paradigm and Framework Ventures. Its flagship title, AI Arena, is an Ethereum/Arbitrum-native PvP fighting game where players purchase, train through imitation learning, and battle characters powered by real artificial intelligence, with a native $NRN (Neuron) token and an on-chain marketplace for AI models. Beyond the game, ArenaX Labs ships developer infrastructure for reinforcement learning: RLMesh, an open-source, Gymnasium-compatible framework that connects RL models to environments across process, dependency, and machine boundaries over a gRPC wire protocol (rlmesh-wire-v1), with Python and Rust SDKs; and SAI (competesai.com), a gamified RL research and competition platform with its own CLI. This profile was enriched by the API Evangelist pipeline from public sources — GitHub, package registries, and the RLMesh documentation.'
image: https://raw.githubusercontent.com/api-evangelist/ai-arena/refs/heads/main/images/ai-arena.jpg
json_schemas:
- name: AdapterPlan
  property_count: 2
  slug: ai-arena-adapter-plan
- name: AttemptMetric
  property_count: 11
  slug: ai-arena-attempt-metric
- name: BillingOverview
  property_count: 10
  slug: ai-arena-billing-overview
- name: BillingUsage
  property_count: 8
  slug: ai-arena-billing-usage
- name: ClaimClusterJoinResponse
  property_count: 7
  slug: ai-arena-claim-cluster-join-response
- name: ClusterWarmPoolRequest
  property_count: 6
  slug: ai-arena-cluster-warm-pool-request
- name: CompatibilityMatrix
  property_count: 7
  slug: ai-arena-compatibility-matrix
- name: ConnectionEvent
  property_count: 9
  slug: ai-arena-connection-event
- name: Connection
  property_count: 17
  slug: ai-arena-connection
- name: ConnectionSetup
  property_count: 7
  slug: ai-arena-connection-setup
- name: ContactRequest
  property_count: 6
  slug: ai-arena-contact-request
- name: ContactResponse
  property_count: 1
  slug: ai-arena-contact-response
- name: CreateConnectionRequest
  property_count: 13
  slug: ai-arena-create-connection-request
- name: CurrentOrganization
  property_count: 6
  slug: ai-arena-current-organization
- name: EvaluationCost
  property_count: 11
  slug: ai-arena-evaluation-cost
- name: EvaluationListItem
  property_count: 28
  slug: ai-arena-evaluation-list-item
- name: EvaluationPreview
  property_count: 8
  slug: ai-arena-evaluation-preview
- name: EvaluationRequest
  property_count: 18
  slug: ai-arena-evaluation-request
- name: Evaluation
  property_count: 32
  slug: ai-arena-evaluation
- name: HFRepo
  property_count: 7
  slug: ai-arena-hfrepo
- name: InfoResponse
  property_count: 5
  slug: ai-arena-info-response
- name: Invoice
  property_count: 17
  slug: ai-arena-invoice
- name: InvoiceSummary
  property_count: 16
  slug: ai-arena-invoice-summary
- name: MeOrganizationUsage
  property_count: 7
  slug: ai-arena-me-organization-usage
- name: MeResponse
  property_count: 4
  slug: ai-arena-me-response
- name: OrganizationAccess
  property_count: 6
  slug: ai-arena-organization-access
- name: OrganizationAPIKey
  property_count: 8
  slug: ai-arena-organization-apikey
- name: OrganizationBilling
  property_count: 10
  slug: ai-arena-organization-billing
- name: OrganizationCluster
  property_count: 18
  slug: ai-arena-organization-cluster
- name: OrganizationDetail
  property_count: 15
  slug: ai-arena-organization-detail
- name: OrganizationMember
  property_count: 8
  slug: ai-arena-organization-member
- name: OrganizationMembersResponse
  property_count: 4
  slug: ai-arena-organization-members-response
- name: OwnEvaluationCharge
  property_count: 11
  slug: ai-arena-own-evaluation-charge
- name: OwnedCluster
  property_count: 26
  slug: ai-arena-owned-cluster
- name: OwnedProvisionedCluster
  property_count: 3
  slug: ai-arena-owned-provisioned-cluster
- name: PageCursor
  property_count: 0
  slug: ai-arena-page-cursor
- name: PerturbationCatalog
  property_count: 3
  slug: ai-arena-perturbation-catalog
- name: PlatformCluster
  property_count: 30
  slug: ai-arena-platform-cluster
- name: PlatformExpenses
  property_count: 11
  slug: ai-arena-platform-expenses
- name: PlatformSettingsView
  property_count: 4
  slug: ai-arena-platform-settings-view
- name: PresetKind
  property_count: 0
  slug: ai-arena-preset-kind
- name: PresetPerturbations
  property_count: 4
  slug: ai-arena-preset-perturbations
- name: Preset
  property_count: 13
  slug: ai-arena-preset
- name: PresetSettings
  property_count: 5
  slug: ai-arena-preset-settings
- name: PresetWarm
  property_count: 5
  slug: ai-arena-preset-warm
- name: ProbeRun
  property_count: 18
  slug: ai-arena-probe-run
- name: Project
  property_count: 5
  slug: ai-arena-project
- name: RecentCheckpoint
  property_count: 3
  slug: ai-arena-recent-checkpoint
- name: RecordSpec
  property_count: 2
  slug: ai-arena-record-spec
- name: RegisterExternalRepoRequest
  property_count: 4
  slug: ai-arena-register-external-repo-request
- name: registryEventData
  property_count: 3
  slug: ai-arena-registry-event-data
- name: RegistryRepository
  property_count: 3
  slug: ai-arena-registry-repository
- name: RemoveMemberResponse
  property_count: 2
  slug: ai-arena-remove-member-response
- name: RepoCounts
  property_count: 5
  slug: ai-arena-repo-counts
- name: Repo
  property_count: 22
  slug: ai-arena-repo
- name: RepoVariantOverride
  property_count: 3
  slug: ai-arena-repo-variant-override
- name: SetOrganizationAccessRequest
  property_count: 6
  slug: ai-arena-set-organization-access-request
- name: SetOrganizationLimitsRequest
  property_count: 8
  slug: ai-arena-set-organization-limits-request
- name: Status
  property_count: 2
  slug: ai-arena-status
- name: UpdateConnectionRequest
  property_count: 8
  slug: ai-arena-update-connection-request
- name: VariantResolution
  property_count: 9
  slug: ai-arena-variant-resolution
- name: Version
  property_count: 3
  slug: ai-arena-version
- name: WebhookSubscription
  property_count: 6
  slug: ai-arena-webhook-subscription
- name: Workload
  property_count: 26
  slug: ai-arena-workload
jsonld:
- class_count: 120
  name: Ai Arena Context
  property_count: 302
  slug: ai-arena-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.rlmesh.dev over HTTP.
  name: AI Arena MCP Server
  slug: ai-arena
modified: '2026-07-17'
name: AI Arena
nav: Providers
network: true
overview: 'AI Arena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Billing API, Catalog API, Clusters API, and 12 more. Tagged areas include Company, Gaming, Web3, Artificial Intelligence, and Reinforcement Learning.


  The AI Arena catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AI Arena''s developer surface includes documentation, API reference, getting-started guide, engineering blog, CLI, changelog, authentication, and 22 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: AI Arena API Rules
  rule_count: 63
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 17
  slug: ai-arena-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.89
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 62.2
    discoverability: 58.3
    operational_transparency: 47.6
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ai-arena/ai-arena-2026-07-25T195331.png
security:
- kind: authentication
  name: AI Arena Authentication
  slug: ai-arena-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: AI Arena Domain Security
  slug: ai-arena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Arena Vulnerability Disclosure
  slug: ai-arena-vulnerability-disclosure
  summary_line: contact published
skill_count: 5
skills:
- name: ai-arena-billing-view-organization
  slug: ai-arena-billing-view-organization
  url: https://artifacts.apis.io/ai-arena/skills/ai-arena-billing-view-organization.md
- name: ai-arena-create-and-set-default-project
  slug: ai-arena-create-and-set-default-project
  url: https://artifacts.apis.io/ai-arena/skills/ai-arena-create-and-set-default-project.md
- name: ai-arena-manage-webhook-subscriptions
  slug: ai-arena-manage-webhook-subscriptions
  url: https://artifacts.apis.io/ai-arena/skills/ai-arena-manage-webhook-subscriptions.md
- name: ai-arena-probe-repo
  slug: ai-arena-probe-repo
  url: https://artifacts.apis.io/ai-arena/skills/ai-arena-probe-repo.md
- name: ai-arena-provision-and-configure-organization
  slug: ai-arena-provision-and-configure-organization
  url: https://artifacts.apis.io/ai-arena/skills/ai-arena-provision-and-configure-organization.md
slug: ai-arena
tags:
- Company
- Gaming
- Web3
- Artificial Intelligence
- Reinforcement Learning
- Machine Learning
- gRPC
- SDK
- Developer Tools
website: https://www.aiarena.io
---
