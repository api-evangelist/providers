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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 70
  human_in_the_loop: 2
  name: Fly Io Agentic Access
  operation_count: 111
  slug: fly-io-agentic-access
  summary_line: 111 operations · 70 acting · 2 human-in-the-loop
api_count: 1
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
artifact_total: 77
asyncapis:
- description: The Fly.io Extensions webhook system delivers real-time event notifications in both directions between Fly.io and extension providers. Fly.io sends CloudEvents-format payloads to the provider's regist
  name: Fly.io Extensions Webhook Events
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
  title: ''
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
description: Documentation and guides from the team at Fly.io.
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
- name: CloudEventPayload
  property_count: 7
  slug: fly-io-cloudeventpayload
- name: CreateAppRequest
  property_count: 4
  slug: fly-io-createapprequest
- name: CreateMachineRequest
  property_count: 4
  slug: fly-io-createmachinerequest
- name: CreateVolumeRequest
  property_count: 7
  slug: fly-io-createvolumerequest
- name: ErrorResponse
  property_count: 2
  slug: fly-io-errorresponse
- name: ExtensionResource
  property_count: 4
  slug: fly-io-extensionresource
- name: ExtensionWebhookPayload
  property_count: 3
  slug: fly-io-extensionwebhookpayload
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
- name: OAuthTokenResponse
  property_count: 4
  slug: fly-io-oauthtokenresponse
- name: Organization
  property_count: 2
  slug: fly-io-organization
- name: ProvisionRequest
  property_count: 10
  slug: fly-io-provisionrequest
- name: ProvisionResponse
  property_count: 4
  slug: fly-io-provisionresponse
- name: TokenInfo
  property_count: 5
  slug: fly-io-tokeninfo
- name: Fly.io Volume
  property_count: 16
  slug: fly-io-volume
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
overview: 'Fly Io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Fly.io Machines API, Fly.io Extensions API, fly-io Apps API, and 11 more. Tagged areas include Platform, Infrastructure, Edge Computing, Networking, and Hosting.


  The Fly Io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Fly Io''s developer surface includes authentication, engineering blog, and 15 more developer resources.'
plans:
- name: Fly Io Plans Pricing
  plan_count: 8
  slug: fly-io-plans-pricing
random_paper: 20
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
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 35.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 68.5
    developer_ergonomics: 23.8
    discoverability: 58.9
    operational_transparency: 21.4
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.2
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
  summary_line: no policy recorded
- kind: trust-center
  name: Fly Io Trust Center
  slug: fly-io-trust-center
  summary_line: SOC 2, ISO 27001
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
