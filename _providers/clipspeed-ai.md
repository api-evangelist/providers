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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 40.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.clipspeed.ai/api/v1
  baseurl_source: declared
  description: 'REST API for ClipSpeedAI documented on its developer docs: generate captioned short-form clips from long videos and live streams, list and download clip projects, restyle captions, schedule posts and '
  name: ClipSpeed API
  slug: clipspeed-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/clipspeed-ai/capabilities/clipspeed-ai-capability-edges.yml
  title: ClipSpeedAI Business Capability Map
  type: CapabilityMap
  url: capabilities/clipspeed-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/clipspeed-ai/well-known/clipspeed-ai-turbosurge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipspeed-ai-turbosurge-security.txt
- group: operate
  href: https://artifacts.apis.io/clipspeed-ai/rate-limits/clipspeed-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clipspeed-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clipspeed-ai/plans/clipspeed-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipspeed-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/rules/clipspeed-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/clipspeed-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/json-ld/clipspeed-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipspeed-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/vocabulary/clipspeed-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipspeed-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clipspeed-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/data-model/clipspeed-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipspeed-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clipspeed-ai/changelog/clipspeed-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clipspeed-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/conventions/clipspeed-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipspeed-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://turbosurge.ai/legal/terms#s15-7
- group: auth
  href: https://artifacts.apis.io/clipspeed-ai/authentication/clipspeed-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipspeed-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/lifecycle/clipspeed-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipspeed-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/errors/clipspeed-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipspeed-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clipspeed-ai/conformance/clipspeed-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipspeed-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/clipspeed-ai/overlays/clipspeed-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clipspeed-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clipspeed-ai/llms/clipspeed-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipspeed-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/clipspeed-ai/mcp/clipspeed-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clipspeed-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clipspeed-ai/mcp/clipspeed-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clipspeed-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clipspeed-ai/well-known/clipspeed-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipspeed-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/clipspeed-ai/well-known/clipspeed-ai-clipspeed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipspeed-ai-clipspeed-security.txt
- group: agent
  href: https://artifacts.apis.io/clipspeed-ai/well-known/clipspeed-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipspeed-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipspeed-ai/hosts/clipspeed-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clipspeed-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipspeed-ai/integrations/clipspeed-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clipspeed-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clipspeed-ai/vendors/clipspeed-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clipspeed-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/clipspeed-ai/packages/clipspeed-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/clipspeed-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/clipspeed-ai/packages/clipspeed-ai-packages.yml
  title: ''
  type: Packages
  url: packages/clipspeed-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/clipspeed-ai/security/clipspeed-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clipspeed-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clipspeed-ai/security/clipspeed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipspeed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clipspeed.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.clipspeed.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clipspeed.ai/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.clipspeed.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clipspeed.ai/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://www.clipspeed.ai/help/
- group: operate
  title: ''
  type: FAQ
  url: https://www.clipspeed.ai/faq.html
- group: start
  title: ''
  type: SignUp
  url: https://www.clipspeed.ai/app/?trial=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clipspeed.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clipspeed.ai/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thestockgoatballs
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.clipspeed.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/clipspeed-ai/terms/clipspeed-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clipspeed-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clipspeed-ai/privacy/clipspeed-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clipspeed-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clipspeed-ai/eligibility/clipspeed-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clipspeed-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clipspeed-ai/ai-preferences/clipspeed-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clipspeed-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clipspeed-ai/data-license/clipspeed-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clipspeed-ai-data-license.yml
created: '2026-11-04'
description: ClipSpeedAI is an AI video and image studio for creators and brands. It generates AI video (Seedance, Kling, Veo, MiniMax) and images (Nano Banana Pro, GPT Image 2), builds consistent AI influencers, swaps a character into viral videos with Morphaze, makes AI ads, and clips long videos and live streams (YouTube, Twitch, Kick, uploads) into captioned vertical Shorts, Reels and TikToks that can auto-post to social platforms. Everything runs on one credits balance, in a web app, through a REST API at api.clipspeed.ai, and as an MCP server for Claude, ChatGPT, Cursor and other agents.
image: https://www.clipspeed.ai/og-image-v3.png
json_schemas:
- name: GetApiV1ClipsProj8F2A1C9EDownloadAllResponse
  property_count: 3
  slug: clipspeed-ai-get-api-v1-clips-proj8-f2-a1-c9-edownload-all-response
- name: GetApiV1ClipsProj8F2A1C9EResponse
  property_count: 3
  slug: clipspeed-ai-get-api-v1-clips-proj8-f2-a1-c9-eresponse
- name: GetApiV1ClipsResponse
  property_count: 3
  slug: clipspeed-ai-get-api-v1-clips-response
- name: GetApiV1UsageHistoryResponse
  property_count: 4
  slug: clipspeed-ai-get-api-v1-usage-history-response
- name: PostApiV1DiscoverResponse
  property_count: 4
  slug: clipspeed-ai-post-api-v1-discover-response
- name: PostApiV1ScheduleResponse
  property_count: 4
  slug: clipspeed-ai-post-api-v1-schedule-response
jsonld:
- class_count: 12
  name: Clipspeed Ai Context
  property_count: 31
  slug: clipspeed-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.clipspeed.ai over streamable HTTP requiring OAuth; 37 tools listed.
  name: ClipSpeedAI MCP
  slug: clipspeedai-mcp
modified: '2026-11-04'
name: ClipSpeedAI
nav: Providers
network: true
overview: 'ClipSpeedAI is listed with 1 API on the [APIs.io](https://apis.io/) network: ClipSpeed API. Tagged areas include Company, AI Video, Video Clipping, Image Generation, and Generative AI.


  The ClipSpeedAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClipSpeedAI''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, FAQ, and 40 more developer resources.'
plans:
- name: ClipSpeedAI Plans Pricing
  plan_count: 3
  slug: clipspeed-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: ClipSpeedAI Rate Limits
  slug: clipspeed-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ClipSpeedAI API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: clipspeed-ai-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 17.9
      score: 29.8
      weight: 0.15
    base: 50.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.07
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClipSpeedAI Authentication
  slug: clipspeed-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ClipSpeedAI Domain Security
  slug: clipspeed-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ClipSpeedAI Vulnerability Disclosure
  slug: clipspeed-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: clipspeed-ai-audit-credit-usage
  slug: clipspeed-ai-audit-credit-usage
  url: https://artifacts.apis.io/clipspeed-ai/skills/clipspeed-ai-audit-credit-usage.md
- name: clipspeed-ai-clip-video-and-download
  slug: clipspeed-ai-clip-video-and-download
  url: https://artifacts.apis.io/clipspeed-ai/skills/clipspeed-ai-clip-video-and-download.md
- name: clipspeed-ai-restyle-captions
  slug: clipspeed-ai-restyle-captions
  url: https://artifacts.apis.io/clipspeed-ai/skills/clipspeed-ai-restyle-captions.md
- name: clipspeed-ai-trending-to-scheduled-post
  slug: clipspeed-ai-trending-to-scheduled-post
  url: https://artifacts.apis.io/clipspeed-ai/skills/clipspeed-ai-trending-to-scheduled-post.md
slug: clipspeed-ai
tags:
- Company
- AI Video
- Video Clipping
- Image Generation
- Generative AI
- Live Streaming
- Social Media
- MCP
website: https://www.clipspeed.ai/
---
