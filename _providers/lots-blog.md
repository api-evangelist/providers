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
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 2
  name: LotsBlog Agentic Access
  operation_count: 80
  slug: lots-blog-agentic-access
  summary_line: 80 operations · 52 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lots.blog
  baseurl_source: declared
  description: REST API for operating LotsBlog blogs - blogs, posts, scheduling and publishing, topics, images, custom domains and subdirectories, redirects, members and transfers, analytics and sitemap submission -
  name: LotsBlog Lots.Blog API
  slug: lots-blog-lots-blog-api
- description: Remote Streamable HTTP MCP server that lets ChatGPT, Claude and other MCP clients operate a LotsBlog blog, secured with OAuth 2.1 (PKCE, dynamic client registration) and listed in the official MCP Reg
  name: LotsBlog MCP Server
  slug: lots-blog-mcp
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/lots-blog/rate-limits/lots-blog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lots-blog-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/json-ld/lots-blog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-blog-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-blog/data-model/lots-blog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-blog-data-model.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/errors/lots-blog-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-blog-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-status-security.txt
- group: build
  href: https://artifacts.apis.io/lots-blog/integrations/lots-blog-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lots-blog-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/scopes/lots-blog-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lots-blog-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-www-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-blog/agentic-access/lots-blog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lots-blog-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lots-blog/plans/lots-blog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-blog-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/rules/lots-blog-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-blog-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/vocabulary/lots-blog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-blog-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lots-blog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lots-blog/changelog/lots-blog-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-blog-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-blog/errors/lots-blog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lots-blog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lots-blog/conformance/lots-blog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-blog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-blog/llms/lots-blog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-blog-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-blog/well-known/lots-blog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-blog-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-blog/hosts/lots-blog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-blog-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-blog/vendors/lots-blog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-blog-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://lots.blog/help
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.blog/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lots.blog/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.blog/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.lots.blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lots.blog/
- group: auth
  href: https://artifacts.apis.io/lots-blog/authentication/lots-blog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-blog-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/security/lots-blog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-blog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-blog/security/lots-blog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-blog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.blog/
- group: docs
  title: ''
  type: APIReference
  url: https://api.lots.blog/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://lots.blog/agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lotstech.com/
created: '2026-11-17'
description: LotsBlog, from LotsTech, is a blogging platform with hosting, custom domains and subdirectories, technical SEO and AEO support, reader engagement and analytics, built to be operated by AI agents. Founders and marketers create, update, schedule and publish Markdown articles from ChatGPT, Claude or any MCP-capable agent through its remote OAuth-secured MCP server, through the REST API documented with an OpenAPI 3.1 contract, or from the dashboard.
image: https://lots.blog/logo.png
jsonld:
- class_count: 1
  name: Lots Blog Context
  property_count: 2
  slug: lots-blog-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lots.blog requiring OAuth; 43 tools listed.
  name: LotsBlog MCP Server
  slug: lotsblog-mcp-server
modified: '2026-12-18'
name: LotsBlog
nav: Providers
network: true
overview: 'LotsBlog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Lots.Blog API, and 1 more. Tagged areas include Company, Artificial Intelligence, Blogging, Content Creation, and Automation.


  The LotsBlog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsBlog''s developer surface includes changelog, support, pricing, engineering blog, documentation, authentication, API reference, and 31 more developer resources.'
plans:
- name: LotsBlog Plans Pricing
  plan_count: 4
  slug: lots-blog-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: LotsBlog Rate Limits
  slug: lots-blog-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: LotsBlog API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 3
  slug: lots-blog-rules
scopes:
- name: LotsBlog Scopes
  scope_count: 6
  slug: lots-blog-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 58.3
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
    base: 55.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/lots-blog/lots-blog-2026-12-08T225343.png
security:
- kind: authentication
  name: LotsBlog Authentication
  slug: lots-blog-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsBlog Domain Security
  slug: lots-blog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsBlog Vulnerability Disclosure
  slug: lots-blog-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-blog-create-update-get-blog
  slug: lots-blog-create-update-get-blog
  url: https://artifacts.apis.io/lots-blog/skills/lots-blog-create-update-get-blog.md
slug: lots-blog
tags:
- Company
- Artificial Intelligence
- Blogging
- Content Creation
- Automation
website: https://lots.blog/
---
