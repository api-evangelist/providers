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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.perms.io
  baseurl_source: declared
  description: 'The Permio Permissions and Organisation services over REST/JSON at https://api.perms.io (also gRPC and gRPC-web): checks, batch checks, access listing, who-has-access, permissions, roles, grants and g'
  name: Permio Permissions API
  slug: perms-io-api
- description: Hosted Model Context Protocol server (streamable HTTP) that lets AI assistants and agents check access and manage permissions, roles, groups and grants in a Permio project, authenticated with a Permio
  name: Permio MCP Server
  slug: perms-io-mcp
artifact_total: 19
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.perms.io</code
- group: operate
  href: https://artifacts.apis.io/perms-io/rate-limits/perms-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perms-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perms-io/plans/perms-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perms-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/perms-io/rules/perms-io-rules.yml
  title: ''
  type: Spectral
  url: rules/perms-io-rules.yml
- group: design
  href: https://artifacts.apis.io/perms-io/json-ld/perms-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perms-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/perms-io/vocabulary/perms-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perms-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/perms-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perms-io/data-model/perms-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perms-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/perms-io/cli/perms-io-cli.yml
  title: ''
  type: CLI
  url: cli/perms-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/perms-io/changelog/perms-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perms-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/perms-io/conventions/perms-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/perms-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/perms-io/conventions/perms-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perms-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/perms-io/security/perms-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/perms-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perms-io/authentication/perms-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perms-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/perms-io/lifecycle/perms-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perms-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/perms-io/errors/perms-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perms-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perms-io/conformance/perms-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perms-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/perms-io/overlays/perms-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/perms-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/perms-io/llms/perms-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perms-io-llms.txt
- group: build
  href: https://artifacts.apis.io/perms-io/mcp/perms-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/perms-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/perms-io/mcp/perms-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perms-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/perms-io/hosts/perms-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perms-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/perms-io/integrations/perms-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/perms-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/perms-io/vendors/perms-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perms-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/perms-io/packages/perms-io-packages.yml
  title: ''
  type: SDKs
  url: packages/perms-io-packages.yml
- group: build
  href: https://artifacts.apis.io/perms-io/packages/perms-io-packages.yml
  title: ''
  type: Packages
  url: packages/perms-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/perms-io/security/perms-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perms-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perms-io/security/perms-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perms-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perms.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.perms.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.perms.io/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.perms.io/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perms-io
- group: commercial
  title: ''
  type: Pricing
  url: https://perms.io/#pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.perms.io/concepts/plans-and-limits/
- group: start
  title: ''
  type: SignUp
  url: https://app.perms.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.perms.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perms.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perms.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://perms.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://perms.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://perms.io/security
created: '2026-12-25'
description: 'Permio (perms.io, Permio Ltd, London) is a hosted authorization API for multi-tenant apps: resource-level role-based access control on hierarchical resource URIs, where a grant on a parent covers everything beneath it. It answers permission checks and batch checks, lists which resources a principal can access for filtering database queries, shows who has access to a resource, and manages permissions, roles, grants and groups. The API is served as REST/JSON, gRPC and gRPC-web from api.perms.io with bearer API keys, alongside official SDKs, a CLI, a Terraform provider and a hosted MCP server for AI agents.'
image: https://perms.io/og-image.png
json_schemas:
- name: GetPermissionsServiceV1GroupsNameResponse
  property_count: 8
  slug: perms-io-get-permissions-service-v1-groups-name-response
- name: PostPermissionsServiceV1GroupsResponse
  property_count: 8
  slug: perms-io-post-permissions-service-v1-groups-response
- name: PostPermissionsServiceV1PermissionsAssignRequest
  property_count: 5
  slug: perms-io-post-permissions-service-v1-permissions-assign-request
- name: PostPermissionsServiceV1PermissionsRevokeRequest
  property_count: 5
  slug: perms-io-post-permissions-service-v1-permissions-revoke-request
- name: PutPermissionsServiceV1GroupsNameRequest
  property_count: 3
  slug: perms-io-put-permissions-service-v1-groups-name-request
- name: PutPermissionsServiceV1GroupsNameResponse
  property_count: 8
  slug: perms-io-put-permissions-service-v1-groups-name-response
jsonld:
- class_count: 51
  name: Perms Io Context
  property_count: 43
  slug: perms-io-context
layout: provider
mcp_servers:
- description: Permio runs a hosted MCP server (streamable HTTP) at https://mcp.perms.io/mcp, with a read-only endpoint at https://mcp.perms.io/mcp/read, authenticated with a Permio API key as a bearer token. Tool n
  name: Permio MCP server
  slug: permio-mcp-server
modified: '2026-12-25'
name: Permio
nav: Providers
network: true
overview: 'Permio is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Permissions API, and 1 more. Tagged areas include Company, Authorization, RBAC, Access Control, and Permissions.


  The Permio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Permio''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Permio Plans Pricing
  plan_count: 3
  slug: perms-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Permio Rate Limits
  slug: perms-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Permio API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: perms-io-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    base: 50.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.68
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Permio Authentication
  slug: perms-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Permio Domain Security
  slug: perms-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Permio Vulnerability Disclosure
  slug: perms-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: permio-check-access
  slug: perms-io-check-access
  url: https://artifacts.apis.io/perms-io/skills/perms-io-check-access.md
- name: permio-filter-lists
  slug: perms-io-filter-lists
  url: https://artifacts.apis.io/perms-io/skills/perms-io-filter-lists.md
- name: permio-grant-and-revoke
  slug: perms-io-grant-and-revoke
  url: https://artifacts.apis.io/perms-io/skills/perms-io-grant-and-revoke.md
slug: perms-io
tags:
- Company
- Authorization
- RBAC
- Access Control
- Permissions
- Identity and Access Management
- gRPC
- MCP
- Security
website: https://perms.io/
---
