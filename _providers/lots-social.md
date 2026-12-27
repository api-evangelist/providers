---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: LotsSocial Agentic Access
  operation_count: 49
  slug: lots-social-agentic-access
  summary_line: 49 operations · 27 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lots.social
  baseurl_source: declared
  description: REST API for connecting social accounts, creating, scheduling, validating and cancelling posts, managing media and workspaces, and reading post and account analytics. Generated from the same tool regi
  name: LotsSocial API
  slug: lots-social-api
- description: Hosted remote MCP server (Streamable HTTP, stateless) exposing the LotsSocial tools to AI agents, authorized with OAuth 2.1, PKCE and dynamic client registration; listed in the official MCP Registry a
  name: LotsSocial MCP Server
  slug: lots-social-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/lots-social/agentic-access/lots-social-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-social-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lots-social/rate-limits/lots-social-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lots-social-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/lots-social/cli/lots-social-cli.yml
  title: ''
  type: CLI
  url: cli/lots-social-cli.yml
- group: design
  href: https://artifacts.apis.io/lots-social/conventions/lots-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lots-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/lots-social/errors/lots-social-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-social-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lots-social/errors/lots-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-social-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lots-social/mcp/lots-social-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lots-social-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/lots-social/integrations/lots-social-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lots-social-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lots-social/packages/lots-social-packages.yml
  title: ''
  type: SDKs
  url: packages/lots-social-packages.yml
- group: build
  href: https://artifacts.apis.io/lots-social/packages/lots-social-packages.yml
  title: ''
  type: Packages
  url: packages/lots-social-packages.yml
- group: start
  title: ''
  type: Login
  url: https://api.lots.social/login
- group: auth
  href: https://artifacts.apis.io/lots-social/scopes/lots-social-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lots-social-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-social-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-social/plans/lots-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-social-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-social/rules/lots-social-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-social-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-social/json-ld/lots-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-social/vocabulary/lots-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-social-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-social/data-model/lots-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-social-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: auth
  href: https://artifacts.apis.io/lots-social/authentication/lots-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-social-authentication.yml
- group: design
  href: https://artifacts.apis.io/lots-social/conformance/lots-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-social/llms/lots-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-social-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-social-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-social-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-social/well-known/lots-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-social/hosts/lots-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-social/vendors/lots-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-social-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lots.social/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://lots.social/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lots.social/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.social/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.social/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.lots.social
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.social/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://lots.social/agents
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lots.social
- group: auth
  href: https://artifacts.apis.io/lots-social/security/lots-social-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-social-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-social/security/lots-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.social/
- group: docs
  title: ''
  type: APIReference
  url: https://api.lots.social/docs
created: '2026-11-17'
description: LotsSocial, from LotsTech AI Solutions Private Limited, is a social media scheduling platform built for AI agents and people. It connects social accounts across networks such as LinkedIn, Instagram, X, TikTok, YouTube, Pinterest, Bluesky, Mastodon and Threads, and lets agents like ChatGPT and Claude schedule, publish and track posts through a hosted remote MCP server (OAuth 2.1 with PKCE and dynamic client registration) or a REST API described by a published OpenAPI 3.1 contract.
image: https://lots.social/og-social-agent-2026-10-v2.jpg
json_schemas:
- name: GetApiV1LotssocialAccountsAccountidResponse
  property_count: 4
  slug: lots-social-get-api-v1-lotssocial-accounts-accountid-response
- name: GetApiV1LotssocialConnectLinksResponse
  property_count: 5
  slug: lots-social-get-api-v1-lotssocial-connect-links-response
- name: PostApiV1LotssocialConnectLinkRequest
  property_count: 7
  slug: lots-social-post-api-v1-lotssocial-connect-link-request
- name: PostApiV1LotssocialMediaMetadataRequest
  property_count: 5
  slug: lots-social-post-api-v1-lotssocial-media-metadata-request
- name: PostApiV1LotssocialMediaRequest
  property_count: 4
  slug: lots-social-post-api-v1-lotssocial-media-request
- name: PostApiV1LotssocialWorkspacesWorkspaceidTransferRequest
  property_count: 3
  slug: lots-social-post-api-v1-lotssocial-workspaces-workspaceid-transfer-request
jsonld:
- class_count: 1
  name: Lots Social Context
  property_count: 2
  slug: lots-social-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.social requiring OAuth; 49 tools listed.
  name: LotsSocial MCP server
  slug: lotssocial-mcp-server
modified: '2026-12-18'
name: LotsSocial
nav: Providers
network: true
overview: 'LotsSocial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Social Media Scheduler, AI Integration, AI Agents, Analytics, and MCP.


  The LotsSocial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsSocial''s developer surface includes CLI, authentication, support, documentation, changelog, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: LotsSocial Plans Pricing
  plan_count: 3
  slug: lots-social-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 50
  name: LotsSocial Rate Limits
  slug: lots-social-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: LotsSocial API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: lots-social-rules
scopes:
- name: LotsSocial Scopes
  scope_count: 6
  slug: lots-social-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.34
  coverage:
    artifact_dirs: 29
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 43.6
    developer_ergonomics: 67.4
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/lots-social/lots-social-2026-12-08T225349.png
security:
- kind: authentication
  name: LotsSocial Authentication
  slug: lots-social-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LotsSocial Domain Security
  slug: lots-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsSocial Vulnerability Disclosure
  slug: lots-social-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-social
  slug: lots-social
slug: lots-social
tags:
- Social Media Scheduler
- AI Integration
- AI Agents
- Analytics
- MCP
- Scheduling
- Social Media
website: https://lots.social/
---
