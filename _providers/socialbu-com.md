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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: SocialBu Agentic Access
  operation_count: 92
  slug: socialbu-com-agentic-access
  summary_line: 92 operations · 44 acting
api_count: 2
apis:
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage your social accounts
  name: SocialBu Accounts API
  slug: socialbu-com-accounts-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage employee advocacy enrollment separately from workspace membership.
  name: SocialBu Advocacy API
  slug: socialbu-com-advocacy-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: The AI Tools API from SocialBu — 2 operation(s) for ai tools.
  name: SocialBu AI Tools API
  slug: socialbu-com-ai-tools-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Authenticate api requests
  name: SocialBu Authentication API
  slug: socialbu-com-authentication-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Generate content using AI
  name: SocialBu Content Generation API
  slug: socialbu-com-content-generation-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Access curated content.
  name: SocialBu Curation API
  slug: socialbu-com-curation-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Get valuable insights about your account's content.
  name: SocialBu Insights API
  slug: socialbu-com-insights-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: 'Upload media files to your posts. It involves a three-step process: 1. Get a signed URL for direct media upload to SocialBu''s storage using `POST /upload_media`. 2. Use the signed_url from Step 1 to u'
  name: SocialBu Media Upload API
  slug: socialbu-com-media-upload-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage your notifications.
  name: SocialBu Notifications API
  slug: socialbu-com-notifications-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage your posts
  name: SocialBu Posts API
  slug: socialbu-com-posts-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage your publishing queues and queue items.
  name: SocialBu Queues API
  slug: socialbu-com-queues-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Access and manage social inbox conversations.
  name: SocialBu Social Inbox API
  slug: socialbu-com-social-inbox-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage social listening sources, streams, and stream items.
  name: SocialBu Social Listening API
  slug: socialbu-com-social-listening-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage tags for posts or the inbox (post and inbox tags are independent).
  name: SocialBu Tags API
  slug: socialbu-com-tags-api
- baseURL: https://socialbu.com/api/v1
  baseurl_source: declared
  description: Manage your teams
  name: SocialBu Team API
  slug: socialbu-com-team-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/socialbu-com/capabilities/socialbu-com-capability-edges.yml
  title: SocialBu Business Capability Map
  type: CapabilityMap
  url: capabilities/socialbu-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/socialbu-com/agentic-access/socialbu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socialbu-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/socialbu-com/plans/socialbu-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialbu-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialbu-com/rules/socialbu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/socialbu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/socialbu-com/json-ld/socialbu-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialbu-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialbu-com/vocabulary/socialbu-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialbu-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/socialbu-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/socialbu-com/data-model/socialbu-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialbu-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/socialbu-com/authentication/socialbu-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialbu-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/socialbu-com/errors/socialbu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialbu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socialbu-com/conformance/socialbu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialbu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialbu-com/llms/socialbu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialbu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialbu-com/well-known/socialbu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialbu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialbu-com/hosts/socialbu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialbu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialbu-com/vendors/socialbu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialbu-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialbu.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialbu.com/about/privacy
- group: start
  title: ''
  type: Login
  url: https://socialbu.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.socialbu.com/getting-started-at-socialbu
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/socialbu
- group: auth
  href: https://artifacts.apis.io/socialbu-com/security/socialbu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialbu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialbu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://socialbu.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://socialbu.com/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://socialbu.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://socialbu.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://socialbu.com/help
created: '2026-11-24'
description: SocialBu is an AI‑powered social media management platform that helps businesses and creators plan, create, schedule, and analyze posts across multiple networks. It offers AI‑driven drafting, editing, and repurposing of content, as well as automation of RSS feeds, webhooks, and replies. Teams can collaborate with brand approvals, shared workspaces, and performance analytics. Integrations include ChatGPT, Claude, and other AI assistants, plus native support for Facebook, Instagram, X (Twitter), LinkedIn, TikTok, YouTube, Threads, and more. The platform also provides pricing plans, a knowledge base, and developer APIs for programmatic access.
image: https://socialbu.com/images/site/link-preview-for-homepage.webp
json_schemas:
- name: FacebookPostRequest
  property_count: 9
  slug: socialbu-com-facebook-post-request
- name: InstagramPostRequest
  property_count: 9
  slug: socialbu-com-instagram-post-request
- name: LinkedinPostRequest
  property_count: 9
  slug: socialbu-com-linkedin-post-request
- name: ListeningStreamRequest
  property_count: 7
  slug: socialbu-com-listening-stream-request
- name: ListeningStream
  property_count: 23
  slug: socialbu-com-listening-stream
- name: PinterestPostRequest
  property_count: 9
  slug: socialbu-com-pinterest-post-request
- name: TiktokPostRequest
  property_count: 9
  slug: socialbu-com-tiktok-post-request
- name: YoutubePostRequest
  property_count: 9
  slug: socialbu-com-youtube-post-request
jsonld:
- class_count: 32
  name: Socialbu Com Context
  property_count: 134
  slug: socialbu-com-context
layout: provider
modified: '2026-11-24'
name: SocialBu
nav: Providers
network: true
overview: 'SocialBu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Advocacy API, AI Tools API, and 12 more. Tagged areas include Social Media Management, Artificial Intelligence, Scheduling, Team Collaboration, and Analytics.


  The SocialBu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialBu''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: SocialBu Plans Pricing
  plan_count: 4
  slug: socialbu-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SocialBu API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 10
  slug: socialbu-com-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SocialBu Authentication
  slug: socialbu-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SocialBu Domain Security
  slug: socialbu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: socialbu-com-mark-all-notifications-read
  slug: socialbu-com-mark-all-notifications-read
  url: https://artifacts.apis.io/socialbu-com/skills/socialbu-com-mark-all-notifications-read.md
slug: socialbu-com
tags:
- Social Media Management
- Artificial Intelligence
- Scheduling
- Team Collaboration
- Analytics
- Automation
website: https://socialbu.com/
---
