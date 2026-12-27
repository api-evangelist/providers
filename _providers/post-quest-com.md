---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: PostQuest Agentic Access
  operation_count: 19
  slug: post-quest-com-agentic-access
  summary_line: 19 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.post-quest.com/v1
  baseurl_source: declared
  description: Discover connected destinations and their publishing requirements.
  name: PostQuest Accounts API
  slug: post-quest-com-accounts-api
- baseURL: https://api.post-quest.com/v1
  baseurl_source: declared
  description: Read post performance on connected accounts and queue metric syncs.
  name: PostQuest Analytics API
  slug: post-quest-com-analytics-api
- baseURL: https://api.post-quest.com/v1
  baseurl_source: declared
  description: Upload and manage reusable workspace media.
  name: PostQuest Media API
  slug: post-quest-com-media-api
- baseURL: https://api.post-quest.com/v1
  baseurl_source: declared
  description: Create and manage workspace posts and destination results.
  name: PostQuest Posts API
  slug: post-quest-com-posts-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/post-quest-com/capabilities/post-quest-com-capability-edges.yml
  title: PostQuest Business Capability Map
  type: CapabilityMap
  url: capabilities/post-quest-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/post-quest-com/agentic-access/post-quest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/post-quest-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/rules/post-quest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/post-quest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/json-ld/post-quest-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/post-quest-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/post-quest-com/vocabulary/post-quest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/post-quest-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/post-quest-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/data-model/post-quest-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/post-quest-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/conventions/post-quest-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/post-quest-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/conventions/post-quest-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/post-quest-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/errors/post-quest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/post-quest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/post-quest-com/conformance/post-quest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/post-quest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/post-quest-com/llms/post-quest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/post-quest-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/post-quest-com/well-known/post-quest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/post-quest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/post-quest-com/hosts/post-quest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/post-quest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/post-quest-com/vendors/post-quest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/post-quest-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://post-quest.com/terms
- group: operate
  title: ''
  type: Support
  url: https://post-quest.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://post-quest.com/privacy
- group: start
  title: ''
  type: Login
  url: https://post-quest.com/login
- group: company
  title: ''
  type: Blog
  url: https://post-quest.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.post-quest.com/reference
- group: auth
  href: https://artifacts.apis.io/post-quest-com/authentication/post-quest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/post-quest-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/post-quest-com/security/post-quest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/post-quest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://post-quest.com/
created: '2026-11-21'
description: PostQuest is an AI‑powered social media scheduling platform that lets large language model agents such as Claude and ChatGPT manage, create and publish posts across multiple networks. Users can connect their social accounts, set up automated content drafts, and let the AI handle caption generation, media selection and timing. The service offers a free 7‑day trial, supports scheduling for platforms like Instagram, TikTok, YouTube, LinkedIn, Facebook, Threads, Bluesky and Mastodon, and provides an MCP API for developers to integrate AI agents directly.
image: https://post-quest.com/PostQuest_OG_new.jpg
json_schemas:
- name: AnalyticsSummary
  property_count: 9
  slug: post-quest-com-analytics-summary
- name: AnalyticsSyncResponse
  property_count: 4
  slug: post-quest-com-analytics-sync-response
- name: MediaBase64Input
  property_count: 2
  slug: post-quest-com-media-base64-input
- name: PostAnalyticsDailyResponse
  property_count: 1
  slug: post-quest-com-post-analytics-daily-response
- name: PostAnalytics
  property_count: 12
  slug: post-quest-com-post-analytics
- name: SocialAccountListResponse
  property_count: 3
  slug: post-quest-com-social-account-list-response
jsonld:
- class_count: 34
  name: Post Quest Com Context
  property_count: 117
  slug: post-quest-com-context
layout: provider
modified: '2026-11-21'
name: PostQuest
nav: Providers
network: true
overview: 'PostQuest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Analytics API, Media API, and 1 more. Tagged areas include Artificial Intelligence, Social Media, Scheduler, Automation, and Marketing.


  The PostQuest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostQuest''s developer surface includes support, engineering blog, API reference, authentication, and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: PostQuest API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: post-quest-com-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 87.3
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PostQuest Authentication
  slug: post-quest-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PostQuest Domain Security
  slug: post-quest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: post-quest-com-manage-media
  slug: post-quest-com-manage-media
  url: https://artifacts.apis.io/post-quest-com/skills/post-quest-com-manage-media.md
slug: post-quest-com
tags:
- Artificial Intelligence
- Social Media
- Scheduler
- Automation
- Marketing
website: https://post-quest.com/
---
