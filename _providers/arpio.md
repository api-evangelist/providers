---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 5
  name: Arpio Agentic Access
  operation_count: 222
  slug: arpio-agentic-access
  summary_line: 222 operations · 93 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: 'Arpio''s remote Model Context Protocol endpoint at api.arpio.io/mcp. It is protected by OAuth 2.0: the endpoint answers unauthenticated requests with a Bearer challenge pointing at an RFC 9728 protecte'
  name: Arpio MCP Server
  slug: arpio-mcp-server
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Accounts API from Arpio, for accounts.
  name: Arpio Accounts API
  slug: arpio-accounts-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Auth API from Arpio, for auth.
  name: Arpio Auth API
  slug: arpio-auth-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The AwsMarketplace API from Arpio, for awsmarketplace.
  name: Arpio Aws Marketplace API
  slug: arpio-awsmarketplace-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Azure API from Arpio, for azure.
  name: Arpio Azure API
  slug: arpio-azure-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The AzureMarketplace API from Arpio, for azuremarketplace.
  name: Arpio Azure Marketplace API
  slug: arpio-azuremarketplace-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Entitlements API from Arpio, for entitlements.
  name: Arpio Entitlements API
  slug: arpio-entitlements-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Health API from Arpio, for health.
  name: Arpio Health API
  slug: arpio-health-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Identity Providers API from Arpio, for identity providers.
  name: Arpio Identity Providers API
  slug: arpio-identity-providers-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Info API from Arpio, for info.
  name: Arpio Info API
  slug: arpio-info-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Oauth API from Arpio, for oauth.
  name: Arpio OAuth API
  slug: arpio-oauth-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Openapi.json API from Arpio, for openapi.json.
  name: Arpio Openapi.json API
  slug: arpio-openapi-json-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Openapi.yml API from Arpio, for openapi.yml.
  name: Arpio Openapi.yml API
  slug: arpio-openapi-yml-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The Users API from Arpio, for users.
  name: Arpio Users API
  slug: arpio-users-api
- baseURL: https://api.arpio.io/
  baseurl_source: declared
  description: The .well Known API from Arpio, for .well known.
  name: Arpio .well Known API
  slug: arpio-well-known-api
artifact_total: 32
asyncapis:
- description: ''
  name: Arpio Webhooks
  slug: arpio-webhooks
common:
- group: other
  href: https://artifacts.apis.io/arpio/capabilities/arpio-capability-edges.yml
  title: Arpio Business Capability Map
  type: CapabilityMap
  url: capabilities/arpio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/arpio/mcp/arpio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arpio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arpio/agentic-access/arpio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arpio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arpio/plans/arpio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arpio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arpio/rules/arpio-rules.yml
  title: ''
  type: Spectral
  url: rules/arpio-rules.yml
- group: design
  href: https://artifacts.apis.io/arpio/json-ld/arpio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arpio-context.jsonld
- group: design
  href: https://artifacts.apis.io/arpio/vocabulary/arpio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arpio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arpio/asyncapi/arpio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arpio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/arpio/data-model/arpio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arpio-data-model.yml
- group: design
  href: https://artifacts.apis.io/arpio/conventions/arpio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arpio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arpio/scopes/arpio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arpio-scopes.yml
- group: operate
  href: https://artifacts.apis.io/arpio/lifecycle/arpio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arpio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arpio/lifecycle/arpio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arpio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arpio/errors/arpio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arpio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arpio/conformance/arpio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arpio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arpio/well-known/arpio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arpio-well-known.yml
- group: other
  href: https://artifacts.apis.io/arpio/hosts/arpio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arpio-hosts.yml
- group: build
  href: https://artifacts.apis.io/arpio/integrations/arpio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arpio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arpio/vendors/arpio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arpio-vendors.yml
- group: build
  href: https://artifacts.apis.io/arpio/packages/arpio-packages.yml
  title: ''
  type: SDKs
  url: packages/arpio-packages.yml
- group: build
  href: https://artifacts.apis.io/arpio/packages/arpio-packages.yml
  title: ''
  type: Packages
  url: packages/arpio-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://arpio.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/arpio/authentication/arpio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arpio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arpio/security/arpio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arpio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arpio/security/arpio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arpio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arpio.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arpio.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arpio.io/arpio-api-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arpio.io/getting-started
- group: company
  title: ''
  type: Blog
  url: https://arpio.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://arpio.io/arpio-disaster-recovery-updates/
- group: commercial
  title: ''
  type: Pricing
  url: https://arpio.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arpio.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arpio.io/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arpio
- group: start
  title: ''
  type: Login
  url: https://app.arpio.io/
- group: operate
  title: ''
  type: Support
  url: https://docs.arpio.io/tickets-view
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/arpio/arpio-scripts
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.arpio.io/mcp
  - status: 403
    url: https://app.arpio.io/mcp
  - status: 403
    url: https://docs.arpio.io/mcp
  - status: 200
    url: https://arpio.io
  reason: partner-login
  state: gated
created: '2026-12-09'
description: Arpio is an automated disaster recovery and cyber-resilience platform for applications running on Amazon Web Services and Microsoft Azure, including agentic AI workloads on Amazon Bedrock. It discovers application resources, replicates data and infrastructure to a recovery region or an air-gapped recovery account, and provides one-click failover, failback, sandboxed recovery testing and ransomware clean-room recovery. Arpio publishes a REST API at api.arpio.io with a self-served OpenAPI contract, API keys and RBAC administration, audit events, EventBridge lifecycle event notifications, and an OAuth-protected remote MCP server.
image: https://arpio.io/wp-content/uploads/2024/10/arpio-featured-image.png
json_schemas:
- name: AccountSubjectCreateDto
  property_count: 4
  slug: arpio-account-subject-create-dto
- name: AccountSubjectGroupDto
  property_count: 4
  slug: arpio-account-subject-group-dto
- name: AccountSubjectUpdateDto
  property_count: 4
  slug: arpio-account-subject-update-dto
- name: ApplicationSetDto
  property_count: 2
  slug: arpio-application-set-dto
- name: BulkAccountSubjectDto
  property_count: 5
  slug: arpio-bulk-account-subject-dto
- name: RoleDto
  property_count: 3
  slug: arpio-role-dto
jsonld:
- class_count: 9
  name: Arpio Context
  property_count: 14
  slug: arpio-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.arpio.io requiring OAuth.
  name: Arpio MCP Server
  slug: arpio-mcp-server
modified: '2026-12-09'
name: Arpio
nav: Providers
network: true
overview: 'Arpio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Auth API, Aws Marketplace API, and 12 more. Tagged areas include Disaster Recovery, Cloud, Amazon Web Services, Microsoft Azure, and Ransomware Protection.


  The Arpio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Arpio''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: Arpio Plans Pricing
  plan_count: 3
  slug: arpio-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Arpio Rate Limits
  slug: arpio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Arpio API Rules
  rule_count: 41
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 8
  slug: arpio-rules
scopes:
- name: Arpio Scopes
  scope_count: 9
  slug: arpio-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.52
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 74.7
    developer_ergonomics: 53.5
    discoverability: 70.0
    operational_transparency: 33.3
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Arpio Authentication
  slug: arpio-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Arpio Domain Security
  slug: arpio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Arpio Trust Center
  slug: arpio-trust-center
  summary_line: trust center published
slug: arpio
tags:
- Disaster Recovery
- Cloud
- Amazon Web Services
- Microsoft Azure
- Ransomware Protection
- Hybrid Cloud
- Multi-Region Redundancy
- AI Agents
- Backup
- Business Continuity
website: https://arpio.io
---
