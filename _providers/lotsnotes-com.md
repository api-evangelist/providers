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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: LotsNotes Agentic Access
  operation_count: 33
  slug: lotsnotes-com-agentic-access
  summary_line: 33 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lotsnotes.com
  baseurl_source: declared
  description: REST API for LotsNotes workspaces, folders, context notes, note versions, workspace members, support access, plan and checkout, authenticated with an API key (Bearer or X-API-Key) or an OAuth 2.1 acce
  name: LotsNotes API
  slug: lotsnotes-api
- description: Remote MCP server (Streamable HTTP) giving AI agents read and write access to LotsNotes notes, folders and workspaces after an OAuth 2.1 PKCE sign-in with dynamic client registration; listed in the of
  name: LotsNotes MCP Server
  slug: lotsnotes-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/lotsnotes-com/agentic-access/lotsnotes-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lotsnotes-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lotsnotes-com/rate-limits/lotsnotes-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lotsnotes-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/errors/lotsnotes-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotsnotes-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lotsnotes-com/mcp/lotsnotes-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lotsnotes-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/lotsnotes-com/integrations/lotsnotes-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lotsnotes-com-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://api.lotsnotes.com/login
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/scopes/lotsnotes-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotsnotes-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/authentication/lotsnotes-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotsnotes-com-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsnotes.com/docs
- group: commercial
  href: https://artifacts.apis.io/lotsnotes-com/plans/lotsnotes-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotsnotes-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/rules/lotsnotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotsnotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/json-ld/lotsnotes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotsnotes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/vocabulary/lotsnotes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotsnotes-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/data-model/lotsnotes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotsnotes-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotsnotes-com/changelog/lotsnotes-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotsnotes-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/conformance/lotsnotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotsnotes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotsnotes-com/llms/lotsnotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotsnotes-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsnotes-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsnotes-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsnotes-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotsnotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotsnotes-com/hosts/lotsnotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotsnotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotsnotes-com/vendors/lotsnotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotsnotes-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsnotes.com/changelog
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/security/lotsnotes-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotsnotes-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/security/lotsnotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotsnotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotsnotes.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotsnotes.com/docs.md
- group: company
  title: ''
  type: Blog
  url: https://lotsnotes.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsnotes.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.lotsnotes.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: agent
  title: ''
  type: AgentSkill
  url: https://lotsnotes.com/skill.md
- group: operate
  title: ''
  type: HelpCenter
  url: https://lotsnotes.com/help
- group: start
  title: ''
  type: GettingStarted
  url: https://lotsnotes.com/mcp
created: '2026-11-17'
description: 'LotsNotes, from LotsTech, is a shared notes app for businesses: a workspace of nested folders and versioned notes and checklists holding a company''s positioning, customers, decisions, rules and AGENTS.md-style instructions, which the team edits together and which every AI agent (ChatGPT, Claude, Gemini, Codex or any MCP client) reads before it works. Agents connect through a remote MCP server at api.lotsnotes.com/mcp (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration, listed in the official MCP Registry) or a REST API described by a published OpenAPI 3.1 document.'
image: https://lotsnotes.com/opengraph-image
json_schemas:
- name: GetApiV1LotsnotesContextNotesNoteidResponse
  property_count: 3
  slug: lotsnotes-com-get-api-v1-lotsnotes-context-notes-noteid-response
- name: PatchApiV1LotsnotesFoldersFolderidRequest
  property_count: 2
  slug: lotsnotes-com-patch-api-v1-lotsnotes-folders-folderid-request
- name: PostApiV1LotsnotesBlocksRequest
  property_count: 1
  slug: lotsnotes-com-post-api-v1-lotsnotes-blocks-request
- name: PostApiV1LotsnotesLabelRequest
  property_count: 2
  slug: lotsnotes-com-post-api-v1-lotsnotes-label-request
- name: PutApiV1LotsnotesBlockIdRequest
  property_count: 1
  slug: lotsnotes-com-put-api-v1-lotsnotes-block-id-request
- name: PutApiV1LotsnotesNotesIdBlocksReorderRequest
  property_count: 1
  slug: lotsnotes-com-put-api-v1-lotsnotes-notes-id-blocks-reorder-request
jsonld:
- class_count: 10
  name: Lotsnotes Com Context
  property_count: 10
  slug: lotsnotes-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lotsnotes.com over streamable HTTP requiring OAuth; 33 tools listed.
  name: LotsNotes MCP server
  slug: lotsnotes-mcp-server
modified: '2026-12-18'
name: LotsNotes
nav: Providers
network: true
overview: 'LotsNotes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Artificial Intelligence, Knowledge Base, Business Tools, Collaboration, and Software-as-a-Service.


  The LotsNotes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsNotes'' developer surface includes authentication, documentation, changelog, API reference, engineering blog, pricing, support, and 30 more developer resources.'
plans:
- name: LotsNotes Plans Pricing
  plan_count: 2
  slug: lotsnotes-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 34
  name: LotsNotes Rate Limits
  slug: lotsnotes-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: LotsNotes API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: lotsnotes-com-rules
scopes:
- name: LotsNotes Scopes
  scope_count: 6
  slug: lotsnotes-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.62
      facet: regulatory
      mean: 15.1
      score: 39.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lotsnotes-com/lotsnotes-com-2026-12-08T225359.png
security:
- kind: authentication
  name: LotsNotes Authentication
  slug: lotsnotes-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsNotes Domain Security
  slug: lotsnotes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsNotes Vulnerability Disclosure
  slug: lotsnotes-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-notes
  slug: lotsnotes-com-lots-notes
  url: https://artifacts.apis.io/lotsnotes-com/skills/lotsnotes-com-lots-notes.md
slug: lotsnotes-com
tags:
- Artificial Intelligence
- Knowledge Base
- Business Tools
- Collaboration
- Software-as-a-Service
website: https://lotsnotes.com/
---
