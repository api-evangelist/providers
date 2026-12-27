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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 1
  name: LotsBusiness Agentic Access
  operation_count: 96
  slug: lots-business-agentic-access
  summary_line: 96 operations · 66 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lots.business
  baseurl_source: declared
  description: 'REST API for LotsBusiness: workspaces and team, businesses, websites built with AI, Google Business Profile updates and posts, directory listing guidance, business email, website messages, billing and'
  name: LotsBusiness API
  slug: lots-business-api
- description: 'Remote MCP server (Streamable HTTP) that lets an AI assistant run a business online presence on LotsBusiness: build and publish the website, Google Business Profile posts, directory listing guidance, '
  name: LotsBusiness MCP Server
  slug: lots-business-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/lots-business/agentic-access/lots-business-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-business-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lots-business/rate-limits/lots-business-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lots-business-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lots-business/conventions/lots-business-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lots-business-conventions.yml
- group: design
  href: https://artifacts.apis.io/lots-business/conventions/lots-business-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lots-business-conventions.yml
- group: design
  href: https://artifacts.apis.io/lots-business/errors/lots-business-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-business-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lots-business/errors/lots-business-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-business-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lots-business/mcp/lots-business-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lots-business-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/lots-business/integrations/lots-business-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lots-business-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.lots.business/llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-business/scopes/lots-business-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lots-business-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lots-business/authentication/lots-business-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-business-authentication.yml
- group: other
  href: https://artifacts.apis.io/lots-business/capabilities/lots-business-capability-edges.yml
  title: LotsBusiness Business Capability Map
  type: CapabilityMap
  url: capabilities/lots-business-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-business-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-business/plans/lots-business-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-business-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-business/rules/lots-business-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-business-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-business/json-ld/lots-business-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-business-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-business/vocabulary/lots-business-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-business-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-business/data-model/lots-business-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-business-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lots-business/changelog/lots-business-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-business-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-business/conformance/lots-business-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-business-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-business/llms/lots-business-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-business-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-business-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-business-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-business-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-business/hosts/lots-business-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-business-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-business/vendors/lots-business-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-business-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lots.business/
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.business/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lots.business/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.business/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.business/changelog
- group: company
  title: ''
  type: Blog
  url: https://lots.business/blog
- group: auth
  href: https://artifacts.apis.io/lots-business/security/lots-business-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-business-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-business/security/lots-business-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-business-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.business/
- group: operate
  title: ''
  type: HelpCenter
  url: https://lots.business/help
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://api.lots.business/.well-known/oauth-protected-resource
- group: agent
  title: ''
  type: AgentSkill
  url: https://lots.business/skill.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://lots.business/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lotstech.com/api
created: '2026-11-17'
description: 'LotsBusiness, made by LotsTech, gets a business online and easy to find: a professional website with hosting, a Google Business Profile, business email at its own domain and a directory listing guide, for business owners and the agencies that serve them. Every account gets one free website built with AI and published on a lotssite.com address; paid plans add the owner''s own domain, business email and more pages. Owners work in the dashboard or through their AI assistant over a remote MCP server, and integrations use a REST API documented with a published OpenAPI 3.1 contract.'
image: https://lots.business/og-image.png
json_schemas:
- name: PatchApiV1LotsbusinessSitesSiteidRequest
  property_count: 15
  slug: lots-business-patch-api-v1-lotsbusiness-sites-siteid-request
- name: PostApiV1LotsbusinessBusinessesBusinessidGooglePostsRequest
  property_count: 4
  slug: lots-business-post-api-v1-lotsbusiness-businesses-businessid-google-posts-request
- name: PostApiV1LotsbusinessSitesSiteidImportRequest
  property_count: 3
  slug: lots-business-post-api-v1-lotsbusiness-sites-siteid-import-request
- name: PostApiV1LotsbusinessSitesSiteidUploadsRequest
  property_count: 5
  slug: lots-business-post-api-v1-lotsbusiness-sites-siteid-uploads-request
- name: PostApiV1LotsbusinessSitesSiteidVersionsRequest
  property_count: 3
  slug: lots-business-post-api-v1-lotsbusiness-sites-siteid-versions-request
- name: PutApiV1LotsbusinessSitesSiteidContentRequest
  property_count: 5
  slug: lots-business-put-api-v1-lotsbusiness-sites-siteid-content-request
jsonld:
- class_count: 53
  name: Lots Business Context
  property_count: 86
  slug: lots-business-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.business requiring OAuth; 98 tools listed.
  name: LotsBusiness MCP server
  slug: lotsbusiness-mcp-server
modified: '2026-12-18'
name: LotsBusiness
nav: Providers
network: true
overview: 'LotsBusiness publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Business, Websites, Artificial Intelligence, Email, and Branding.


  The LotsBusiness catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsBusiness'' developer surface includes API reference, authentication, changelog, support, pricing, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: LotsBusiness Plans Pricing
  plan_count: 5
  slug: lots-business-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 97
  name: LotsBusiness Rate Limits
  slug: lots-business-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: LotsBusiness API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: lots-business-rules
scopes:
- name: LotsBusiness Scopes
  scope_count: 6
  slug: lots-business-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 15.1
      score: 34.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.86
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lots-business/lots-business-2026-12-08T225344.png
security:
- kind: authentication
  name: LotsBusiness Authentication
  slug: lots-business-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsBusiness Domain Security
  slug: lots-business-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsBusiness Vulnerability Disclosure
  slug: lots-business-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-business
  slug: lots-business-skill
  url: https://artifacts.apis.io/lots-business/skills/lots-business-skill.md
slug: lots-business
tags:
- Business
- Websites
- Artificial Intelligence
- Email
- Branding
website: https://lots.business/
---
