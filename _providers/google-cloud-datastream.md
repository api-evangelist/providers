---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Google Cloud Datastream Agentic Access
  operation_count: 32
  slug: google-cloud-datastream-agentic-access
  summary_line: 32 operations · 16 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://datastream.googleapis.com
  baseurl_source: declared
  description: The Cloud Datastream Projects API from Google Cloud Datastream — 21 operation(s) for cloud datastream projects.
  name: Google Cloud Datastream Cloud Datastream Projects API
  phrasing_intents:
  - id: datastream.projects.locations.get
    intent: Get a Datastream location
    question: Which regions and zones does Datastream support?
  - id: datastream.projects.locations.list
    intent: List Datastream locations
    question: Which locations are available for Datastream?
  - id: datastream.projects.locations.fetchStaticIps
    intent: Get the static IPs Datastream uses
    question: Which static IP addresses does Datastream use for outbound connections?
  - id: datastream.projects.locations.privateConnections.delete
    intent: Delete a private connection
    question: How do I remove a private connectivity configuration?
  - id: datastream.projects.locations.privateConnections.get
    intent: Get a private connection
    question: What are the details of one private connectivity configuration?
  - id: datastream.projects.locations.privateConnections.create
    intent: Create a private connection
    question: How do I set up a private connection to a source database?
  - id: datastream.projects.locations.privateConnections.list
    intent: List private connections
    question: Which private connectivity configurations exist in my project?
  - id: datastream.projects.locations.privateConnections.routes.create
    intent: Create a route on a private connection
    question: How do I add a route to a private connection?
  phrasing_ops: 32
  slug: google-cloud-datastream-projects-api
- baseURL: https://datastream.googleapis.com/v1
  baseurl_source: declared
  description: Long-running operation management
  name: Google Cloud Datastream Operations API
  slug: google-cloud-datastream-operations-api
- baseURL: https://datastream.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing replication streams
  name: Google Cloud Datastream Streams API
  slug: google-cloud-datastream-streams-api
- baseURL: https://datastream.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing connection profiles
  name: Google Cloud Datastream Connection Profiles API
  slug: google-cloud-datastream-connection-profiles-api
artifact_total: 33
asyncapis:
- description: Google Cloud Datastream is a serverless change data capture (CDC) and replication service that streams change events from supported source databases and applications into Google Cloud destinations. Th
  name: Google Cloud Datastream CDC Events
  slug: google-cloud-datastream-asyncapi
collections:
- collection_type: postman
  name: Google Cloud Datastream ConnectionProfiles API
  slug: postman-google-cloud-datastream-connectionprofiles-api
- collection_type: postman
  name: Google Cloud Datastream ConnectionProfiles Operations API
  slug: postman-google-cloud-datastream-operations-api
- collection_type: postman
  name: Google Cloud Datastream ConnectionProfiles Streams API
  slug: postman-google-cloud-datastream-streams-api
- collection_type: open
  name: Google Cloud Datastream ConnectionProfiles API
  slug: open-google-cloud-datastream-connectionprofiles-api
- collection_type: open
  name: Google Cloud Datastream ConnectionProfiles Operations API
  slug: open-google-cloud-datastream-operations-api
- collection_type: open
  name: Google Cloud Datastream ConnectionProfiles Streams API
  slug: open-google-cloud-datastream-streams-api
- collection_type: open
  name: Google Cloud Datastream API
  slug: open-google-cloud-datastream
common:
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-datastream/overlays/google-cloud-datastream-projects-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-datastream-projects-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/rules/google-cloud-datastream-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-datastream-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/rules/google-cloud-datastream-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-datastream-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/rules/google-cloud-datastream-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-datastream-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/vocabulary/google-cloud-datastream-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-datastream-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/data-model/google-cloud-datastream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-datastream-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-datastream/changelog/google-cloud-datastream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-datastream-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/conventions/google-cloud-datastream-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-datastream-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/conventions/google-cloud-datastream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-datastream-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/lifecycle/google-cloud-datastream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-datastream-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/errors/google-cloud-datastream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-datastream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/conformance/google-cloud-datastream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-datastream-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-datastream/grpc/google-cloud-datastream-datastream_resources.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-datastream-datastream_resources.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-datastream/grpc/google-cloud-datastream-datastream.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-datastream-datastream.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastream/llms/google-cloud-datastream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-datastream-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-datastream/mcp/google-cloud-datastream-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/google-cloud-datastream-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastream/mcp/google-cloud-datastream-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-datastream-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastream/well-known/google-cloud-datastream-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-datastream-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastream/well-known/google-cloud-datastream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-datastream-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-datastream/hosts/google-cloud-datastream-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-cloud-datastream-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-datastream/packages/google-cloud-datastream-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-datastream-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-datastream/packages/google-cloud-datastream-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-datastream-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-16334756:1794453681077202
- group: commercial
  href: https://artifacts.apis.io/google-cloud-datastream/plans/google-cloud-datastream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-datastream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-datastream/rate-limits/google-cloud-datastream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-datastream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-datastream/finops/google-cloud-datastream-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-datastream-finops.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/datastream
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-datastream/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-datastream/agentic-access/google-cloud-datastream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-datastream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastream/security/google-cloud-datastream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-datastream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastream/security/google-cloud-datastream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-datastream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastream/authentication/google-cloud-datastream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-datastream-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-datastream/scopes/google-cloud-datastream-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-datastream-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/datastream
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/datastream/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/datastream/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/datastream/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/datastream/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-datastream/json-ld/google-cloud-datastream-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-datastream-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-datastream/terms/google-cloud-datastream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-datastream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-datastream/eligibility/google-cloud-datastream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-datastream-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-datastream/data-license/google-cloud-datastream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-datastream-data-license.yml
created: '2026-03-13'
description: Google Cloud Datastream is a serverless change data capture (CDC) and replication service that allows you to synchronize data across heterogeneous databases, storage systems, and applications reliably and with minimal latency. It is managed through the datastream.googleapis.com v1 REST and gRPC API, official client libraries in seven languages, the gcloud CLI, and a remote MCP server at datastream.googleapis.com/mcp exposing ten tools for agents.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Datastream Finops
  primary_unit: gibibyte
  service_category: ''
  slug: google-cloud-datastream-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-datastream.png
json_schemas:
- name: ConnectionProfile
  property_count: 23
  slug: google-cloud-datastream-connection-profile
- name: DiscoverConnectionProfileRequest
  property_count: 12
  slug: google-cloud-datastream-discover-connection-profile-request
- name: Operation
  property_count: 5
  slug: google-cloud-datastream-operation
- name: PrivateConnection
  property_count: 11
  slug: google-cloud-datastream-private-connection
- name: StreamObject
  property_count: 8
  slug: google-cloud-datastream-stream-object
- name: Google Cloud Datastream Stream
  property_count: 9
  slug: google-cloud-datastream-stream
jsonld:
- class_count: 13
  name: Google Cloud Datastream Context
  property_count: 2
  slug: google-cloud-datastream-context
layout: provider
mcp_servers:
- description: Remote MCP server at datastream.googleapis.com requiring OAuth; 10 tools listed.
  name: Google Cloud Datastream remote MCP server
  slug: google-cloud-datastream-remote-mcp-server
modified: '2026-05-30'
name: Google Cloud Datastream
nav: Providers
network: true
overview: 'Google Cloud Datastream is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Cloud Datastream Projects API, Operations API, Streams API, and 1 more. Tagged areas include Change Data Capture, Data Replication, Google Cloud, Streaming, and MCP.


  The Google Cloud Datastream catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Google Cloud Datastream''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 44 more developer resources.'
plans:
- name: Google Cloud Datastream Plans Pricing
  plan_count: 7
  slug: google-cloud-datastream-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Google Cloud Datastream Rate Limits
  slug: google-cloud-datastream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Google Cloud Datastream — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: google-cloud-datastream-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Datastream — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-datastream-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Datastream API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 8
  slug: google-cloud-datastream-rules
scopes:
- name: Google Cloud Datastream Scopes
  scope_count: 1
  slug: google-cloud-datastream-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.3
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.3
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 63.4
    discoverability: 80.0
    operational_transparency: 71.4
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-datastream/google-cloud-datastream-2026-06-20T182105.png
security:
- kind: authentication
  name: Google Cloud Datastream Authentication
  slug: google-cloud-datastream-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Datastream Domain Security
  slug: google-cloud-datastream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Datastream Vulnerability Disclosure
  slug: google-cloud-datastream-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: google-cloud-datastream-connection-profile-create
  slug: google-cloud-datastream-connection-profile-create
  url: https://artifacts.apis.io/google-cloud-datastream/skills/google-cloud-datastream-connection-profile-create.md
- name: google-cloud-datastream-list-and-create-private-connections
  slug: google-cloud-datastream-list-and-create-private-connections
  url: https://artifacts.apis.io/google-cloud-datastream/skills/google-cloud-datastream-list-and-create-private-connections.md
slug: google-cloud-datastream
tags:
- Change Data Capture
- Data Replication
- Google Cloud
- Streaming
- MCP
- Database
website: https://cloud.google.com/datastream
---
