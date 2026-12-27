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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://webhooks.respondology.io/
  baseurl_source: declared
  description: 'Respondology delivers comment moderation and analysis results via webhook. These webhooks provide the outcome of moderation decisions along with any recorded analysis data. To configure or update the '
  name: Respondology Comment Results API
  slug: respondology-comment-results-api
- baseURL: https://webhooks.respondology.io/
  baseurl_source: declared
  description: Send comments to Respondology for moderation and analysis, update or remove them as needed, and check their current processing status.
  name: Respondology Comments API
  phrasing_intents:
  - id: postExternalApiV1Comments
    intent: Submit a comment for moderation or analysis
    question: How do I send a social media comment to Respondology for moderation?
  - id: patchExternalApiV1CommentsById
    intent: Update a submitted comment
    question: Can I edit a comment I already submitted?
  - id: getExternalApiV1CommentsById
    intent: Check a comment's status
    question: Has my comment been processed yet?
  - id: deleteExternalApiV1CommentsById
    intent: Delete a submitted comment
    question: How do I remove a comment I submitted by mistake?
  phrasing_ops: 4
  slug: respondology-comments-api
- baseURL: https://webhooks.respondology.io/
  baseurl_source: declared
  description: The following table lists all of the possible moderation rejection reasons that may be returned in the `moderation_reasons` array when a comment is rejected, ordered alphabetically. If a comment is re
  name: Respondology Moderation Reasons API
  phrasing_intents:
  - id: getModerationReasons
    intent: List moderation rejection reasons
    question: What reasons can I use to reject a comment?
  phrasing_ops: 1
  slug: respondology-moderation-reasons-api
- baseURL: https://webhooks.respondology.io/
  baseurl_source: declared
  description: Respondology delivers post analysis and recording results via webhook. To configure or update the endpoint where result webhooks are sent, contact your account manager.
  name: Respondology Post Results API
  slug: respondology-post-results-api
- baseURL: https://webhooks.respondology.io/
  baseurl_source: declared
  description: Submit posts to Respondology for moderation and analysis, update or remove them as needed, and check their current processing status.
  name: Respondology Posts API
  phrasing_intents:
  - id: postExternalApiV1Posts
    intent: Submit a post for moderation or analysis
    question: How do I send a social media post to Respondology for moderation?
  - id: patchExternalApiV1PostsById
    intent: Update a submitted post
    question: Can I correct the caption on a post I already submitted?
  - id: getExternalApiV1PostsById
    intent: Check a post's status
    question: Has my submitted post been processed yet?
  - id: deleteExternalApiV1PostsById
    intent: Delete a submitted post
    question: Can I remove a post I submitted earlier?
  phrasing_ops: 4
  slug: respondology-posts-api
artifact_total: 17
asyncapis:
- description: ''
  name: Respondology Webhooks
  slug: respondology-webhooks
common:
- group: other
  href: https://artifacts.apis.io/respondology/capabilities/respondology-capability-edges.yml
  title: Respondology Business Capability Map
  type: CapabilityMap
  url: capabilities/respondology-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/respondology/overlays/respondology-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/respondology-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/respondology/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/respondology/security/respondology-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/respondology-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://respondology.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://respondology.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://respondology.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://respondology.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://respondology.com/company/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://respondology.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/respondology
- group: start
  title: ''
  type: Login
  url: https://v2.app.respondology.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.respondology.com/
- group: design
  href: https://artifacts.apis.io/respondology/lifecycle/respondology-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/respondology-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/respondology/changelog/respondology-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/respondology-changelog.yml
- group: build
  href: https://artifacts.apis.io/respondology/packages/respondology-packages.yml
  title: ''
  type: Packages
  url: packages/respondology-packages.yml
- group: agent
  href: https://artifacts.apis.io/respondology/llms/respondology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/respondology-llms.txt
- group: auth
  href: https://artifacts.apis.io/respondology/security/respondology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respondology-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/respondology/plans/respondology-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/respondology-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/respondology/rate-limits/respondology-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/respondology-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/respondology/terms/respondology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/respondology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/respondology/privacy/respondology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/respondology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/respondology/eligibility/respondology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/respondology-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/respondology/ai-preferences/respondology-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/respondology-ai-preferences.yml
created: '2026-08-26'
description: 'Respondology is a Boulder, Colorado social media Comment Activation Platform that helps brands moderate, analyze, and activate the conversations happening in their comment sections. Its three products share one platform: Moderate hides brand-damaging, spam, and toxic comments in under a second using keyphrase and business rules, generative AI, and human moderators across 100+ languages; Respond centralizes paid and organic social comments into a unified inbox and uses AI agents to reply in the brand voice; and Discover pulls comment data from any public handle for sentiment, theme, and trend analysis. Respondology publishes a public OpenAPI 3.1 contract for its external moderation API, letting customers submit posts and comments for moderation and analysis and receive results asynchronously over webhooks.'
finops:
- has_sources: true
  method: derived
  name: Respondology Finops
  primary_unit: subscription
  service_category: ''
  slug: respondology-finops
  template: false
image: https://avatars.githubusercontent.com/u/143194429?v=4
layout: provider
modified: '2026-08-26'
name: Respondology
nav: Providers
network: true
overview: 'Respondology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Comment Results API, Comments API, Moderation Reasons API, and 2 more. Tagged areas include Company, Content Moderation, Social Media, Comment Moderation, and Trust and Safety.


  The Respondology catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Respondology''s developer surface includes pricing, support, engineering blog, changelog, and 20 more developer resources.'
plans:
- name: Respondology Plans Pricing
  plan_count: 3
  slug: respondology-plans-pricing
- name: Respondology Price Estimates
  plan_count: 0
  slug: respondology-price-estimates
random_paper: 37
rate_limits:
- limit_count: 0
  name: Respondology Rate Limits
  slug: respondology-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Respondology API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 1
  slug: respondology-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.3
  coverage:
    artifact_dirs: 36
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 45.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/respondology/respondology-2026-09-02T153555.png
security:
- kind: authentication
  name: Respondology Authentication
  slug: respondology-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Respondology Domain Security
  slug: respondology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Respondology Trust Center
  slug: respondology-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: respondology-handle-result-webhooks
  slug: respondology-handle-result-webhooks
  url: https://artifacts.apis.io/respondology/skills/respondology-handle-result-webhooks.md
- name: respondology-moderate-a-comment
  slug: respondology-moderate-a-comment
  url: https://artifacts.apis.io/respondology/skills/respondology-moderate-a-comment.md
- name: respondology-submit-a-post
  slug: respondology-submit-a-post
  url: https://artifacts.apis.io/respondology/skills/respondology-submit-a-post.md
slug: respondology
tags:
- Company
- Content Moderation
- Social Media
- Comment Moderation
- Trust and Safety
- Artificial Intelligence
- Brand Protection
- Social Listening
- Webhook
- Marketing
website: https://respondology.com/
---
