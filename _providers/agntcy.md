---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: AGNTCY Agentic Access
  operation_count: 106
  slug: agntcy-agentic-access
  summary_line: 106 operations · 49 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: Distributed announce and discovery of multi-agent systems. gRPC-first, with services for storage (content-addressed by CID), routing over a DHT, structured search, signing and verification, domain nam
  name: Agent Directory (DIR)
  slug: agent-directory-dir
- baseURL: https://{acp-agent-server-host}
  baseurl_source: declared
  description: Agents are AI workflows that can be configured and/or executed on this server. This means that a client of this server can start a Run on any of the Agents supported by this server. Each agent may sup
  name: AGNTCY Agents API
  slug: agntcy-agents-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: AppService manages apps.
  name: AGNTCY App Service API
  slug: agntcy-appservice-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: BadgeService manages badges.
  name: AGNTCY Badge Service API
  slug: agntcy-badgeservice-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The Classes and Objects API from AGNTCY — 4 operation(s) for classes and objects.
  name: AGNTCY Classes and Objects API
  slug: agntcy-classes-and-objects-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: DeviceService manages device.
  name: AGNTCY Device Service API
  slug: agntcy-deviceservice-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: IdService is the service that provides ID operations.
  name: AGNTCY ID Service API
  slug: agntcy-idservice-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: IssuerService is the service that provides ISSUER node operations.
  name: AGNTCY Issuer Service API
  slug: agntcy-issuerservice-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The JSON Schema API from AGNTCY — 4 operation(s) for json schema.
  name: AGNTCY JSON Schema API
  slug: agntcy-json-schema-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: PolicyService manages policy.
  name: AGNTCY Policy Service API
  slug: agntcy-policyservice-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The Sample Data API from AGNTCY — 4 operation(s) for sample data.
  name: AGNTCY Sample Data API
  slug: agntcy-sample-data-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The Schema API from AGNTCY — 8 operation(s) for schema.
  name: AGNTCY Schema API
  slug: agntcy-schema-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: SettingsService manages settings.
  name: AGNTCY Settings Service API
  slug: agntcy-settingsservice-api
- baseURL: https://{acp-agent-server-host}
  baseurl_source: declared
  description: A Run represents an execution of an agent. The output of a Run can be a final result or an interrupt. Result from a run can be retrieved by polling or by blocking and waiting for the result. See `Run`
  name: AGNTCY Stateless Runs API
  slug: agntcy-stateless-runs-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The Taxonomy API from AGNTCY — 3 operation(s) for taxonomy.
  name: AGNTCY Taxonomy API
  slug: agntcy-taxonomy-api
- baseURL: https://{acp-agent-server-host}
  baseurl_source: declared
  description: Thread Runs are runs created on a thread. A Thread Run can be created on a thread **only** if there is no run in the `pending` status on the same thread, i.e. if the thread is in the state `idle` Note
  name: AGNTCY Thread Runs API
  slug: agntcy-thread-runs-api
- baseURL: https://{acp-agent-server-host}
  baseurl_source: declared
  description: If supported by the involved agents, Run can be grouped in Threads. When a run is executed on a thread is called Thread Run. At the end of a Thread Run, the server keeps a thread state associated to t
  name: AGNTCY Threads API
  slug: agntcy-threads-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The Translation API from AGNTCY — 4 operation(s) for translation.
  name: AGNTCY Translation API
  slug: agntcy-translation-api
- baseURL: https://schema.oasf.outshift.com/api
  baseurl_source: declared
  description: The Validation API from AGNTCY — 4 operation(s) for validation.
  name: AGNTCY Validation API
  slug: agntcy-validation-api
- baseURL: https://{identity-service-host}
  baseurl_source: declared
  description: VC is the service that provides VC operations.
  name: AGNTCY Vc Service API
  slug: agntcy-vcservice-api
- baseURL: https://{acp-agent-server-host}
  baseurl_source: declared
  description: AuthService manages auth.
  name: AGNTCY Auth Service API
  slug: agntcy-auth-service-api
artifact_total: 46
asyncapis:
- description: ''
  name: Agntcy Events
  slug: agntcy-events
common:
- group: commercial
  href: https://artifacts.apis.io/agntcy/finops/agntcy-finops.yml
  title: ''
  type: FinOps
  url: finops/agntcy-finops.yml
- group: design
  href: https://artifacts.apis.io/agntcy/rules/agntcy-rules.yml
  title: ''
  type: Spectral
  url: rules/agntcy-rules.yml
- group: design
  href: https://artifacts.apis.io/agntcy/json-ld/agntcy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agntcy-context.jsonld
- group: design
  href: https://artifacts.apis.io/agntcy/vocabulary/agntcy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agntcy-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-slim-data-plane-v1-data_plane.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-slim-data-plane-v1-data_plane.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-slim-controlplane-v1-controlplane.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-slim-controlplane-v1-controlplane.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-slim-controller-v1-controller.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-slim-controller-v1-controller.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-slim-channel-manager-v1-commands.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-slim-channel-manager-v1-commands.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-oasf-types-v1-skill.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-oasf-types-v1-skill.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-oasf-types-v1-module.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-oasf-types-v1-module.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-oasf-types-v1-locator.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-oasf-types-v1-locator.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-oasf-types-v1-domain.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-oasf-types-v1-domain.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-oasf-types-v1-descriptor.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-oasf-types-v1-descriptor.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-node-v1alpha1-vc_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-node-v1alpha1-vc_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-node-v1alpha1-issuer_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-node-v1alpha1-issuer_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-issuer-v1alpha1-local_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-issuer-v1alpha1-local_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-core-v1alpha1-vc.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-core-v1alpha1-vc.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-core-v1alpha1-mcp.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-core-v1alpha1-mcp.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-core-v1alpha1-jwk.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-core-v1alpha1-jwk.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-core-v1alpha1-issuer.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-core-v1alpha1-issuer.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-core-v1alpha1-id.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-core-v1alpha1-id.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-identity-core-v1alpha1-errors.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-identity-core-v1alpha1-errors.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-store-v1-sync_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-store-v1-sync_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-store-v1-store_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-store-v1-store_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-sign-v1-sign_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-sign-v1-sign_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-security-v1-scan_report.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-security-v1-scan_report.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-search-v1-search_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-search-v1-search_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-runtime-v1-discovery_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-runtime-v1-discovery_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-routing-v1-routing_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-routing-v1-routing_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-routing-v1-publication_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-routing-v1-publication_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-naming-v1-naming_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-naming-v1-naming_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-events-v1-event_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-events-v1-event_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-core-v1-rules.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-core-v1-rules.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-core-v1-referrer.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-core-v1-referrer.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-core-v1-record.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-core-v1-record.proto
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/agntcy-dir-catalog-v1-ai_finder_service.proto
  title: ''
  type: Protobuf
  url: grpc/agntcy-dir-catalog-v1-ai_finder_service.proto
- group: other
  href: https://artifacts.apis.io/agntcy/hosts/agntcy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agntcy-hosts.yml
- group: build
  href: https://artifacts.apis.io/agntcy/integrations/agntcy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agntcy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agntcy/vendors/agntcy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agntcy-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cisco.com/
- group: other
  href: https://artifacts.apis.io/agntcy/capabilities/agntcy-capability-edges.yml
  title: AGNTCY Business Capability Map
  type: CapabilityMap
  url: capabilities/agntcy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agntcy/overlays/agntcy-oasf-schema-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agntcy-oasf-schema-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agntcy/overlays/agntcy-identity-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agntcy-identity-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agntcy/overlays/agntcy-identity-node-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agntcy-identity-node-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agntcy/agentic-access/agntcy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agntcy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agntcy/security/agntcy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agntcy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agntcy/authentication/agntcy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agntcy-authentication.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://agntcy.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agntcy.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agntcy.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agntcy
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/agntcy/dir-mcp
- group: company
  title: ''
  type: Website
  url: https://outshift.cisco.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: build
  href: https://artifacts.apis.io/agntcy/packages/agntcy-packages.yml
  title: ''
  type: Packages
  url: packages/agntcy-packages.yml
- group: build
  href: https://artifacts.apis.io/agntcy/packages/agntcy-packages.yml
  title: ''
  type: SDKs
  url: packages/agntcy-packages.yml
- group: agent
  href: https://artifacts.apis.io/agntcy/mcp/agntcy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agntcy-mcp.yml
- group: build
  href: https://artifacts.apis.io/agntcy/mcp/agntcy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agntcy-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/agntcy/overlays/agntcy-acp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agntcy-acp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agntcy/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: design
  href: https://artifacts.apis.io/agntcy/conformance/agntcy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agntcy-conformance.yml
- group: design
  href: https://artifacts.apis.io/agntcy/errors/agntcy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agntcy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agntcy/lifecycle/agntcy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agntcy-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agntcy/security/agntcy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agntcy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/agntcy/dir/blob/main/SECURITY.md
- group: start
  href: https://artifacts.apis.io/agntcy/sandbox/agntcy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agntcy-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://schema.oasf.outshift.com/doc
- group: design
  href: https://artifacts.apis.io/agntcy/conventions/agntcy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agntcy-conventions.yml
- group: design
  href: https://artifacts.apis.io/agntcy/conventions/agntcy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agntcy-conventions.yml
- group: operate
  href: https://artifacts.apis.io/agntcy/changelog/agntcy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agntcy-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://agntcy.org/changelog
- group: build
  href: https://artifacts.apis.io/agntcy/cli/agntcy-cli.yml
  title: ''
  type: CLI
  url: cli/agntcy-cli.yml
- group: design
  href: https://artifacts.apis.io/agntcy/data-model/agntcy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agntcy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/agntcy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/agntcy/rate-limits/agntcy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agntcy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agntcy/plans/agntcy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agntcy-plans-pricing.yml
- group: docs
  href: https://artifacts.apis.io/agntcy/json-schema/agntcy-oasf-record.json
  title: ''
  type: JSONSchema
  url: json-schema/agntcy-oasf-record.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agntcy.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://dir.agntcy.org/latest/dir/dir-quickstart/
- group: operate
  title: ''
  type: Support
  url: https://github.com/orgs/agntcy/discussions
- group: operate
  title: ''
  type: Community
  url: https://join.slack.com/t/agntcy/shared_invite/zt-3xozr6nzq-i6LXv2P8l2kVW4_Prnny2w
- group: company
  title: ''
  type: Blog
  url: https://agntcy.org/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lfprojects.org/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lfprojects.org/policies/privacy-policy/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/agntcy
- group: other
  title: ''
  type: Governance
  url: https://github.com/agntcy/governance
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: learn
  title: ''
  type: Video
  url: https://www.youtube.com/playlist?list=PL49BrgsjXg5qVeRVqlX9O74W02q3c8fow
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agntcy/agentic-apps
created: '2026-08-19'
description: 'AGNTCY is the open collective for agent interoperability, initiated by Outshift — Cisco''s incubation group — and governed under the Linux Foundation (LF Projects, LLC), developed in the open across 52 public repositories. It publishes specifications rather than a product API: OASF (Open Agentic Schema Framework) for describing agents with a versioned record schema and skill/domain taxonomies, the Agent Directory (DIR) for announcing and discovering multi-agent systems over gRPC, SLIM (Secure Low-Latency Interactive Messaging) as a transport, the Agent Connect Protocol (ACP) as a REST interface for invoking remote agents, and an Identity layer that issues and verifies W3C Verifiable Credential badges for agents, MCP servers and tools. One AGNTCY-operated API exists — the OASF Schema Server at schema.oasf.outshift.com, unauthenticated and callable by anyone; everything else is a specification you implement or software you deploy yourself. It ships SDKs in Python, JavaScript,
  Go, Rust and .NET, a local-stdio MCP server for the Agent Directory, and SLIMRPC transports for the A2A SDKs in five languages. Everything is Apache-2.0; there is no pricing, no paid tier and no commercial plan.'
finops:
- has_sources: true
  method: derived
  name: AGNTCY Finops
  primary_unit: ''
  service_category: ''
  slug: agntcy-finops
  template: true
image: https://agntcy.org/logo/preview-thumbnail-new.png
json_schemas:
- name: Agntcy Identity Badge Claims.Jsonschema
  property_count: 2
  slug: agntcy-identity-badge-claims.jsonschema
- name: Agntcy Identity Credential Content.Jsonschema
  property_count: 2
  slug: agntcy-identity-credential-content.jsonschema
- name: Agntcy Oasf Dictionary
  property_count: 0
  slug: agntcy-oasf-dictionary
- name: Agntcy Oasf Locator
  property_count: 0
  slug: agntcy-oasf-locator
- name: Agntcy Oasf Record
  property_count: 0
  slug: agntcy-oasf-record
- name: ClientConfig
  property_count: 16
  slug: agntcy-slim-client-config.schema
- name: ServerConfig
  property_count: 11
  slug: agntcy-slim-server-config.schema
jsonld:
- class_count: 99
  name: Agntcy Context
  property_count: 159
  slug: agntcy-context
layout: provider
mcp_servers:
- description: ''
  name: AGNTCY MCP Server
  slug: dir-mcp
- description: Local (stdio) MCP server requiring OAuth; 12 tools listed.
  name: AGNTCY MCP Server
  slug: dir-mcp-server
modified: '2026-08-19'
name: AGNTCY
nav: Providers
network: true
overview: 'AGNTCY publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agents API, App Service API, Badge Service API, and 18 more. Tagged areas include AI Agents, Interoperability, Specification, Open Source, and Agent Discovery.


  The AGNTCY catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AGNTCY''s developer surface includes authentication, developer portal, documentation, API reference, sandbox, developer console, changelog, and 83 more developer resources.'
plans:
- name: AGNTCY Plans Pricing
  plan_count: 0
  slug: agntcy-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: AGNTCY Rate Limits
  slug: agntcy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AGNTCY API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 10
  slug: agntcy-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.45
  coverage:
    artifact_dirs: 44
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 80.8
    discoverability: 68.3
    operational_transparency: 42.9
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/agntcy/agntcy-2026-09-02T144115.png
security:
- kind: authentication
  name: AGNTCY Authentication
  slug: agntcy-authentication
  summary_line: apiKey/http/openIdConnect/mutualTLS/none · 2 schemes
- kind: domain-security
  name: AGNTCY Domain Security
  slug: agntcy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AGNTCY Vulnerability Disclosure
  slug: agntcy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: invoke-a-remote-agent-over-the-agent-connect-protocol
  slug: agntcy-invoke-agent-over-acp
  url: https://artifacts.apis.io/agntcy/skills/agntcy-invoke-agent-over-acp.md
- name: issue-and-verify-an-agntcy-identity-badge
  slug: agntcy-issue-and-verify-agent-badge
  url: https://artifacts.apis.io/agntcy/skills/agntcy-issue-and-verify-agent-badge.md
- name: navigate-the-oasf-skill-and-domain-taxonomy
  slug: agntcy-navigate-oasf-taxonomy
  url: https://artifacts.apis.io/agntcy/skills/agntcy-navigate-oasf-taxonomy.md
- name: Publish and discover an agent in the Agent Directory
  slug: agntcy-publish-and-discover-in-directory
  url: https://artifacts.apis.io/agntcy/skills/agntcy-publish-and-discover-in-directory.md
- name: run-a-stateful-acp-conversation-on-a-thread
  slug: agntcy-run-stateful-acp-thread
  url: https://artifacts.apis.io/agntcy/skills/agntcy-run-stateful-acp-thread.md
- name: validate-an-oasf-agent-record
  slug: agntcy-validate-oasf-record
  url: https://artifacts.apis.io/agntcy/skills/agntcy-validate-oasf-record.md
slug: agntcy
tags:
- AI Agents
- Interoperability
- Specification
- Open Source
- Agent Discovery
- Identity
- Agent Directory
- MCP
- A2A
- OpenAPI
- gRPC
- Protocol Buffers
- Verifiable Credentials
- Schema
- Taxonomy
- Messaging
- Observability
- Linux Foundation
website: https://outshift.cisco.com/
---
