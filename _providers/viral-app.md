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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 3
  name: viral.app Agentic Access
  operation_count: 240
  slug: viral-app-agentic-access
  summary_line: 240 operations · 122 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Analytics for tracked accounts
  name: viral.app Account Analytics API
  slug: viral-app-account-analytics-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: List the ads running on the organization's connected ad accounts with their daily delivery; create TikTok Spark Ads and Meta partnership ads from creator posts for a goal (video views, reach, traffic,
  name: viral.app Ads API
  slug: viral-app-ads-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: 'The briefs creators read: instructions written as markdown or TipTap JSON (read back as both), ordered sample videos, and who reads each brief — the campaigns it is linked to (a campaign holds one bri'
  name: viral.app Briefs API
  slug: viral-app-briefs-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: 'Brand ↔ creator conversations: direct threads and group chats, messages with attachments, read state, and broadcasts to many creators at once.'
  name: viral.app Chat API
  slug: viral-app-chat-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Creator Hub overview KPIs, activity, and leaderboards
  name: viral.app Creator Hub Analytics API
  slug: viral-app-creator-hub-analytics-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: 'The private numbers only an account''s owner sees in TikTok, Instagram or YouTube Studio, shared by creators who connected their account in viral.app: reach, watch time, hook rate (viewers still watchi'
  name: viral.app Creator Insights API
  slug: viral-app-creator-insights-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Creator and campaign management
  name: viral.app Creators API
  slug: viral-app-creators-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: General analytics and overview
  name: viral.app General Analytics API
  slug: viral-app-general-analytics-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Third-party integrations
  name: viral.app Integrations API
  slug: viral-app-integrations-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: 'Optional `/live/*` endpoints for one-off fresh upstream account, video, comment and search lookups on TikTok, Instagram, YouTube, Facebook and Snapchat. You do not need these endpoints for normal API '
  name: viral.app Live Data API
  slug: viral-app-live-data-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Subscription, plan usage, and other organization-level settings
  name: viral.app Organizations API
  slug: viral-app-organizations-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Performance-based creator payouts
  name: viral.app Payouts API
  slug: viral-app-payouts-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: The apps, sites or brands the organization sells (formerly projects). A product id is also a tag id
  name: viral.app Products API
  slug: viral-app-products-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Rules that tag videos automatically — metric conditions or AI, previewed, run over existing videos, and applied to every new video as it syncs
  name: viral.app Tag Workflows API
  slug: viral-app-tag-workflows-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Organization tags and the assignments that put them on accounts and videos
  name: viral.app Tags API
  slug: viral-app-tags-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Manage and monitor tracked accounts
  name: viral.app Track Accounts API
  slug: viral-app-track-accounts-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Manage and monitor individual tracked videos
  name: viral.app Track Individual Videos API
  slug: viral-app-track-individual-videos-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Analytics for tracked videos
  name: viral.app Video Analytics API
  slug: viral-app-video-analytics-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: Browse and inspect viral video library research endpoints
  name: viral.app Viral Video Library API
  slug: viral-app-viral-video-library-api
- baseURL: https://viral.app/api/v1
  baseurl_source: declared
  description: 'The events viral.app sends to your webhook endpoints: a signed `POST` with the event as JSON (`id`, `type`, `timestamp`, `organizationId`, `externalId`, `actor`, `data`). Delivered at least once and u'
  name: viral.app Webhook Events API
  slug: viral-app-webhook-events-api
artifact_total: 32
asyncapis:
- description: ''
  name: Viral App Webhooks
  slug: viral-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/viral-app/capabilities/viral-app-capability-edges.yml
  title: viral.app Business Capability Map
  type: CapabilityMap
  url: capabilities/viral-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viral-app/agentic-access/viral-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viral-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/viral-app/plans/viral-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viral-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viral-app/rules/viral-app-rules.yml
  title: ''
  type: Spectral
  url: rules/viral-app-rules.yml
- group: design
  href: https://artifacts.apis.io/viral-app/json-ld/viral-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viral-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/viral-app/vocabulary/viral-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viral-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/viral-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/viral-app/asyncapi/viral-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/viral-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/viral-app/data-model/viral-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viral-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/viral-app/changelog/viral-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viral-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/viral-app/conventions/viral-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/viral-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/viral-app/conventions/viral-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viral-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/viral-app/authentication/viral-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viral-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/viral-app/errors/viral-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viral-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viral-app/conformance/viral-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viral-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viral-app/llms/viral-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viral-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/viral-app/well-known/viral-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viral-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/viral-app/hosts/viral-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viral-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/viral-app/vendors/viral-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viral-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viral.app/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://viral.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viral.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://viral.app/pricing
- group: start
  title: ''
  type: Login
  url: https://viral.app/auth/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://viral.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://viral.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://viral.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://viral.app/docs/creators
- group: docs
  title: ''
  type: APIReference
  url: https://viral.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/viral-app/security/viral-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viral-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viral.app/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://viral.app/api/mcp
  - status: 200
    url: https://viral.app/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: viral.app provides an operating system for user‑generated content (UGC) marketing, enabling brands to run creator campaigns, track performance across TikTok, Instagram Reels, YouTube Shorts, Facebook Reels and Snapchat Spotlight, and automate payouts in multiple currencies. The platform offers analytics, AI‑driven insights, and compliance tools for global creators.
image: https://viral.app/og/banner.jpg
jsonld:
- class_count: 80
  name: Viral App Context
  property_count: 128
  slug: viral-app-context
layout: provider
modified: '2026-11-27'
name: viral.app
nav: Providers
network: true
overview: 'viral.app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account Analytics API, Ads API, Briefs API, and 17 more. Tagged areas include UGC, Marketing, Creator Economy, Analytics, and Payments.


  The viral.app catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  viral.app''s developer surface includes changelog, authentication, support, pricing, documentation, engineering blog, getting-started guide, and 24 more developer resources.'
plans:
- name: viral.app Plans Pricing
  plan_count: 1
  slug: viral-app-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: viral.app API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 6
  slug: viral-app-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: viral.app Authentication
  slug: viral-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: viral.app Domain Security
  slug: viral-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: viral-app-create-product
  slug: viral-app-create-product
  url: https://artifacts.apis.io/viral-app/skills/viral-app-create-product.md
- name: viral-app-create-tiktok-ad
  slug: viral-app-create-tiktok-ad
  url: https://artifacts.apis.io/viral-app/skills/viral-app-create-tiktok-ad.md
- name: viral-app-list-creators
  slug: viral-app-list-creators
  url: https://artifacts.apis.io/viral-app/skills/viral-app-list-creators.md
- name: viral-app-payout-initiate
  slug: viral-app-payout-initiate
  url: https://artifacts.apis.io/viral-app/skills/viral-app-payout-initiate.md
- name: viral-app-track-accounts-add-and-refresh
  slug: viral-app-track-accounts-add-and-refresh
  url: https://artifacts.apis.io/viral-app/skills/viral-app-track-accounts-add-and-refresh.md
slug: viral-app
tags:
- UGC
- Marketing
- Creator Economy
- Analytics
- Payments
website: https://viral.app/
---
