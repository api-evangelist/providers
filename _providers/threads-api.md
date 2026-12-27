---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: Threads Agentic Access
  operation_count: 32
  slug: threads-api-agentic-access
  summary_line: 32 operations · 10 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: Authorization is a required step to get the necessary user permissions to act on behalf of the user. Please take a look at the [walkthrough of the authentication process](https://developers.facebook.c
  name: Threads Authorization API
  phrasing_intents:
  - id: postOauthAccessToken
    intent: Exchange an authorization code for a short-lived token
    question: How do I turn an authorization code into a short-lived access token?
  - id: getAccessToken
    intent: Exchange a short-lived token for a long-lived token
    question: How do I turn a short-lived user token into a long-lived one?
  phrasing_ops: 2
  slug: threads-api-authorization-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: 'This folder will enable you to: 1. Create a Media Container. The API will return a Media Container ID which will be used in the second step. 2. Publish a single Quote post.'
  name: Threads Post to Threads > Quote Threads Posts API
  phrasing_intents:
  - id: postMeThreadsPublish
    intent: Publish a quote post to Threads
    question: How do I share a quote post on Threads?
  phrasing_ops: 1
  slug: threads-api-post-to-threads-quote-threads-posts-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: This folder will enable you to repost an original Threads post.
  name: Threads Post to Threads > Repost Threads Posts API
  phrasing_intents:
  - id: postByThreadIdRepost
    intent: Repost a Threads post
    question: How do I repost a post on Threads?
  phrasing_ops: 1
  slug: threads-api-post-to-threads-repost-threads-posts-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: The Threads Reply Moderation API allows you to read and manage replies to users' own Threads.
  name: Threads Read And Manage Threads > Read and Manage Threads Replies API
  phrasing_intents:
  - id: postMeThreads
    intent: Control who can reply to a post
    question: How do I restrict who can reply to a post I publish?
  - id: getByThreadIdReplies
    intent: List top-level replies to a thread
    question: How do I see the top-level replies on a thread?
  - id: getByThreadIdConversation
    intent: List all replies in a thread conversation
    question: How do I see every reply in a thread conversation?
  - id: postByReplyThreadIdManageReply
    intent: Hide or unhide a top-level reply
    question: How do I hide a top-level reply on a thread?
  phrasing_ops: 4
  slug: threads-api-read-and-manage-threads-read-and-manage-threads-replies-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: This folder will enable you to use the Threads API to retrieve details about a user's own replies.
  name: Threads Read And Manage Threads > Read Replies Media Objects API
  phrasing_intents:
  - id: getMeReplies
    intent: List my replies
    question: Which replies have I posted on Threads?
  phrasing_ops: 1
  slug: threads-api-read-and-manage-threads-read-replies-media-objects-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: This folder will enable you to use the Threads API to retrieve details about posts and accounts.
  name: Threads Read And Manage Threads > Read Threads Insights API
  phrasing_intents:
  - id: getByThreadIdInsights
    intent: Get insights for a post
    question: How many views and likes has a particular post received?
  - id: getMeThreadsInsights
    intent: Get my account insights
    question: How is my account performing overall?
  phrasing_ops: 2
  slug: threads-api-read-and-manage-threads-read-threads-insights-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: This folder will enable you to use the Threads API to retrieve details about posts.
  name: Threads Read And Manage Threads > Retrieve Threads Media Objects API
  phrasing_intents:
  - id: getMeThreads
    intent: List a user's Threads posts
    question: Which Threads posts has a user created?
  - id: getByThreadId
    intent: Get a Threads post
    question: How do I see the details of one Threads post?
  phrasing_ops: 2
  slug: threads-api-read-and-manage-threads-retrieve-threads-media-objects-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: This folder will enable you to get profile information about a Threads user.
  name: Threads Read And Manage Threads > Retrieve Threads Profiles API
  phrasing_intents:
  - id: getMe
    intent: Get my own Threads profile
    question: What is my own Threads user ID and username?
  phrasing_ops: 1
  slug: threads-api-read-and-manage-threads-retrieve-threads-profiles-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: This folder will enbale you to perform basic toubleshooting.
  name: Threads Troubleshooting API
  phrasing_intents:
  - id: getByContainerId
    intent: Check a container's publishing status
    question: Has my container finished publishing yet?
  - id: getMeThreadsPublishingLimit
    intent: Check my Threads publishing quota
    question: How many Threads can I publish per day?
  phrasing_ops: 2
  slug: threads-api-troubleshooting-api
- baseURL: https://graph.threads.net
  baseurl_source: declared
  description: The Publishing API from Facebook — 2 operation(s) for publishing.
  name: Threads Publishing API
  slug: threads-api-publishing-api
artifact_total: 36
collections:
- collection_type: open
  name: Threads Authorization API
  slug: open-threads-api-authorization-api
- collection_type: open
  name: Threads Authorization Post to Threads > Quote Threads Posts API
  slug: open-threads-api-post-to-threads-quote-threads-posts-api
- collection_type: open
  name: Threads Authorization Post to Threads > Repost Threads Posts API
  slug: open-threads-api-post-to-threads-repost-threads-posts-api
- collection_type: open
  name: Threads Authorization Read And Manage Threads > Read and Manage Threads Replies API
  slug: open-threads-api-read-and-manage-threads-read-and-manage-threads-replies-api
- collection_type: open
  name: Threads Authorization Read And Manage Threads > Read Replies Media Objects API
  slug: open-threads-api-read-and-manage-threads-read-replies-media-objects-api
- collection_type: open
  name: Threads Authorization Read And Manage Threads > Read Threads Insights API
  slug: open-threads-api-read-and-manage-threads-read-threads-insights-api
- collection_type: open
  name: Threads Authorization Read And Manage Threads > Retrieve Threads Media Objects API
  slug: open-threads-api-read-and-manage-threads-retrieve-threads-media-objects-api
- collection_type: open
  name: Threads Authorization Read And Manage Threads > Retrieve Threads Profiles API
  slug: open-threads-api-read-and-manage-threads-retrieve-threads-profiles-api
- collection_type: open
  name: Threads Authorization Troubleshooting API
  slug: open-threads-api-troubleshooting-api
- collection_type: open
  name: Threads API
  slug: open-threads-api
common:
- group: design
  href: https://artifacts.apis.io/threads-api/rules/threads-api-rules.yml
  title: ''
  type: Spectral
  url: rules/threads-api-rules.yml
- group: design
  href: https://artifacts.apis.io/threads-api/rules/threads-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/threads-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/threads-api/json-ld/threads-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threads-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/threads-api/vocabulary/threads-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threads-api-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/threads-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/threads-api/data-model/threads-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threads-api-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://about.meta.com/security/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/threads-api/conformance/threads-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threads-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/threads-api/overlays/threads-api-authorization-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/threads-api-authorization-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/threads-api/well-known/threads-api-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/threads-api-www-security.txt
- group: agent
  href: https://artifacts.apis.io/threads-api/well-known/threads-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threads-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/threads-api/hosts/threads-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threads-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/threads-api/integrations/threads-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/threads-api-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/threads-api/packages/threads-api-packages.yml
  title: ''
  type: SDKs
  url: packages/threads-api-packages.yml
- group: build
  href: https://artifacts.apis.io/threads-api/packages/threads-api-packages.yml
  title: ''
  type: Packages
  url: packages/threads-api-packages.yml
- group: commercial
  href: https://artifacts.apis.io/threads-api/plans/threads-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/threads-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/threads-api/rate-limits/threads-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/threads-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/threads-api/finops/threads-api-finops.yml
  title: ''
  type: FinOps
  url: finops/threads-api-finops.yml
- group: other
  href: https://artifacts.apis.io/threads-api/capabilities/threads-api-capability-edges.yml
  title: Threads Business Capability Map
  type: CapabilityMap
  url: capabilities/threads-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/threads-api/agentic-access/threads-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/threads-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/threads-api/security/threads-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/threads-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/threads-api/security/threads-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threads-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/threads-api/authentication/threads-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threads-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.threads.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.facebook.com/docs/threads/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.facebook.com/docs/threads/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.facebook.com/docs/threads/get-started/get-access-tokens-and-permissions
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.facebook.com/docs/threads/changelog
- group: design
  title: ''
  type: Webhooks
  url: https://developers.facebook.com/docs/threads/webhooks
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/meta/threads/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.facebook.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facebook.com/privacy/policy/
- group: commercial
  href: https://artifacts.apis.io/threads-api/terms/threads-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/threads-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/threads-api/eligibility/threads-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/threads-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/threads-api/data-license/threads-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/threads-api-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: OpenAPI endpoint https://graph.threads.net/openapi.json returned 400 invalid token, and no spec is publicly available; docs are HTML only.
  evidence:
  - status: 400
    url: https://graph.threads.net/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2024-11-16'
description: The Meta Threads API enables developers to build integrations for the Threads social media platform. It supports publishing text, image, video, carousel, and quote posts, reading and managing replies, accessing profile information, retrieving media insights, and managing account settings. Authentication uses OAuth 2.0 with scoped access tokens.
examples:
- key_count: 2
  name: Threads Get List Threads Example
  slug: threads-api-get-list-threads-example
- key_count: 2
  name: Threads Get Post Insights Example
  slug: threads-api-get-post-insights-example
finops:
- has_sources: false
  method: generated
  name: Threads Finops
  primary_unit: request
  service_category: API
  slug: threads-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/threads-api.png
json_schemas:
- name: Thread
  property_count: 17
  slug: threads-api-thread
- name: ThreadsPostRequest
  property_count: 4
  slug: threads-api-threads-post-request
json_structures:
- name: Threads Thread Structure
  property_count: 0
  slug: threads-api-thread-structure
jsonld:
- class_count: 26
  name: Threads Api Context
  property_count: 0
  slug: threads-api-context
layout: provider
modified: '2026-05-19'
name: Threads
nav: Providers
network: true
overview: 'Threads publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authorization API, Post to Threads > Quote Threads Posts API, Post to Threads > Repost Threads Posts API, and 7 more. Tagged areas include Social, Social Network, Meta, Publishing, and Media.


  The Threads catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Threads'' developer surface includes authentication, getting-started guide, changelog, and 32 more developer resources.'
plans:
- name: Threads Plans Pricing
  plan_count: 3
  slug: threads-api-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Threads Rate Limits
  slug: threads-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Threads — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: threads-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Threads API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: threads-api-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.62
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 50.4
    developer_ergonomics: 62.2
    discoverability: 76.8
    operational_transparency: 38.1
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 10.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/threads-api/threads-api-2026-08-17T083445.png
security:
- kind: authentication
  name: Threads Authentication
  slug: threads-api-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Threads Domain Security
  slug: threads-api-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Threads Vulnerability Disclosure
  slug: threads-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: threads-api-read-and-manage-replies
  slug: threads-api-read-and-manage-replies
  url: https://artifacts.apis.io/threads-api/skills/threads-api-read-and-manage-replies.md
slug: threads-api
tags:
- Social
- Social Network
- Meta
- Publishing
- Media
website: https://www.threads.net/
---
