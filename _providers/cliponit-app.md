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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 6
  name: ClipOnIt Agentic Access
  operation_count: 136
  slug: cliponit-app-agentic-access
  summary_line: 136 operations · 75 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: The Account API from ClipOnIt — 16 operation(s) for account.
  name: ClipOnIt Account API
  slug: cliponit-app-account-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: 'Autonomous production: one call composes, checks and renders a video; jobs, live progress, templates.'
  name: ClipOnIt Agents API
  slug: cliponit-app-agents-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  conformant_ops: 3
  description: Register, login, current user, password reset, Google OAuth.
  name: ClipOnIt Auth API
  slug: cliponit-app-auth-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  conformant_ops: 1
  description: Plans catalogue, Stripe checkout/portal, subscription, invoices.
  name: ClipOnIt Billing API
  slug: cliponit-app-billing-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: Edit state per orientation (layout, keyframes, cuts, subtitles, B-roll, music, emojis), transcript, exports.
  name: ClipOnIt Clips API
  slug: cliponit-app-clips-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: B-roll (Pexels/upload) and music library. Starter plan and above.
  name: ClipOnIt Enrich API
  slug: cliponit-app-enrich-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: 'Fully generated vertical explainer videos (voice-over, subtitles, pixel-art scenes) from a JSON script that references catalogue elements by name. Contract: docs/explainer.md.'
  name: ClipOnIt Explainer API
  slug: cliponit-app-explainer-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: 'AI/vision helpers: auto-reframe on faces, silences, auto-zoom, descriptions, B-roll and emoji suggestions.'
  name: ClipOnIt Smart API
  slug: cliponit-app-smart-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: Connexion, publication consentie, programmation et statistiques TikTok. Session utilisateur uniquement ; aucun outil MCP.
  name: ClipOnIt Tiktok API
  slug: cliponit-app-tiktok-api
- baseURL: https://cliponit.app
  baseurl_source: declared
  description: Import videos (file or URL), processing status, detected clips.
  name: ClipOnIt Videos API
  slug: cliponit-app-videos-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/cliponit-app/capabilities/cliponit-app-capability-edges.yml
  title: ClipOnIt Business Capability Map
  type: CapabilityMap
  url: capabilities/cliponit-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cliponit-app/agentic-access/cliponit-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cliponit-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cliponit-app/rate-limits/cliponit-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cliponit-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cliponit-app/plans/cliponit-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cliponit-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/rules/cliponit-app-rules.yml
  title: ''
  type: Spectral
  url: rules/cliponit-app-rules.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/json-ld/cliponit-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cliponit-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/cliponit-app/vocabulary/cliponit-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cliponit-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cliponit-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/data-model/cliponit-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cliponit-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/conventions/cliponit-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cliponit-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/conventions/cliponit-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cliponit-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/lifecycle/cliponit-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cliponit-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/errors/cliponit-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cliponit-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cliponit-app/conformance/cliponit-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cliponit-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/cliponit-app/overlays/cliponit-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cliponit-app-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cliponit-app/llms/cliponit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cliponit-app-llms.txt
- group: build
  href: https://artifacts.apis.io/cliponit-app/mcp/cliponit-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cliponit-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cliponit-app/mcp/cliponit-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cliponit-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cliponit-app/well-known/cliponit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cliponit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cliponit-app/hosts/cliponit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cliponit-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/cliponit-app/integrations/cliponit-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cliponit-app-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/cliponit-app/packages/cliponit-app-packages.yml
  title: ''
  type: SDKs
  url: packages/cliponit-app-packages.yml
- group: build
  href: https://artifacts.apis.io/cliponit-app/packages/cliponit-app-packages.yml
  title: ''
  type: Packages
  url: packages/cliponit-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/cliponit-app/scopes/cliponit-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cliponit-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cliponit-app/authentication/cliponit-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cliponit-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cliponit-app/security/cliponit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cliponit-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cliponit.app/
- group: docs
  title: ''
  type: Documentation
  url: https://cliponit.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cliponit.app/docs
- group: company
  title: ''
  type: Blog
  url: https://cliponit.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cliponit.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://cliponit.app/help/explainer
- group: start
  title: ''
  type: SignUp
  url: https://cliponit.app/register?next=%2Fdashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cliponit.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cliponit.app/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/MattJeff/cliponit-mcp
- group: commercial
  href: https://artifacts.apis.io/cliponit-app/terms/cliponit-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cliponit-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cliponit-app/privacy/cliponit-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cliponit-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cliponit-app/eligibility/cliponit-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cliponit-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cliponit-app/data-license/cliponit-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cliponit-app-data-license.yml
created: '2026-11-04'
description: 'ClipOnIt is an AI short-form video SaaS (web app at cliponit.app) launched in 2026 by an independent founder in Nantes, France, and hosted in the EU. It offers two tools: an AI clipper that turns a long video or a YouTube link into vertical short clips with auto-reframe and word-by-word captions, and an explainer video editor that turns an idea, text or voice into an illustrated vertical explainer video, with TikTok publishing and a Chrome extension. Both can be driven from Claude or ChatGPT through a built-in MCP server and a REST API (documented at cliponit.app/docs). Its UI is in French and English.'
image: https://cliponit.app/assets/og.png
json_schemas:
- name: BrollResult
  property_count: 6
  slug: cliponit-app-broll-result
- name: Broll
  property_count: 7
  slug: cliponit-app-broll
- name: Clip
  property_count: 13
  slug: cliponit-app-clip
- name: Cut
  property_count: 2
  slug: cliponit-app-cut
- name: ExplainerScript
  property_count: 0
  slug: cliponit-app-explainer-script
- name: Export
  property_count: 13
  slug: cliponit-app-export
- name: FaceTrack
  property_count: 3
  slug: cliponit-app-face-track
- name: Keyframe
  property_count: 4
  slug: cliponit-app-keyframe
- name: Layout
  property_count: 0
  slug: cliponit-app-layout
- name: MusicTrack
  property_count: 4
  slug: cliponit-app-music-track
- name: PlanId
  property_count: 0
  slug: cliponit-app-plan-id
- name: Plan
  property_count: 10
  slug: cliponit-app-plan
- name: Quota
  property_count: 15
  slug: cliponit-app-quota
- name: Subtitles
  property_count: 12
  slug: cliponit-app-subtitles
- name: UserElementInput
  property_count: 9
  slug: cliponit-app-user-element-input
- name: Video
  property_count: 19
  slug: cliponit-app-video
jsonld:
- class_count: 50
  name: Cliponit App Context
  property_count: 197
  slug: cliponit-app-context
layout: provider
mcp_servers:
- description: 'Two products in one server: (1) turn long videos into short, subtitled, reframed clips: import (file or URL), detect viral moments, auto-reframe on faces, cut silences, subtitles, B-roll, music, emoji'
  name: ClipOnIt MCP Server
  slug: cliponit-mcp-server
modified: '2026-11-04'
name: ClipOnIt
nav: Providers
network: true
overview: 'ClipOnIt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Agents API, Auth API, and 7 more. Tagged areas include Company, Video, Artificial Intelligence, Short-Form Video, and Video Editing.


  The ClipOnIt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClipOnIt''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, signup flow, and 33 more developer resources.'
plans:
- name: ClipOnIt Plans Pricing
  plan_count: 4
  slug: cliponit-app-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: ClipOnIt Rate Limits
  slug: cliponit-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: ClipOnIt API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 13
  slug: cliponit-app-rules
scopes:
- name: ClipOnIt Scopes
  scope_count: 1
  slug: cliponit-app-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.29
  coverage:
    artifact_dirs: 35
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 71.5
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClipOnIt Authentication
  slug: cliponit-app-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: ClipOnIt Domain Security
  slug: cliponit-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: clip-long-video-to-shorts
  slug: cliponit-app-clip-long-video-to-shorts
  url: https://artifacts.apis.io/cliponit-app/skills/cliponit-app-clip-long-video-to-shorts.md
- name: produce-explainer-video
  slug: cliponit-app-produce-explainer-video
  url: https://artifacts.apis.io/cliponit-app/skills/cliponit-app-produce-explainer-video.md
- name: publish-to-tiktok
  slug: cliponit-app-publish-to-tiktok
  url: https://artifacts.apis.io/cliponit-app/skills/cliponit-app-publish-to-tiktok.md
slug: cliponit-app
tags:
- Company
- Video
- Artificial Intelligence
- Short-Form Video
- Video Editing
- MCP
- Content Creation
- Social Media
website: https://cliponit.app/
---
