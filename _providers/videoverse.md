---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Catch me up API from VideoVerse — 1 operation(s) for catch me up.
  name: VideoVerse Catch me up API
  slug: videoverse-catch-me-up-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Clips API from VideoVerse — 1 operation(s) for clips.
  name: VideoVerse Clips API
  slug: videoverse-clips-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Content API from VideoVerse — 1 operation(s) for content.
  name: VideoVerse Content API
  slug: videoverse-content-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Entity Member API from VideoVerse — 4 operation(s) for entity member.
  name: VideoVerse Entity Member API
  slug: videoverse-entity-member-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Highlight Clips API from VideoVerse — 1 operation(s) for highlight clips.
  name: VideoVerse Highlight Clips API
  slug: videoverse-highlight-clips-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Highlights API from VideoVerse — 1 operation(s) for highlights.
  name: VideoVerse Highlights API
  slug: videoverse-highlights-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Match Schedule API from VideoVerse — 4 operation(s) for match schedule.
  name: VideoVerse Match Schedule API
  slug: videoverse-match-schedule-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Match Video API from VideoVerse — 2 operation(s) for match video.
  name: VideoVerse Match Video API
  slug: videoverse-match-video-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Partner API from VideoVerse — 10 operation(s) for partner.
  name: VideoVerse Partner API
  slug: videoverse-partner-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Player API from VideoVerse — 2 operation(s) for player.
  name: VideoVerse Player API
  slug: videoverse-player-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Streams API from VideoVerse — 7 operation(s) for streams.
  name: VideoVerse Streams API
  slug: videoverse-streams-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Team API from VideoVerse — 2 operation(s) for team.
  name: VideoVerse Team API
  slug: videoverse-team-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Tournament API from VideoVerse — 2 operation(s) for tournament.
  name: VideoVerse Tournament API
  slug: videoverse-tournament-api
- baseURL_template: '{PARTNER_BASE_URL}'
  baseurl_source: spec_template
  description: The Webhook API from VideoVerse — 4 operation(s) for webhook.
  name: VideoVerse Webhook API
  slug: videoverse-webhook-api
artifact_total: 26
asyncapis:
- description: ''
  name: Videoverse Magnifi Webhooks
  slug: videoverse-magnifi-webhooks
collections:
- collection_type: postman
  name: Magnifi x Partner Integration Documentation
  slug: postman-videoverse-magnifi-partner-integration
common:
- group: operate
  href: https://artifacts.apis.io/videoverse/rate-limits/videoverse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/videoverse-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/videoverse/capabilities/videoverse-capability-edges.yml
  title: VideoVerse Business Capability Map
  type: CapabilityMap
  url: capabilities/videoverse-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/videoverse/overlays/videoverse-magnifi-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/videoverse-magnifi-partner-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/videoverse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://vverse.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prod.videoverse.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prod.videoverse.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prod.videoverse.dev/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/34141959/2sA3s6EpXt
- group: operate
  title: ''
  type: Support
  url: https://magnifi.ai/raise-a-ticket
- group: company
  title: ''
  type: Blog
  url: https://magnifi.ai/insights/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magnifi-codeverse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magnifi.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magnifi.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/videoverse/security/videoverse-trust-center.yml
  title: ''
  type: Compliance
  url: security/videoverse-trust-center.yml
- group: design
  href: https://artifacts.apis.io/videoverse/conformance/videoverse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/videoverse-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/videoverse/plans/videoverse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videoverse-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/videoverse/packages/videoverse-packages.yml
  title: ''
  type: Packages
  url: packages/videoverse-packages.yml
- group: agent
  href: https://artifacts.apis.io/videoverse/llms/videoverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videoverse-llms.txt
- group: auth
  href: https://artifacts.apis.io/videoverse/security/videoverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videoverse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/videoverse/authentication/videoverse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/videoverse-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/videoverse/terms/videoverse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/videoverse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/videoverse/privacy/videoverse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/videoverse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/videoverse/eligibility/videoverse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/videoverse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/videoverse/ai-preferences/videoverse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/videoverse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/videoverse/data-license/videoverse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/videoverse-data-license.yml
created: '2026-09-04'
description: VideoVerse is an AI video technology company founded in 2016 with offices in the United States, Europe and India, whose flagship SaaS platform Magnifi automatically detects key moments in live and archival footage and turns them into broadcast-ready highlights, vertical cuts, multilingual captions and enriched metadata for sports broadcasters, OTT platforms, leagues, teams, rights holders, news and entertainment. Magnifi publishes a partner REST API covering stream ingestion, clip / highlight / highlight-clip retrieval, match-video export, roster (tournament, team, player) and match-schedule management, entity membership, and HMAC-signed webhook event delivery. The company also ships an Adobe Premiere Pro extension and product lines including Digital Highlight Pro, Logo Detection, Content Moderation Pro, Auto Flip, Web Stories and Reely. VideoVerse was acquired by Minute Media in August 2025.
finops:
- has_sources: true
  method: derived
  name: VideoVerse Finops
  primary_unit: ''
  service_category: ''
  slug: videoverse-finops
  template: true
image: https://wp-dashboard.magnifi.ai/wp-content/uploads/2024/08/image.png
layout: provider
modified: '2026-09-04'
name: VideoVerse
nav: Providers
network: true
overview: 'VideoVerse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Catch me up API, Clips API, Content API, and 11 more. Tagged areas include Video, Artificial Intelligence, Sports, Media, and Broadcasting.


  The VideoVerse catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VideoVerse''s developer surface includes documentation, API reference, support, engineering blog, authentication, and 21 more developer resources.'
plans:
- name: VideoVerse Plans Pricing
  plan_count: 0
  slug: videoverse-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: VideoVerse Rate Limits
  slug: videoverse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: VideoVerse API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 6
  slug: videoverse-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.23
  coverage:
    artifact_dirs: 36
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 64.0
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 44.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/videoverse/videoverse-2026-10-11T132943.png
security:
- kind: authentication
  name: VideoVerse Authentication
  slug: videoverse-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: VideoVerse Domain Security
  slug: videoverse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: VideoVerse Trust Center
  slug: videoverse-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, ISO 9001
skill_count: 3
skills:
- name: videoverse-ingest-live-stream
  slug: videoverse-ingest-live-stream
  url: https://artifacts.apis.io/videoverse/skills/videoverse-ingest-live-stream.md
- name: videoverse-schedule-match-and-link-stream
  slug: videoverse-schedule-match-and-link-stream
  url: https://artifacts.apis.io/videoverse/skills/videoverse-schedule-match-and-link-stream.md
- name: videoverse-subscribe-to-content-events
  slug: videoverse-subscribe-to-content-events
  url: https://artifacts.apis.io/videoverse/skills/videoverse-subscribe-to-content-events.md
slug: videoverse
tags:
- Video
- Artificial Intelligence
- Sports
- Media
- Broadcasting
- Video Editing
- Highlights
- Content Creation
- Machine Learning
- Webhook
website: https://vverse.ai/
---
