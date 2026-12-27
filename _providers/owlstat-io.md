---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.owlstat.io/api/mcp
  baseurl_source: declared
  description: Read followers, engagement, posts, Reels and growth for the Instagram accounts in an OwlStat workspace from your own scripts and dashboards, authenticated with an OwlStat API key.
  name: OwlStat Instagram Analytics API
  slug: instagram-analytics-api
- baseURL: https://api.owlstat.io/api/schedule
  baseurl_source: declared
  description: Schedule Instagram photos, carousels, reels and stories from your own dashboard or script by uploading media files and adding, moving and cancelling posts.
  name: OwlStat Instagram Scheduling API
  slug: schedule-api
- description: Hosted remote MCP server (streamable HTTP) that lets Claude, ChatGPT, Cursor and Codex read Instagram and TikTok analytics and manage the schedule for the accounts in an OwlStat workspace, authenticat
  name: OwlStat MCP Server
  slug: mcp-server
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/owlstat-io/rate-limits/owlstat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/owlstat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/owlstat-io/plans/owlstat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/owlstat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/rules/owlstat-io-rules.yml
  title: ''
  type: Spectral
  url: rules/owlstat-io-rules.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/json-ld/owlstat-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/owlstat-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/owlstat-io/vocabulary/owlstat-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/owlstat-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/owlstat-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/data-model/owlstat-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/owlstat-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/owlstat-io/changelog/owlstat-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/owlstat-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/conventions/owlstat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/owlstat-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/owlstat-io/authentication/owlstat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/owlstat-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/lifecycle/owlstat-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/owlstat-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/errors/owlstat-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/owlstat-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/owlstat-io/conformance/owlstat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/owlstat-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/owlstat-io/overlays/owlstat-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/owlstat-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/owlstat-io/llms/owlstat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owlstat-io-llms.txt
- group: build
  href: https://artifacts.apis.io/owlstat-io/mcp/owlstat-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/owlstat-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/owlstat-io/mcp/owlstat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/owlstat-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/owlstat-io/well-known/owlstat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owlstat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/owlstat-io/hosts/owlstat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/owlstat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/owlstat-io/integrations/owlstat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/owlstat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/owlstat-io/vendors/owlstat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/owlstat-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/owlstat
- group: company
  title: ''
  type: Website
  url: https://owlstat.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://owlstat.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://owlstat.io/developers/instagram-analytics-api/
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://owlstat.io/instagram-mcp/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/francescovaglia/owlstat-instagram-tiktok-mcp
- group: company
  title: ''
  type: Blog
  url: https://owlstat.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://owlstat.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://owlstat.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://owlstat.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://owlstat.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://owlstat.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://owlstat.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/owlstat
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/owlstat
- group: auth
  href: https://artifacts.apis.io/owlstat-io/security/owlstat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owlstat-io-domain-security.yml
created: '2026-12-25'
description: 'OwlStat is a white-label Instagram, TikTok and YouTube Shorts analytics platform built for marketing agencies, creators and brands. Agencies deliver branded analytics dashboards and automated PDF client reports under their own logo and custom domain, with growth tracking, engagement-rate metrics, audience insights and best-time-to-post analysis. Developers can reach their OwlStat workspace data through an Instagram Analytics API, an Instagram Scheduling API and a hosted MCP server for Claude, ChatGPT, Cursor and Codex, all authenticated with one API key. Listed in the MCP registry as "OwlStat: Instagram & TikTok Analytics".'
image: https://owlstat.io/images/owl-cover.png
json_schemas:
- name: PostApiSchedulePostsRequest
  property_count: 5
  slug: owlstat-io-post-api-schedule-posts-request
jsonld:
- class_count: 1
  name: Owlstat Io Context
  property_count: 5
  slug: owlstat-io-context
layout: provider
mcp_servers:
- description: OwlStat MCP server — Instagram analytics for AI assistants
  name: OwlStat MCP Server
  slug: owlstat
modified: '2026-12-25'
name: OwlStat
nav: Providers
network: true
overview: 'OwlStat is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Instagram Analytics API, Instagram Scheduling API, and 1 more. Tagged areas include Company, Analytics, Instagram, TikTok, and Social Media.


  The OwlStat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OwlStat''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, signup flow, and 30 more developer resources.'
plans:
- name: OwlStat Plans Pricing
  plan_count: 5
  slug: owlstat-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: OwlStat Rate Limits
  slug: owlstat-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: OwlStat API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: owlstat-io-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 43.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 39.0
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OwlStat Authentication
  slug: owlstat-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OwlStat Domain Security
  slug: owlstat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: list-workspace-accounts
  slug: owlstat-io-list-workspace-accounts
  url: https://artifacts.apis.io/owlstat-io/skills/owlstat-io-list-workspace-accounts.md
- name: schedule-an-instagram-post
  slug: owlstat-io-schedule-an-instagram-post
  url: https://artifacts.apis.io/owlstat-io/skills/owlstat-io-schedule-an-instagram-post.md
slug: owlstat-io
tags:
- Company
- Analytics
- Instagram
- TikTok
- Social Media
- Marketing
- White Label
- MCP
website: https://owlstat.io/
---
