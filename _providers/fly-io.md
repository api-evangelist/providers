---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 2
  name: Fly Io Agentic Access
  operation_count: 111
  slug: fly-io-agentic-access
  summary_line: 111 operations · 70 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: The Fly.io Machines API is a low-level REST interface for provisioning and managing Fly Machines, which are fast-booting virtual machines that run on Fly.io's global edge infrastructure. It provides e
  name: Fly.io Machines API
  slug: machines-api
- description: The Fly.io GraphQL API provides a programmatic interface for managing Fly.io platform resources including applications, IP address allocations, organizations, and networking configuration. The endpoin
  name: Fly.io GraphQL API
  slug: graphql-api
- baseURL: https://api.example.com
  baseurl_source: declared
  description: The Fly.io Extensions API is a provider-facing HTTP interface that enables third-party services to integrate with the Fly.io platform as extension providers. When a Fly.io user provisions an extension
  name: Fly.io Extensions API
  slug: extensions-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: Operations for creating, listing, and deleting Fly Apps. Every Fly Machine belongs to a Fly App, which groups related Machines together.
  name: fly-io Apps API
  slug: fly-io-apps-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: Single sign-on operations allowing Fly.io users to access provider dashboards using their Fly.io credentials via OAuth.
  name: fly-io SSO API
  slug: fly-io-sso-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for requesting OpenID Connect (OIDC) tokens from third-party services, enabling Fly Machines to authenticate to external systems using workload identity.
  name: fly-io Tokens API
  slug: fly-io-tokens-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: Operations for managing persistent storage volumes that can be attached to Fly Machines. Volumes provide durable block storage that persists across Machine restarts.
  name: fly-io Volumes API
  slug: fly-io-volumes-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: Webhook endpoints for bidirectional event delivery between Fly.io and extension providers. Both sides sign their webhook payloads using HMAC-SHA256 for verification.
  name: fly-io Webhooks API
  slug: fly-io-webhooks-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: Fly.io platform OAuth endpoints used during the single sign-on flow to authorize users and exchange tokens.
  name: Fly Io O Auth API
  slug: fly-io-oauth-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: The Organizations API from Fly Io — 2 operation(s) for organizations.
  name: Fly Io Organizations API
  slug: fly-io-organizations-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Platform API from Fly Io — 2 operation(s) for platform.
  name: Fly Io Platform API
  slug: fly-io-platform-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: Create and manage Postgres clusters, including databases, users, extensions, backups, and app attachments.
  name: Fly Io Postgres Clusters API
  slug: fly-io-postgres-clusters-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: The Secrets API from Fly Io — 9 operation(s) for secrets.
  name: Fly Io Secrets API
  slug: fly-io-secrets-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: 'This site hosts documentation generated from the Fly.io Machines API OpenAPI specification. Visit our complete [Machines API docs](https://fly.io/docs/machines/api/certificates-resource/) for details '
  name: Fly Io TLS Certificates API
  slug: fly-io-tls-certificates-api
- baseURL: https://api.machines.dev
  baseurl_source: declared
  description: The Mpp API from Fly Io, for mpp.
  name: Fly Io Mpp API
  slug: fly-io-mpp-api
artifact_total: 130
asyncapis:
- description: 'WebSocket surface of the Sprites API: exec sessions, TCP port tunnelling, filesystem watching, port watching, and the multiplexed control channel. ## Perspective Operations are documented from the per'
  name: 'Sprites API: WebSocket'
  slug: fly-io-extensions-asyncapi
- description: 'WebSocket surface of the Sprites API: exec sessions, TCP port tunnelling, filesystem watching, port watching, and the multiplexed control channel. ## Perspective Operations are documented from the per'
  name: 'Sprites API: WebSocket'
  slug: fly-io-extensions-webhooks-asyncapi
collections:
- collection_type: open
  name: Fly.io Extensions Apps API
  slug: open-fly-io-apps-api
- collection_type: open
  name: Fly.io Apps Extensions API
  slug: open-fly-io-extensions-api
- collection_type: open
  name: Fly.io Extensions Apps Machines API
  slug: open-fly-io-machines-api
- collection_type: open
  name: Fly.io Extensions Apps OAuth API
  slug: open-fly-io-oauth-api
- collection_type: open
  name: Fly.io Extensions Apps SSO API
  slug: open-fly-io-sso-api
- collection_type: open
  name: Fly.io Extensions Apps Tokens API
  slug: open-fly-io-tokens-api
- collection_type: open
  name: Fly.io Extensions Apps Volumes API
  slug: open-fly-io-volumes-api
- collection_type: open
  name: Fly.io Extensions Apps Webhooks API
  slug: open-fly-io-webhooks-api
common:
- group: docs
  href: https://artifacts.apis.io/fly-io/asyncapi/fly-io-extensions-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/fly-io-extensions-asyncapi.yml
- group: build
  href: https://artifacts.apis.io/fly-io/packages/fly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fly-io/packages/fly-io-packages.yml
  title: ''
  type: Packages
  url: packages/fly-io-packages.yml
- group: other
  href: https://artifacts.apis.io/fly-io/vendors/fly-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fly-io-vendors.yml
- group: design
  href: https://artifacts.apis.io/fly-io/rules/fly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fly-io/rules/fly-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fly-io-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fly-io/rules/fly-io-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fly-io-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fly-io/vocabulary/fly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fly-io/asyncapi/fly-io-extensions-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/fly-io-extensions-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/fly-io/data-model/fly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fly-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fly-io/cli/fly-io-cli.yml
  title: ''
  type: CLI
  url: cli/fly-io-cli.yml
- group: design
  href: https://artifacts.apis.io/fly-io/conventions/fly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fly-io/conventions/fly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fly-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fly.io/security/
- group: auth
  title: ''
  type: Security
  url: https://docs.fly.io/security
- group: design
  href: https://artifacts.apis.io/fly-io/errors/fly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fly-io/conformance/fly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fly-io/llms/fly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fly-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fly-io/a2a/fly-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fly-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/fly-io/well-known/fly-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fly-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fly-io/well-known/fly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fly-io/hosts/fly-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fly-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fly-io/integrations/fly-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fly-io-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fly.io/legal/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://fly.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://fly.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://fly.io/news/
- group: start
  title: ''
  type: Login
  url: https://fly.io/app/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://fly.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fly.io/sprites/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fly.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fly.io
- group: commercial
  href: https://artifacts.apis.io/fly-io/plans/fly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fly-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fly-io/rate-limits/fly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fly-io/finops/fly-io-finops.yml
  title: ''
  type: FinOps
  url: finops/fly-io-finops.yml
- group: other
  href: https://artifacts.apis.io/fly-io/capabilities/fly-io-capability-edges.yml
  title: Fly Io Business Capability Map
  type: CapabilityMap
  url: capabilities/fly-io-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://fly.io
- group: agent
  href: https://artifacts.apis.io/fly-io/agentic-access/fly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fly-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fly-io/security/fly-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fly-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fly-io/security/fly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fly-io/security/fly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fly-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fly-io/authentication/fly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fly-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superfly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fly-io
- group: docs
  href: https://artifacts.apis.io/fly-io/json-schema/fly-io-machine-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fly-io-machine-schema.json
- group: docs
  href: https://artifacts.apis.io/fly-io/json-schema/fly-io-volume-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fly-io-volume-schema.json
- group: design
  href: https://artifacts.apis.io/fly-io/json-ld/fly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fly-io-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://fly.io/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/fly-io/compliance/fly-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fly-io-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fly.io/.well-known/agent-skills/index.json
description: Fly.io provides hardware‑isolated virtual machines and sandboxes that developers can use to deploy web apps, APIs, and AI agents. Its platform includes App VMs, Fly Machines, managed Postgres, Redis, object storage, and private networking across 18 global regions. The service targets engineering teams and organizations that need edge‑deployed compute and integrated storage solutions.
features:
- 'Shared CPU machines: shared-cpu-1x to 8x with 256MB-16GB RAM'
- 'Performance CPU machines: performance-1x to 16x with 2GB-128GB RAM'
- Per-second billing while machines run
- 'Stopped machines: $0.15/GB rootfs per 30 days'
- 'Volumes: $0.15/GB/month persistent storage'
- 'Snapshots: $0.08/GB/month (10 GB free)'
- 'Egress: $0.02-$0.12/GB (region-grouped)'
- 'Dedicated IPv4: $2/month; unlimited Anycast IPv6 free'
- 'Managed SSL: $0.10/single, $1/wildcard'
- 'Machine Reservation Blocks: 40% compute discount with annual commit'
- 'Fly Kubernetes (FKS): $75/cluster/month + underlying resources'
- 'Static Egress IPs: $0.005/hour (~$3.60/mo)'
- Machines API for programmatic instance management
- Anycast routing for global load balancing
- Postgres, Redis, Upstash add-on services
- WireGuard mesh for private networking
finops:
- has_sources: true
  method: generated
  name: Fly Io Finops
  primary_unit: ''
  service_category: Edge Hosting
  slug: fly-io-finops
  template: false
graphqls:
- description: The Fly.io GraphQL API provides a programmatic interface for managing Fly.io platform resources including applications, IP address allocations, organizations, and networking configuration. The endpoin
  name: fly-io GraphQL API
  slug: fly-io-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fly-io.png
json_schemas:
- name: App
  property_count: 7
  slug: fly-io-app
- name: AppSecret
  property_count: 5
  slug: fly-io-app-secret
- name: AppSecretsUpdateResp
  property_count: 3
  slug: fly-io-app-secrets-update-resp
- name: assignIPRequest
  property_count: 5
  slug: fly-io-assign-iprequest
- name: AssignIPResponse
  property_count: 8
  slug: fly-io-assign-ipresponse
- name: authenticateTokenRequest
  property_count: 1
  slug: fly-io-authenticate-token-request
- name: authorizeResponse
  property_count: 2
  slug: fly-io-authorize-response
- name: authorizeTokenRequest
  property_count: 2
  slug: fly-io-authorize-token-request
- name: CertificateCheckResponse
  property_count: 11
  slug: fly-io-certificate-check-response
- name: CertificateDetail
  property_count: 10
  slug: fly-io-certificate-detail
- name: CloudEventPayload
  property_count: 7
  slug: fly-io-cloud-event-payload
- name: CloudEventPayload
  property_count: 7
  slug: fly-io-cloudeventpayload
- name: createAcmeCertificateRequest
  property_count: 1
  slug: fly-io-create-acme-certificate-request
- name: CreateAppRequest
  property_count: 5
  slug: fly-io-create-app-request
- name: createCustomCertificateRequest
  property_count: 3
  slug: fly-io-create-custom-certificate-request
- name: CreateMachineRequest
  property_count: 8
  slug: fly-io-create-machine-request
- name: CreateOIDCTokenRequest
  property_count: 2
  slug: fly-io-create-oidctoken-request
- name: createPostgresClusterRequest
  property_count: 8
  slug: fly-io-create-postgres-cluster-request
- name: createPostgresDatabaseRequest
  property_count: 1
  slug: fly-io-create-postgres-database-request
- name: createPostgresUserRequest
  property_count: 2
  slug: fly-io-create-postgres-user-request
- name: CreateVolumeRequest
  property_count: 14
  slug: fly-io-create-volume-request
- name: CreateAppRequest
  property_count: 4
  slug: fly-io-createapprequest
- name: CreateMachineRequest
  property_count: 4
  slug: fly-io-createmachinerequest
- name: CreateVolumeRequest
  property_count: 7
  slug: fly-io-createvolumerequest
- name: CurrentTokenResponse
  property_count: 1
  slug: fly-io-current-token-response
- name: DeleteAppSecretResponse
  property_count: 2
  slug: fly-io-delete-app-secret-response
- name: destroyCustomCertificateResponse
  property_count: 11
  slug: fly-io-destroy-custom-certificate-response
- name: enablePostgresExtensionRequest
  property_count: 3
  slug: fly-io-enable-postgres-extension-request
- name: ErrorResponse
  property_count: 2
  slug: fly-io-errorresponse
- name: ExtendVolumeRequest
  property_count: 1
  slug: fly-io-extend-volume-request
- name: ExtendVolumeResponse
  property_count: 2
  slug: fly-io-extend-volume-response
- name: ExtensionResource
  property_count: 4
  slug: fly-io-extension-resource
- name: ExtensionWebhookPayload
  property_count: 3
  slug: fly-io-extension-webhook-payload
- name: ExtensionResource
  property_count: 4
  slug: fly-io-extensionresource
- name: ExtensionWebhookPayload
  property_count: 3
  slug: fly-io-extensionwebhookpayload
- name: forkPostgresClusterRequest
  property_count: 2
  slug: fly-io-fork-postgres-cluster-request
- name: ListAppsResponse
  property_count: 3
  slug: fly-io-list-apps-response
- name: listCertificatesResponse
  property_count: 3
  slug: fly-io-list-certificates-response
- name: listIPAssignmentsResponse
  property_count: 1
  slug: fly-io-list-ipassignments-response
- name: Fly.io Machine
  property_count: 9
  slug: fly-io-machine
- name: MachineCheck
  property_count: 7
  slug: fly-io-machinecheck
- name: MachineConfig
  property_count: 11
  slug: fly-io-machineconfig
- name: MachineGuest
  property_count: 3
  slug: fly-io-machineguest
- name: MachineInit
  property_count: 4
  slug: fly-io-machineinit
- name: MachineMount
  property_count: 3
  slug: fly-io-machinemount
- name: MachinePort
  property_count: 3
  slug: fly-io-machineport
- name: MachineRestart
  property_count: 1
  slug: fly-io-machinerestart
- name: MachineService
  property_count: 4
  slug: fly-io-machineservice
- name: MachineServiceConcurrency
  property_count: 3
  slug: fly-io-machineserviceconcurrency
- name: main.getPlacementsRequest
  property_count: 7
  slug: fly-io-main-get-placements-request
- name: main.getPlacementsResponse
  property_count: 1
  slug: fly-io-main-get-placements-response
- name: main.regionResponse
  property_count: 2
  slug: fly-io-main-region-response
- name: OAuthTokenResponse
  property_count: 4
  slug: fly-io-oauth-token-response
- name: OAuthTokenResponse
  property_count: 4
  slug: fly-io-oauthtokenresponse
- name: OrgMachinesResponse
  property_count: 5
  slug: fly-io-org-machines-response
- name: OrgVolumesResponse
  property_count: 4
  slug: fly-io-org-volumes-response
- name: Organization
  property_count: 2
  slug: fly-io-organization
- name: ProvisionRequest
  property_count: 10
  slug: fly-io-provision-request
- name: ProvisionResponse
  property_count: 4
  slug: fly-io-provision-response
- name: ProvisionRequest
  property_count: 10
  slug: fly-io-provisionrequest
- name: ProvisionResponse
  property_count: 4
  slug: fly-io-provisionresponse
- name: restorePostgresClusterRequest
  property_count: 3
  slug: fly-io-restore-postgres-cluster-request
- name: root.VerifiedToken
  property_count: 4
  slug: fly-io-root-verified-token
- name: SecretKey
  property_count: 5
  slug: fly-io-secret-key
- name: SetAppSecretResponse
  property_count: 7
  slug: fly-io-set-app-secret-response
- name: SetSecretkeyResponse
  property_count: 7
  slug: fly-io-set-secretkey-response
- name: TokenInfo
  property_count: 5
  slug: fly-io-token-info
- name: TokenInfo
  property_count: 5
  slug: fly-io-tokeninfo
- name: UpdateMachineRequest
  property_count: 9
  slug: fly-io-update-machine-request
- name: UpdateVolumeRequest
  property_count: 2
  slug: fly-io-update-volume-request
- name: Fly.io Volume
  property_count: 16
  slug: fly-io-volume
- name: VolumeSnapshot
  property_count: 7
  slug: fly-io-volume-snapshot
- name: VolumeSnapshot
  property_count: 5
  slug: fly-io-volumesnapshot
json_structures:
- name: Fly Io Structure
  property_count: 0
  slug: fly-io-structure
jsonld:
- class_count: 0
  name: Fly Io Context
  property_count: 11
  slug: fly-io-context
layout: provider
modified: '2026-09-16'
name: Fly Io
nav: Providers
network: true
overview: 'Fly Io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Fly.io Machines API, Fly.io Extensions API, fly-io Apps API, and 12 more. Tagged areas include Platform, Infrastructure, Edge Computing, Networking, and Hosting.


  The Fly Io catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Fly Io''s developer surface includes CLI, support, pricing, changelog, getting-started guide, documentation, API reference, and 44 more developer resources.'
plans:
- name: Fly Io Plans Pricing
  plan_count: 8
  slug: fly-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Fly Io Rate Limits
  slug: fly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Fly Io — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: fly-io-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Fly Io — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: fly-io-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Fly Io API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 12
  slug: fly-io-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.45
  coverage:
    artifact_dirs: 44
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 75.0
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 42.9
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 71.4
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/fly-io/fly-io-2026-06-20T181357.png
security:
- kind: authentication
  name: Fly Io Authentication
  slug: fly-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fly Io Domain Security
  slug: fly-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fly Io Vulnerability Disclosure
  slug: fly-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fly Io Trust Center
  slug: fly-io-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: fly-io-create-app-with-ip-and-deploy-token
  slug: fly-io-create-app-with-ip-and-deploy-token
  url: https://artifacts.apis.io/fly-io/skills/fly-io-create-app-with-ip-and-deploy-token.md
- name: fly-io-tokens-request-flow
  slug: fly-io-tokens-request-flow
  url: https://artifacts.apis.io/fly-io/skills/fly-io-tokens-request-flow.md
slug: fly-io
tags:
- Platform
- Infrastructure
- Edge Computing
- Networking
- Hosting
- Deployment
- Serverless
website: https://fly.io
---
