---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: LotsDirectory Agentic Access
  operation_count: 29
  slug: lots-directory-agentic-access
  summary_line: 29 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.lots.directory
  baseurl_source: declared
  description: 'Public listings, categories, collections, makers and search, plus authenticated maker tools for submitting and editing listings, images, analytics, questions and notifications. Every endpoint is also '
  name: LotsDirectory API
  slug: lots-directory-api
- description: Remote MCP server (Streamable HTTP) exposing the LotsDirectory API capabilities as tools; OAuth 2.1 with PKCE and dynamic client registration, or an API key as bearer token.
  name: LotsDirectory MCP Server
  slug: lots-directory-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/lots-directory/agentic-access/lots-directory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-directory-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lots-directory/rate-limits/lots-directory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lots-directory-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/lots-directory/cli/lots-directory-cli.yml
  title: ''
  type: CLI
  url: cli/lots-directory-cli.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/errors/lots-directory-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-directory-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/errors/lots-directory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-directory-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/lots-directory/llms/lots-directory-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-directory-site-llms.txt
- group: build
  href: https://artifacts.apis.io/lots-directory/integrations/lots-directory-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lots-directory-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lots-directory/packages/lots-directory-packages.yml
  title: ''
  type: SDKs
  url: packages/lots-directory-packages.yml
- group: build
  href: https://artifacts.apis.io/lots-directory/packages/lots-directory-packages.yml
  title: ''
  type: Packages
  url: packages/lots-directory-packages.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/scopes/lots-directory-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lots-directory-scopes.yml
- group: operate
  href: https://artifacts.apis.io/lots-directory/changelog/lots-directory-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-directory-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lots-directory/mcp/lots-directory-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lots-directory-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/authentication/lots-directory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-directory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-directory-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-directory/plans/lots-directory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-directory-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/rules/lots-directory-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-directory-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/json-ld/lots-directory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-directory-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-directory/vocabulary/lots-directory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-directory-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-directory/data-model/lots-directory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-directory-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-directory/conformance/lots-directory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-directory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-directory/llms/lots-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-directory-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-directory-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-directory-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-directory/well-known/lots-directory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-directory-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-directory/hosts/lots-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-directory-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-directory/vendors/lots-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-directory-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lots.directory/
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.directory/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lots.directory/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.directory/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.directory/changelog
- group: auth
  href: https://artifacts.apis.io/lots-directory/security/lots-directory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-directory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-directory/security/lots-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-directory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.directory/
- group: operate
  title: ''
  type: HelpCenter
  url: https://lots.directory/help
- group: agent
  title: ''
  type: AgentSkill
  url: https://lots.directory/skill.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://lots.directory/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://api.lots.directory/openapi.json
created: '2026-11-17'
description: 'LotsDirectory (lots.directory), run by LotsTech, is a listing-first product launch directory: a searchable, AI-assisted weekly launch board where makers submit products, track listing analytics, answer questions and get distributed to partner launch directories. It publishes an OpenAPI 3.1 REST API at api.lots.directory and the same capabilities as a remote Model Context Protocol server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) listed in the official MCP Registry, plus agent-ready Markdown docs, llms.txt and an agent skill.'
image: https://lots.directory/og-image.png
json_schemas:
- name: GetApiV1LotsdirectoryListingsIdAnalyticsResponse
  property_count: 3
  slug: lots-directory-get-api-v1-lotsdirectory-listings-id-analytics-response
- name: GetApiV1LotsdirectoryListingsIdResponse
  property_count: 4
  slug: lots-directory-get-api-v1-lotsdirectory-listings-id-response
- name: PatchApiV1LotsdirectoryMeProfileRequest
  property_count: 1
  slug: lots-directory-patch-api-v1-lotsdirectory-me-profile-request
- name: PostApiV1LotsdirectoryImagesRequest
  property_count: 4
  slug: lots-directory-post-api-v1-lotsdirectory-images-request
- name: PostApiV1LotsdirectoryImagesUploadsCompleteRequest
  property_count: 1
  slug: lots-directory-post-api-v1-lotsdirectory-images-uploads-complete-request
- name: PostApiV1LotsdirectoryImagesUploadsRequest
  property_count: 1
  slug: lots-directory-post-api-v1-lotsdirectory-images-uploads-request
jsonld:
- class_count: 1
  name: Lots Directory Context
  property_count: 2
  slug: lots-directory-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.directory requiring OAuth; 29 tools listed.
  name: LotsDirectory MCP server
  slug: lotsdirectory-mcp-server
modified: '2026-12-18'
name: LotsDirectory
nav: Providers
network: true
overview: 'LotsDirectory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Directories, Product Launch, SEO, Software-as-a-Service, and Launches.


  The LotsDirectory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsDirectory''s developer surface includes CLI, changelog, authentication, support, pricing, documentation, API reference, and 32 more developer resources.'
plans:
- name: LotsDirectory Plans Pricing
  plan_count: 1
  slug: lots-directory-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 30
  name: LotsDirectory Rate Limits
  slug: lots-directory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: LotsDirectory API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: lots-directory-rules
scopes:
- name: LotsDirectory Scopes
  scope_count: 6
  slug: lots-directory-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 15.1
      score: 34.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.61
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.6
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
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lots-directory/lots-directory-2026-12-08T225347.png
security:
- kind: authentication
  name: LotsDirectory Authentication
  slug: lots-directory-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsDirectory Domain Security
  slug: lots-directory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsDirectory Vulnerability Disclosure
  slug: lots-directory-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-directory-skill
  slug: lots-directory-skill
  url: https://artifacts.apis.io/lots-directory/skills/lots-directory-skill.md
slug: lots-directory
tags:
- Directories
- Product Launch
- SEO
- Software-as-a-Service
- Launches
website: https://lots.directory/
---
