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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: deploy.social Agentic Access
  operation_count: 18
  slug: deploy-social-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.deploy.social/v1
  baseurl_source: declared
  description: The key you're using and its workspace.
  name: deploy.social Account API
  slug: deploy-social-account-api
- baseURL: https://api.deploy.social/v1
  baseurl_source: declared
  description: The social accounts connected to your workspace, and what each one takes.
  name: deploy.social Destinations API
  slug: deploy-social-destinations-api
- baseURL: https://api.deploy.social/v1
  baseurl_source: declared
  description: 'Videos: upload them, then use them in posts.'
  name: deploy.social Media API
  slug: deploy-social-media-api
- baseURL: https://api.deploy.social/v1
  baseurl_source: declared
  description: What goes out, where, and when.
  name: deploy.social Posts API
  slug: deploy-social-posts-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/deploy-social/agentic-access/deploy-social-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deploy-social-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/deploy-social/rate-limits/deploy-social-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deploy-social-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deploy-social/plans/deploy-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deploy-social-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/rules/deploy-social-rules.yml
  title: ''
  type: Spectral
  url: rules/deploy-social-rules.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/json-ld/deploy-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deploy-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/deploy-social/vocabulary/deploy-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deploy-social-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deploy-social/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/data-model/deploy-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deploy-social-data-model.yml
- group: operate
  href: https://artifacts.apis.io/deploy-social/changelog/deploy-social-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deploy-social-changelog.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/conventions/deploy-social-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/deploy-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/conventions/deploy-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deploy-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/lifecycle/deploy-social-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deploy-social-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/errors/deploy-social-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/deploy-social-error-codes.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/errors/deploy-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deploy-social-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deploy-social/conformance/deploy-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deploy-social-conformance.yml
- group: other
  href: https://artifacts.apis.io/deploy-social/overlays/deploy-social-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deploy-social-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deploy-social/llms/deploy-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deploy-social-llms.txt
- group: build
  href: https://artifacts.apis.io/deploy-social/mcp/deploy-social-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/deploy-social-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/deploy-social/mcp/deploy-social-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deploy-social-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deploy-social/well-known/deploy-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deploy-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/deploy-social/hosts/deploy-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deploy-social-hosts.yml
- group: build
  href: https://artifacts.apis.io/deploy-social/integrations/deploy-social-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deploy-social-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/deploy-social/authentication/deploy-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deploy-social-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deploy-social/security/deploy-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deploy-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deploy.social/
- group: docs
  title: ''
  type: Documentation
  url: https://deploy.social/docs
- group: docs
  title: ''
  type: APIReference
  url: https://deploy.social/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://deploy.social/docs/guides/welcome
- group: start
  title: ''
  type: Quickstart
  url: https://deploy.social/docs/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://deploy.social/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://deploy.social/pricing
- group: start
  title: ''
  type: SignUp
  url: https://deploy.social/app
- group: start
  title: ''
  type: Login
  url: https://deploy.social/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deploy.social/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deploy.social/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://deploy.social/llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:hello@deploy.social
- group: commercial
  href: https://artifacts.apis.io/deploy-social/terms/deploy-social-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deploy-social-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deploy-social/privacy/deploy-social-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deploy-social-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deploy-social/eligibility/deploy-social-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deploy-social-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deploy-social/ai-preferences/deploy-social-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deploy-social-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deploy-social/data-license/deploy-social-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deploy-social-data-license.yml
created: '2026-11-05'
description: 'deploy.social, operated by Deploy Social LLC of Bozeman, Montana, is a cross-posting service for short-form video: upload one video and it publishes to YouTube Shorts, Instagram Reels, TikTok, Facebook Reels, Threads, X and Bluesky at once, with photo and text posts, scheduling, batches, a media library, team workspaces and client approval. On its Standard and Studio plans it offers a REST API (https://api.deploy.social/v1, workspace API key as bearer token) and a remote MCP server that let your own code or an AI assistant upload media, create drafts and publish to connected accounts. A free plan covers five posts a month.'
finops:
- has_sources: true
  method: derived
  name: deploy.social Finops
  primary_unit: subscription
  service_category: ''
  slug: deploy-social-finops
  template: false
image: https://deploy.social/opengraph-image.png?bb7c5600f2ef16bf
json_schemas:
- name: CreatePost
  property_count: 12
  slug: deploy-social-create-post
- name: Destination
  property_count: 8
  slug: deploy-social-destination
- name: Me
  property_count: 5
  slug: deploy-social-me
- name: Media
  property_count: 14
  slug: deploy-social-media
- name: Post
  property_count: 19
  slug: deploy-social-post
- name: UpdatePost
  property_count: 10
  slug: deploy-social-update-post
jsonld:
- class_count: 26
  name: Deploy Social Context
  property_count: 76
  slug: deploy-social-context
layout: provider
mcp_servers:
- description: 'deploy.social''s own hosted MCP server. It lets an assistant work in one Deploy workspace: list connected social accounts, bring in a video or photos, save a draft, publish it once the person agrees, a'
  name: deploy.social MCP server
  slug: deploy-social-mcp-server
modified: '2026-11-05'
name: deploy.social
nav: Providers
network: true
overview: 'deploy.social publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Destinations API, Media API, and 1 more. Tagged areas include Company, Social Media, Video, Short-Form Video, and Cross-Posting.


  The deploy.social catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  deploy.social''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, quickstart, pricing, and 35 more developer resources.'
plans:
- name: deploy.social Plans Pricing
  plan_count: 3
  slug: deploy-social-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 7
  name: deploy.social Rate Limits
  slug: deploy-social-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: deploy.social API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 3
  slug: deploy-social-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.63
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 78.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: deploy.social Authentication
  slug: deploy-social-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: deploy.social Domain Security
  slug: deploy-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: deploy-social-manage-scheduled-posts
  slug: deploy-social-manage-scheduled-posts
  url: https://artifacts.apis.io/deploy-social/skills/deploy-social-manage-scheduled-posts.md
- name: deploy-social-post-a-video
  slug: deploy-social-post-a-video
  url: https://artifacts.apis.io/deploy-social/skills/deploy-social-post-a-video.md
slug: deploy-social
tags:
- Company
- Social Media
- Video
- Short-Form Video
- Cross-Posting
- Scheduling
- Content Publishing
- MCP
website: https://deploy.social/
---
