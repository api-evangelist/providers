---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Narrareach Agentic Access
  operation_count: 49
  slug: narrareach-com-agentic-access
  summary_line: 49 operations · 23 acting
api_count: 1
apis:
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Plan long-form articles and have Narrareach write them into drafts in the writer's voice.
  name: Narrareach Article briefs API
  slug: narrareach-com-article-briefs-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Schedule and manage long-form article publishing.
  name: Narrareach Articles API
  slug: narrareach-com-articles-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Validate a scoped automation token.
  name: Narrareach Authentication API
  slug: narrareach-com-authentication-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Read and reply to direct-message conversations from the writer's connected accounts.
  name: Narrareach Direct Messages API
  slug: narrareach-com-direct-messages-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Create, read, update, and delete short-form posts.
  name: Narrareach Notes API
  slug: narrareach-com-notes-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Read asynchronous operation state.
  name: Narrareach Operations API
  slug: narrareach-com-operations-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Pull, reply to, and triage Substack reader activity.
  name: Narrareach Reader Activity API
  slug: narrareach-com-reader-activity-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Read stored Stats outcomes, engagement peaks, and audience snapshots.
  name: Narrareach Stats API
  slug: narrareach-com-stats-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Lists the token user's saved posts across Substack saves, the Medium reading list, X bookmarks, Bluesky bookmarks and posts saved in Narrareach, de-duplicated and newest first, with a per-platform syn
  name: Narrareach Saved Posts API
  slug: narrareach-com-saved-posts-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Timely topic suggestions for the writer's content pillars.
  name: Narrareach Topics API
  slug: narrareach-com-topics-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Transcripts of YouTube videos, podcast episodes, and audio files.
  name: Narrareach Transcripts API
  slug: narrareach-com-transcripts-api
- baseURL: https://www.narrareach.com
  baseurl_source: declared
  description: Events Narrareach POSTs to an endpoint registered in Settings → Integrations → REST API & webhooks.
  name: Narrareach Webhooks API
  slug: narrareach-com-webhooks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Narrareach Com Webhooks
  slug: narrareach-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/narrareach-com/capabilities/narrareach-com-capability-edges.yml
  title: Narrareach Business Capability Map
  type: CapabilityMap
  url: capabilities/narrareach-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/narrareach-com/integrations/narrareach-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/narrareach-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/narrareach-com/agentic-access/narrareach-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/narrareach-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/narrareach-com/plans/narrareach-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/narrareach-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/rules/narrareach-com-rules.yml
  title: ''
  type: Spectral
  url: rules/narrareach-com-rules.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/json-ld/narrareach-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/narrareach-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/narrareach-com/vocabulary/narrareach-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/narrareach-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/narrareach-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/asyncapi/narrareach-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/narrareach-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/data-model/narrareach-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/narrareach-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/narrareach-com/changelog/narrareach-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/narrareach-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/conventions/narrareach-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/narrareach-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/conventions/narrareach-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/narrareach-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/narrareach-com/authentication/narrareach-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/narrareach-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/errors/narrareach-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/narrareach-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/narrareach-com/conformance/narrareach-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/narrareach-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/narrareach-com/llms/narrareach-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/narrareach-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/narrareach-com/well-known/narrareach-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/narrareach-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/narrareach-com/hosts/narrareach-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/narrareach-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/narrareach-com/vendors/narrareach-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/narrareach-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.narrareach.com/features/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.narrareach.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.narrareach.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.narrareach.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.narrareach.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.narrareach.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.narrareach.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.narrareach.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.narrareach.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.narrareach.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.narrareach.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/narrareach-com/security/narrareach-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narrareach-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://narrareach.com/
created: '2026-11-19'
description: Narrareach is an AI‑powered publishing platform that helps writers and creators automate content creation, distribution, and audience engagement across multiple channels such as Substack, Medium, LinkedIn, X, and more. It offers features like subscriber attribution, AI‑generated notes, carousel creation, SEO optimization, and a unified voice assistant that learns from a user’s own posts. The service includes tools for scheduling, analytics, and integration with popular AI models like Claude and ChatGPT, aiming to become the go‑to voice for niche creators.
image: https://www.narrareach.com/api/og/home
json_schemas:
- name: ArticleBrief
  property_count: 15
  slug: narrareach-com-article-brief
- name: AutomationScope
  property_count: 0
  slug: narrareach-com-automation-scope
- name: ConversationListResponse
  property_count: 4
  slug: narrareach-com-conversation-list-response
- name: ConversationReplyDraftOnlyResponse
  property_count: 2
  slug: narrareach-com-conversation-reply-draft-only-response
- name: ConversationReplyDraftResponse
  property_count: 3
  slug: narrareach-com-conversation-reply-draft-response
- name: ConversationResponse
  property_count: 4
  slug: narrareach-com-conversation-response
- name: CreateNotesRequest
  property_count: 20
  slug: narrareach-com-create-notes-request
- name: CreateTranscriptRequest
  property_count: 4
  slug: narrareach-com-create-transcript-request
- name: ReaderActivityListResponse
  property_count: 5
  slug: narrareach-com-reader-activity-list-response
- name: ReaderReplyContext
  property_count: 3
  slug: narrareach-com-reader-reply-context
- name: ReaderReplyDraft
  property_count: 16
  slug: narrareach-com-reader-reply-draft
- name: ReplyToReaderActivityRequest
  property_count: 2
  slug: narrareach-com-reply-to-reader-activity-request
- name: ReplyToReaderActivityResponse
  property_count: 4
  slug: narrareach-com-reply-to-reader-activity-response
- name: SavedPosts
  property_count: 5
  slug: narrareach-com-saved-posts
- name: ScheduleArticleRequest
  property_count: 26
  slug: narrareach-com-schedule-article-request
- name: StatsInsightsResponse
  property_count: 8
  slug: narrareach-com-stats-insights-response
- name: TopicSuggestions
  property_count: 6
  slug: narrareach-com-topic-suggestions
- name: UpdateReaderActivityResponse
  property_count: 2
  slug: narrareach-com-update-reader-activity-response
jsonld:
- class_count: 44
  name: Narrareach Com Context
  property_count: 174
  slug: narrareach-com-context
layout: provider
modified: '2026-12-03'
name: Narrareach
nav: Providers
network: true
overview: 'Narrareach publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Article briefs API, Articles API, Authentication API, and 9 more. Tagged areas include Artificial Intelligence, Publishing, Content Automation, Multi-Channel, and Software-as-a-Service.


  The Narrareach catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Narrareach''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 26 more developer resources.'
plans:
- name: Narrareach Plans Pricing
  plan_count: 3
  slug: narrareach-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Narrareach API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 9
  slug: narrareach-com-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.11
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 85.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Narrareach Authentication
  slug: narrareach-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Narrareach Domain Security
  slug: narrareach-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: narrareach-com-article-briefs-workflow
  slug: narrareach-com-article-briefs-workflow
  url: https://artifacts.apis.io/narrareach-com/skills/narrareach-com-article-briefs-workflow.md
- name: narrareach-com-article-scheduling
  slug: narrareach-com-article-scheduling
  url: https://artifacts.apis.io/narrareach-com/skills/narrareach-com-article-scheduling.md
- name: narrareach-com-create-and-preview-note
  slug: narrareach-com-create-and-preview-note
  url: https://artifacts.apis.io/narrareach-com/skills/narrareach-com-create-and-preview-note.md
- name: narrareach-com-send-direct-message-reply
  slug: narrareach-com-send-direct-message-reply
  url: https://artifacts.apis.io/narrareach-com/skills/narrareach-com-send-direct-message-reply.md
- name: narrareach-com-transcript-flow
  slug: narrareach-com-transcript-flow
  url: https://artifacts.apis.io/narrareach-com/skills/narrareach-com-transcript-flow.md
slug: narrareach-com
tags:
- Artificial Intelligence
- Publishing
- Content Automation
- Multi-Channel
- Software-as-a-Service
website: https://narrareach.com/
---
