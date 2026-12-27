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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: XipDrive Agentic Access
  operation_count: 44
  slug: xipdrive-api-agentic-access
  summary_line: 44 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.xipdrive.com
  baseurl_source: declared
  description: XipDrive's public API reads a team's folders and files, its signed audit trail and webhook events, sets file types and keywords, imports zips and CSV autofill rows, and uploads files pinned to IPFS th
  name: XipDrive API
  slug: xipdrive-api
artifact_total: 16
asyncapis:
- description: ''
  name: Xipdrive Api Webhooks
  slug: xipdrive-api-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/xipdrive-api/agentic-access/xipdrive-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xipdrive-api-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/xipdrive-api/rate-limits/xipdrive-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xipdrive-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/rules/xipdrive-api-rules.yml
  title: ''
  type: Spectral
  url: rules/xipdrive-api-rules.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/json-ld/xipdrive-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xipdrive-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/xipdrive-api/vocabulary/xipdrive-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xipdrive-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/asyncapi/xipdrive-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xipdrive-api-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/data-model/xipdrive-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xipdrive-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xipdrive-api/changelog/xipdrive-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xipdrive-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/conventions/xipdrive-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xipdrive-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/conventions/xipdrive-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xipdrive-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/errors/xipdrive-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xipdrive-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xipdrive-api/conformance/xipdrive-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xipdrive-api-conformance.yml
- group: build
  href: https://artifacts.apis.io/xipdrive-api/mcp/xipdrive-api-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/xipdrive-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/xipdrive-api/mcp/xipdrive-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xipdrive-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/xipdrive-api/packages/xipdrive-api-packages.yml
  title: ''
  type: SDKs
  url: packages/xipdrive-api-packages.yml
- group: build
  href: https://artifacts.apis.io/xipdrive-api/packages/xipdrive-api-packages.yml
  title: ''
  type: Packages
  url: packages/xipdrive-api-packages.yml
- group: auth
  href: https://artifacts.apis.io/xipdrive-api/scopes/xipdrive-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xipdrive-api-scopes.yml
- group: auth
  href: https://artifacts.apis.io/xipdrive-api/authentication/xipdrive-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xipdrive-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/xipdrive-api/well-known/xipdrive-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xipdrive-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/xipdrive-api/hosts/xipdrive-api-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xipdrive-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/xipdrive-api/vendors/xipdrive-api-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xipdrive-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xipdrive.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://xipdrive.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xipdrive.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://xipdrive.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.xipdrive.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.xipdrive.com/docs/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/xipdrive-api/security/xipdrive-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xipdrive-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xipdrive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xipdrive.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.xipdrive.com/docs/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XipHubHQ
created: '2026-12-14'
description: XipDrive, from XipHub Inc., is a team file drive with a public developer API for reading team folders and files, a signed audit trail and webhook events, setting file types and keywords, importing zips and CSV rows, and uploading files pinned to IPFS, plus official SDKs and a local MCP server for agents.
json_schemas:
- name: AuditLine
  property_count: 0
  slug: xipdrive-api-audit-line
- name: AutofillImport
  property_count: 5
  slug: xipdrive-api-autofill-import
- name: CompleteFileUpload
  property_count: 5
  slug: xipdrive-api-complete-file-upload
- name: CompleteMyFileUpload
  property_count: 7
  slug: xipdrive-api-complete-my-file-upload
- name: Import
  property_count: 10
  slug: xipdrive-api-import
- name: Keywords
  property_count: 4
  slug: xipdrive-api-keywords
jsonld:
- class_count: 38
  name: Xipdrive Api Context
  property_count: 69
  slug: xipdrive-api-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 2 tools listed.
  name: XipDrive MCP server
  slug: xipdrive-mcp-server
modified: '2026-12-21'
name: XipDrive
nav: Providers
network: true
overview: 'XipDrive publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, File, File Storage, IPFS, and Audit.


  The XipDrive catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  XipDrive''s developer surface includes changelog, authentication, support, pricing, getting-started guide, documentation, API reference, and 25 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: XipDrive Rate Limits
  slug: xipdrive-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: XipDrive API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 16
  slug: xipdrive-api-rules
scopes:
- name: XipDrive Scopes
  scope_count: 2
  slug: xipdrive-api-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.52
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 39.7
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 60.5
    discoverability: 61.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XipDrive Authentication
  slug: xipdrive-api-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: XipDrive Domain Security
  slug: xipdrive-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xipdrive-api
tags:
- Company
- File
- File Storage
- IPFS
- Audit
- MCP
website: https://xipdrive.com/
---
