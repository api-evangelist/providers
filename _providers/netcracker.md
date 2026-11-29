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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 145
  human_in_the_loop: 2
  name: Netcracker Agentic Access
  operation_count: 320
  slug: netcracker-agentic-access
  summary_line: 320 operations · 145 acting · 2 human-in-the-loop
api_count: 4
apis:
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for technical administration.
  name: Netcracker Admin API
  slug: netcracker-admin-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Aggregated Database Administration No Namespace Controller V 3 API from Netcracker — 3 operation(s) for aggregated database administration no namespace controller v 3.
  name: Netcracker Aggregated Database Administration No Namespace Controller V 3 API
  slug: netcracker-aggregated-database-administration-no-namespace-controller-v-3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for AI chat assistant. Each user has their own chat list; chats are persisted on the server with a configurable TTL and pinning support. Conversations support streaming responses (SSE) and automa
  name: Netcracker AI Chat API
  slug: netcracker-ai-chat-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Providing API version info
  name: Netcracker API version controller API
  slug: netcracker-api-version-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for auth integrations.
  name: Netcracker Auth API
  slug: netcracker-auth-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Allows to get list of available backups, trigger backup collector and restore some specific backup. All backup management is per namespace.
  name: Netcracker Backups administration API
  slug: netcracker-backups-administration-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Allows to configure a logic of balancing logical databases over physical.
  name: Netcracker Balancing Rules Administration V3 API
  slug: netcracker-balancing-rules-administration-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Blue Green Controller V 1 API from Netcracker — 12 operation(s) for blue green controller v 1.
  name: Netcracker Blue Green Controller V 1 API
  slug: netcracker-blue-green-controller-v-1-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Changes APIs.
  name: Netcracker Changes API
  slug: netcracker-changes-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Composite Controller API from Netcracker — 3 operation(s) for composite controller.
  name: Netcracker Composite Controller API
  slug: netcracker-composite-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Config Controller V 1 API from Netcracker — 4 operation(s) for config controller v 1.
  name: Netcracker Config Controller V 1 API
  slug: netcracker-config-controller-v-1-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: DDL and MCP contract APIs.
  name: Netcracker Contracts API
  slug: netcracker-contracts-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Allows to create, access and drop databases. This API uses classifier as a key to create and retrieve databases. Classifier is an abstract key that could be any JSON object mapping to (String -> Objec
  name: Netcracker Controller Database administration API
  slug: netcracker-controller-database-administration-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Controller for debug operations API from Netcracker — 5 operation(s) for controller for debug operations.
  name: Netcracker Controller for debug operations API
  slug: netcracker-controller-for-debug-operations-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Custom APIs.
  name: Netcracker Custom API
  slug: netcracker-custom-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller contains API for operations with already created databases, users.
  name: Netcracker Database operation controller v3 API
  slug: netcracker-database-operation-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller contains API for operations with database users.
  name: Netcracker Database users controller v3 API
  slug: netcracker-database-users-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Declarative Controller API from Netcracker — 2 operation(s) for declarative controller.
  name: Netcracker Declarative Controller API
  slug: netcracker-declarative-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Documents APIs.
  name: Netcracker Documents API
  slug: netcracker-documents-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for short-lived file downloads. Files are stored temporarily on the server and accessed via signed tokens embedded in producer responses (e.g. AI chat assistant markdown links).
  name: Netcracker Ephemeral Files API
  slug: netcracker-ephemeral-files-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Export API documentation.
  name: Netcracker Export API
  slug: netcracker-export-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller provides APIs for performing operations on existing databases and users without requiring a specific namespace in the endpoints.
  name: Netcracker Global Database Operation Controller v3 API
  slug: netcracker-global-database-operation-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: This controller contains APIs based on microservice value.
  name: Netcracker Microservice controller v3 API
  slug: netcracker-microservice-controller-v3-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: 'Provides API to migrate: database registration from another source, database passwords to external system.'
  name: Netcracker Migration controller API
  slug: netcracker-migration-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Operation groups
  name: Netcracker Operation groups API
  slug: netcracker-operation-groups-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Operations APIs.
  name: Netcracker Operations API
  slug: netcracker-operations-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for the package management.
  name: Netcracker Packages API
  slug: netcracker-packages-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Provides API to register new physical databases
  name: Netcracker Physical databases registration controller API
  slug: netcracker-physical-databases-registration-controller-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Publish version API
  name: Netcracker Publish API
  slug: netcracker-publish-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for role management.
  name: Netcracker Roles API
  slug: netcracker-roles-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Search functions.
  name: Netcracker Search API
  slug: netcracker-search-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Operations to move packages
  name: Netcracker Transition API
  slug: netcracker-transition-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: API for 'try it' functionality
  name: Netcracker Try It API
  slug: netcracker-tryit-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for user's personal settings.
  name: Netcracker User profile API
  slug: netcracker-user-profile-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for the user operations.
  name: Netcracker Users API
  slug: netcracker-users-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Published package versions API.
  name: Netcracker Versions API
  slug: netcracker-versions-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Bg Status API from Netcracker — 1 operation(s) for bg status.
  name: Netcracker Bg Status API
  slug: netcracker-bg-status-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Composite API from Netcracker — 3 operation(s) for composite.
  name: Netcracker Composite API
  slug: netcracker-composite-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Config API from Netcracker — 2 operation(s) for config.
  name: Netcracker Config API
  slug: netcracker-config-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Kafka API from Netcracker — 13 operation(s) for kafka.
  name: Netcracker Kafka API
  slug: netcracker-kafka-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Monitoring API from Netcracker — 2 operation(s) for monitoring.
  name: Netcracker Monitoring API
  slug: netcracker-monitoring-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Namespace API from Netcracker — 1 operation(s) for namespace.
  name: Netcracker Namespace API
  slug: netcracker-namespace-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Rabbit API from Netcracker — 7 operation(s) for rabbit.
  name: Netcracker Rabbit API
  slug: netcracker-rabbit-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Synchronize Tenants API from Netcracker — 1 operation(s) for synchronize tenants.
  name: Netcracker Synchronize Tenants API
  slug: netcracker-synchronize-tenants-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: The Tenants API from Netcracker — 1 operation(s) for tenants.
  name: Netcracker Tenants API
  slug: netcracker-tenants-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: Backup & Restore operations for DBaaS
  name: Netcracker Backup And Restore API
  slug: netcracker-backup-and-restore-api
- baseURL: https://{apihub}.qubership.org
  baseurl_source: declared
  description: APIs for internal documents management.
  name: Netcracker Internaldocuments API
  slug: netcracker-internaldocuments-api
artifact_total: 63
collections:
- collection_type: open
  name: APIHUB system administrators API – External
  slug: open-netcracker-qubership-apihub-admin
- collection_type: open
  name: APIHUB Registry – External API
  slug: open-netcracker-qubership-apihub-registry
- collection_type: open
  name: DBaaS Aggregator API
  slug: open-netcracker-qubership-dbaas
- collection_type: open
  name: Maas Service API
  slug: open-netcracker-qubership-maas-swagger
common:
- group: other
  href: https://artifacts.apis.io/netcracker/capabilities/netcracker-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/netcracker-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-apihub-registry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-apihub-registry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-apihub-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-apihub-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-maas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-maas-overlay.yaml
- group: other
  href: https://artifacts.apis.io/netcracker/overlays/netcracker-qubership-dbaas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netcracker-qubership-dbaas-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Netcracker/qubership-apihub-backend/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Netcracker/qubership-apihub-backend/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/Netcracker/qubership-apihub-backend/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/netcracker/agentic-access/netcracker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netcracker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netcracker/security/netcracker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netcracker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netcracker/authentication/netcracker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netcracker-authentication.yml
- group: build
  href: https://artifacts.apis.io/netcracker/packages/netcracker-packages.yml
  title: ''
  type: Packages
  url: packages/netcracker-packages.yml
- group: build
  href: https://artifacts.apis.io/netcracker/packages/netcracker-packages.yml
  title: ''
  type: SDKs
  url: packages/netcracker-packages.yml
- group: agent
  href: https://artifacts.apis.io/netcracker/mcp/netcracker-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netcracker-mcp.yml
- group: build
  href: https://artifacts.apis.io/netcracker/mcp/netcracker-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/netcracker-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/netcracker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/netcracker/llms/netcracker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netcracker-llms.txt
- group: agent
  href: https://artifacts.apis.io/netcracker/well-known/netcracker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netcracker-well-known.yml
- group: design
  href: https://artifacts.apis.io/netcracker/conventions/netcracker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netcracker-conventions.yml
- group: design
  href: https://artifacts.apis.io/netcracker/conventions/netcracker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/netcracker-conventions.yml
- group: design
  href: https://artifacts.apis.io/netcracker/errors/netcracker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netcracker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netcracker/lifecycle/netcracker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netcracker-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/netcracker/changelog/netcracker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netcracker-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://netcracker.github.io/apihub/releases/
- group: design
  href: https://artifacts.apis.io/netcracker/conformance/netcracker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netcracker-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.netcracker.com/portfolio/services/netcracker-cybersecurity
- group: auth
  href: https://artifacts.apis.io/netcracker/security/netcracker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netcracker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netcracker/security/netcracker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netcracker-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Netcracker/qubership-apihub/blob/main/SECURITY.md
- group: build
  href: https://artifacts.apis.io/netcracker/cli/netcracker-cli.yml
  title: ''
  type: CLI
  url: cli/netcracker-cli.yml
- group: design
  href: https://artifacts.apis.io/netcracker/components/netcracker-components.yml
  title: ''
  type: Components
  url: components/netcracker-components.yml
- group: design
  href: https://artifacts.apis.io/netcracker/data-model/netcracker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netcracker-data-model.yml
- group: start
  href: https://artifacts.apis.io/netcracker/sandbox/netcracker-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/netcracker-sandbox.yml
- group: other
  href: https://artifacts.apis.io/netcracker/grpc/netcracker-qubership-control-plane-bus.proto
  title: ''
  type: Protobuf
  url: grpc/netcracker-qubership-control-plane-bus.proto
- group: company
  title: ''
  type: Website
  url: https://www.netcracker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://netcracker.github.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://netcracker.github.io/apihub/deploy/
- group: operate
  title: ''
  type: Support
  url: https://github.com/Netcracker/qubership-apihub/issues
- group: build
  title: ''
  type: Postman
  url: https://github.com/Netcracker/qubership-apihub-postman-collections
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netcracker.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netcracker.com/privacy-notice
- group: operate
  title: ''
  type: ContactUs
  url: https://www.netcracker.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Netcracker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netcracker-technology
- group: company
  title: ''
  type: Blog
  url: https://www.netcracker.com/blog
- group: operate
  title: ''
  type: PressReleases
  url: https://www.netcracker.com/news/press-releases
- group: other
  title: ''
  type: ProductPage
  url: https://www.netcracker.com/portfolio/products/netcracker-api-management-integration
- group: other
  title: ''
  type: Portfolio
  url: https://www.netcracker.com/portfolio
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Netcracker/qubership-api-linter-service/blob/08730a6744a3efab7521aae436dbf0c9ff1a54d5/qubership-api-linter-service/resources/vacuum/rules/rules.yaml
- group: commercial
  href: https://artifacts.apis.io/netcracker/terms/netcracker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netcracker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netcracker/privacy/netcracker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netcracker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netcracker/compliance/netcracker-compliance.yml
  title: ''
  type: Attestations
  url: compliance/netcracker-compliance.yml
- group: other
  href: https://artifacts.apis.io/netcracker/eligibility/netcracker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netcracker-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/netcracker/data-license/netcracker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netcracker-data-license.yml
created: '2026-07-25'
description: 'Netcracker Technology is a Waltham, Massachusetts-based BSS/OSS and digital business software vendor and a wholly owned subsidiary of NEC Corporation. It sells cloud BSS, digital commerce and monetization, convergent charging, service and network orchestration, and API management and integration software to communications service providers worldwide — it is a supplier to carriers rather than a carrier itself, sitting one layer behind the operator in the telecom value chain and never touching a public developer directly. Netcracker is a long-standing TM Forum participant, claims the TM Forum Platinum Badge for Open API and "Ready for ODA" certification for its BSS/OSS portfolio, and contributed conformance toolkits to the TM Forum Open API program. Its API posture toward the outside world is honestly partner-gated: netcracker.com publishes no developer portal (developer., developers., docs., api. subdomains do not resolve; /developer, /developers and /api all return 404), no
  product OpenAPI is downloadable, and every commercial API — the TM Forum Open APIs its products implement — reaches integrators only through a customer or partner engagement. The one genuinely public, self-serve API surface Netcracker publishes is Qubership, its open-source cloud platform at github.com/Netcracker and netcracker.github.io, which ships real, downloadable OpenAPI contracts for its APIHUB API registry, integration, messaging and database services. On CAMARA, Netcracker names the standard in product marketing alongside TM Forum, MEF, ETSI, 3GPP and O-RAN and says CSPs can monetize "plug and play developer APIs, such as those from CAMARA" — but no CAMARA API is implemented, specified or callable anywhere in its public surface. That is a positioning statement, not an implementation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at {apihub-host}.
  name: Netcracker MCP Server
  slug: netcracker-mcp-yml
modified: '2026-07-25'
name: Netcracker
nav: Providers
network: true
overview: 'Netcracker publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Admin API, Aggregated Database Administration No Namespace Controller V 3 API, AI Chat API, and 44 more. Tagged areas include Telecommunications, United States, BSS, OSS, and Network Vendor.


  The Netcracker catalog on APIs.io includes 1 Spectral governance ruleset.


  Netcracker''s developer surface includes authentication, changelog, CLI, sandbox, documentation, getting-started guide, support, and 50 more developer resources.'
random_paper: 18
rules:
- authorship: provider
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Netcracker — qubership api linter service rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 10
  slug: netcracker-qubership-api-linter-service-spectral-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 20.4
      score: 35.0
      weight: 0.15
    - against: base
      contribution: 4.28
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 55.0
    catalog_earned_first_party: 15.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 63.6
    contract_quality: 56.1
    developer_ergonomics: 75.6
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 100.0
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 44.7
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 35.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/netcracker/netcracker-2026-08-07T184931.png
security:
- kind: authentication
  name: Netcracker Authentication
  slug: netcracker-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Netcracker Domain Security
  slug: netcracker-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Netcracker Vulnerability Disclosure
  slug: netcracker-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Netcracker Trust Center
  slug: netcracker-trust-center
  summary_line: PCI DSS, ISO 27001, ISO 27018, ISO 22301, SOC reporting
skill_count: 5
skills:
- name: apihub-deployment-authoring
  slug: netcracker-apihub-deployment-authoring
- name: netcracker-discover-api-operations
  slug: netcracker-discover-api-operations
- name: netcracker-provision-messaging
  slug: netcracker-provision-messaging
- name: netcracker-publish-api-version
  slug: netcracker-publish-api-version
- name: netcracker-review-api-changes
  slug: netcracker-review-api-changes
slug: netcracker
tags:
- Telecommunications
- United States
- BSS
- OSS
- Network Vendor
- API Management
- TM Forum
- OpenAPI
- CAMARA
- Standards
- Orchestration
- Monetization
- Open Source
website: https://www.netcracker.com/
---
