---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Pirros Agentic Access
  operation_count: 21
  slug: pirros-agentic-access
  summary_line: 21 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server that lets AI assistants find details and families, trace what a family contains and what depends on it, list tags, build stashes and fetch download links fr
  name: Pirros MCP
  slug: pirros-mcp
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Authentication API from Pirros, for authentication.
  name: Pirros Authentication API
  slug: pirros-authentication-api
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Details API from Pirros, for details.
  name: Pirros Details API
  slug: pirros-details-api
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Downloads API from Pirros, for downloads.
  name: Pirros Downloads API
  slug: pirros-downloads-api
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Families API from Pirros, for families.
  name: Pirros Families API
  slug: pirros-families-api
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Stashes API from Pirros, for stashes.
  name: Pirros Stashes API
  slug: pirros-stashes-api
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Tags API from Pirros, for tags.
  name: Pirros Tags API
  slug: pirros-tags-api
- baseURL: https://external-api.pirros.com
  baseurl_source: declared
  description: The Workspaces API from Pirros, for workspaces.
  name: Pirros Workspaces API
  slug: pirros-workspaces-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/pirros/overlays/pirros-operation-ids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pirros-operation-ids-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pirros/mcp/pirros-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pirros-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pirros/agentic-access/pirros-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pirros-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pirros/rate-limits/pirros-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pirros-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pirros/rules/pirros-rules.yml
  title: ''
  type: Spectral
  url: rules/pirros-rules.yml
- group: design
  href: https://artifacts.apis.io/pirros/json-ld/pirros-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pirros-context.jsonld
- group: design
  href: https://artifacts.apis.io/pirros/vocabulary/pirros-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pirros-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pirros/data-model/pirros-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pirros-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pirros/changelog/pirros-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pirros-changelog.yml
- group: design
  href: https://artifacts.apis.io/pirros/conventions/pirros-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pirros-conventions.yml
- group: design
  href: https://artifacts.apis.io/pirros/conventions/pirros-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pirros-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pirros.com/security
- group: design
  href: https://artifacts.apis.io/pirros/lifecycle/pirros-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pirros-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pirros/errors/pirros-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pirros-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pirros/errors/pirros-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pirros-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pirros/conformance/pirros-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pirros-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pirros/llms/pirros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pirros-llms.txt
- group: auth
  href: https://artifacts.apis.io/pirros/well-known/pirros-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pirros-help-security.txt
- group: agent
  href: https://artifacts.apis.io/pirros/well-known/pirros-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pirros-well-known.yml
- group: other
  href: https://artifacts.apis.io/pirros/hosts/pirros-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pirros-hosts.yml
- group: build
  href: https://artifacts.apis.io/pirros/integrations/pirros-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pirros-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pirros/vendors/pirros-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pirros-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pirros/scopes/pirros-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pirros-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pirros/authentication/pirros-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pirros-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pirros.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.pirros.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://external-api.pirros.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pirros.com/en/articles/15426803-pirros-external-api-developer-guide
- group: operate
  title: ''
  type: Support
  url: https://help.pirros.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.pirros.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.pirros.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.pirros.com/en/collections/19648134-release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pirros.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.pirros.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.pirros.com/mira
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pirros.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pirros.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.pirros.com/security
- group: auth
  href: https://artifacts.apis.io/pirros/security/pirros-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pirros-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pirros/security/pirros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pirros-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.pirros.com/privacy/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.pirros.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pirros.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.pirros.com/security
- group: other
  title: ''
  type: DataResidency
  url: https://www.pirros.com/security
created: '2026-12-23'
description: Pirros is an AI project hub for architecture and engineering firms that centralizes a firm's Revit details, families and standards, with quality management, review and collaboration, and Mira, an AI agent for Revit. Pirros Connections exposes the firm library to integrations through the OAuth 2.0 client-credentials Pirros External API and a hosted, OAuth-protected Pirros MCP server for AI assistants such as Claude, ChatGPT, Copilot, Cursor and Codex.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: ExternalFamilyNestingResponse
  property_count: 2
  slug: pirros-external-family-nesting-response
- name: ExternalSignedDownloadResponse
  property_count: 2
  slug: pirros-external-signed-download-response
- name: ExternalSimilarFamilyResponse
  property_count: 2
  slug: pirros-external-similar-family-response
- name: ExternalStashCreateBody
  property_count: 5
  slug: pirros-external-stash-create-body
- name: ExternalStashItemListResponse
  property_count: 2
  slug: pirros-external-stash-item-list-response
- name: TokenResponse
  property_count: 4
  slug: pirros-token-response
jsonld:
- class_count: 30
  name: Pirros Context
  property_count: 61
  slug: pirros-context
layout: provider
mcp_servers:
- description: Remote MCP server at external-api.pirros.com over streamable HTTP requiring OAuth.
  name: Pirros MCP
  slug: pirros-mcp
modified: '2026-12-23'
name: Pirros
nav: Providers
network: true
overview: 'Pirros publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Details API, Downloads API, and 5 more. Tagged areas include Company, Architecture, Engineering, Revit, and BIM.


  The Pirros catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pirros'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 38 more developer resources.'
plans:
- name: Pirros Plans Pricing
  plan_count: 0
  slug: pirros-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Pirros Rate Limits
  slug: pirros-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Pirros API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 7
  slug: pirros-rules
scopes:
- name: Pirros Scopes
  scope_count: 2
  slug: pirros-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.4
      facet: regulatory
      mean: 15.1
      score: 57.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 46.5
    discoverability: 86.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pirros Authentication
  slug: pirros-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Pirros Domain Security
  slug: pirros-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pirros Trust Center
  slug: pirros-trust-center
  summary_line: SOC 2, SOC 2 Type II, GDPR, CCPA
slug: pirros
tags:
- Company
- Architecture
- Engineering
- Revit
- BIM
- Construction
- AI Agents
- MCP
website: https://www.pirros.com/
---
