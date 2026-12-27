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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: PostEverywhere Agentic Access
  operation_count: 50
  slug: posteverywhere-ai-agentic-access
  summary_line: 50 operations · 31 acting
api_count: 1
apis:
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: List and inspect connected social accounts across all 13 platforms, including per-account publish health and reconnect status.
  name: PostEverywhere Accounts API
  slug: posteverywhere-ai-accounts-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: Generate platform-tuned social media captions and AI images from the API, using your organization's AI credit allowance.
  name: PostEverywhere AI API
  slug: posteverywhere-ai-ai-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: Pull cross-platform performance summaries (impressions, likes, comments, and per-post results) for reporting and dashboards.
  name: PostEverywhere Analytics API
  slug: posteverywhere-ai-analytics-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: 'Device-grant login and browser OAuth handoff: connect social accounts from CLIs, servers, and AI agents without a dashboard session.'
  name: PostEverywhere Auth API
  slug: posteverywhere-ai-auth-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: Group posts into campaigns to tag, filter, and report on related content across platforms.
  name: PostEverywhere Campaigns API
  slug: posteverywhere-ai-campaigns-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: 'Ask the API who you are: key scopes, organization, quota, and usage. Lets SDKs, CLIs, and AI agents self-configure from a bare API key.'
  name: PostEverywhere Introspection API
  slug: posteverywhere-ai-introspection-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: Upload images, video, and PDFs (direct, presigned three-step, or imported straight from a URL), then attach them to posts on any platform.
  name: PostEverywhere Media API
  slug: posteverywhere-ai-media-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: Per-platform composer rules (character limits, media constraints, and feature support) so clients can validate before publishing.
  name: PostEverywhere Platform Rules API
  slug: posteverywhere-ai-platform-rules-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: 'Create, schedule, draft, retry, and inspect posts across 13 platforms: single posts, bulk batches of 50, and per-platform content overrides.'
  name: PostEverywhere Posts API
  slug: posteverywhere-ai-posts-api
- baseURL: https://app.posteverywhere.ai/api/v1
  baseurl_source: declared
  description: Subscribe to real-time post lifecycle events (published, failed, updated) with signed deliveries and automatic retries.
  name: PostEverywhere Webhooks API
  slug: posteverywhere-ai-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Posteverywhere Ai Webhooks
  slug: posteverywhere-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/posteverywhere-ai/capabilities/posteverywhere-ai-capability-edges.yml
  title: PostEverywhere Business Capability Map
  type: CapabilityMap
  url: capabilities/posteverywhere-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/posteverywhere-ai/agentic-access/posteverywhere-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/posteverywhere-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/posteverywhere-ai/rate-limits/posteverywhere-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/posteverywhere-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/posteverywhere-ai/plans/posteverywhere-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/posteverywhere-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/rules/posteverywhere-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/posteverywhere-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/json-ld/posteverywhere-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/posteverywhere-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/vocabulary/posteverywhere-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/posteverywhere-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/posteverywhere-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/asyncapi/posteverywhere-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/posteverywhere-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/data-model/posteverywhere-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/posteverywhere-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/posteverywhere-ai/cli/posteverywhere-ai-cli.yml
  title: ''
  type: CLI
  url: cli/posteverywhere-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/posteverywhere-ai/changelog/posteverywhere-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/posteverywhere-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/conventions/posteverywhere-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/posteverywhere-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/posteverywhere-ai/authentication/posteverywhere-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/posteverywhere-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/errors/posteverywhere-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/posteverywhere-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/posteverywhere-ai/conformance/posteverywhere-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/posteverywhere-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/posteverywhere-ai/llms/posteverywhere-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posteverywhere-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/posteverywhere-ai/well-known/posteverywhere-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/posteverywhere-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/posteverywhere-ai/hosts/posteverywhere-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/posteverywhere-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/posteverywhere-ai/vendors/posteverywhere-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/posteverywhere-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/posteverywhere-ai/packages/posteverywhere-ai-packages.yml
  title: ''
  type: Packages
  url: packages/posteverywhere-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://posteverywhere.ai/help/api-integrations/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://github.com/posteverywhere/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://posteverywhere.ai/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://posteverywhere.ai/help/getting-started/ai-assistant
- group: auth
  href: https://artifacts.apis.io/posteverywhere-ai/security/posteverywhere-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posteverywhere-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://posteverywhere.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://posteverywhere.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://posteverywhere.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://posteverywhere.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://posteverywhere.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://posteverywhere.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://posteverywhere.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://posteverywhere.ai/privacy
created: '2026-11-21'
description: PostEverywhere provides an AI‑powered social media scheduling platform that lets users connect a wide range of AI agents such as ChatGPT, Claude, Gemini, and others to create, schedule, and publish posts across multiple social networks. The service supports bulk CSV uploads, AI‑generated captions, images and videos, and offers a visual calendar for planning content. It includes features like cross‑posting, team workspaces, approval workflows, and analytics, targeting marketers and agencies looking to automate their social media strategy.
image: https://posteverywhere.ai/images/og/og-image.png
jsonld:
- class_count: 37
  name: Posteverywhere Ai Context
  property_count: 165
  slug: posteverywhere-ai-context
layout: provider
modified: '2026-11-21'
name: PostEverywhere
nav: Providers
network: true
overview: 'PostEverywhere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, AI API, Analytics API, and 7 more. Tagged areas include Social Media, Artificial Intelligence, Automation, Marketing, and Scheduling.


  The PostEverywhere catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PostEverywhere''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: PostEverywhere Plans Pricing
  plan_count: 4
  slug: posteverywhere-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 7
  name: PostEverywhere Rate Limits
  slug: posteverywhere-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: PostEverywhere API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: posteverywhere-ai-rules
score:
  band: strong
  composite: 56.9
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
    base: 56.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.8
    catalog_earned_first_party: 24.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 64.5
    discoverability: 64.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
  name: PostEverywhere Authentication
  slug: posteverywhere-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostEverywhere Domain Security
  slug: posteverywhere-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: posteverywhere-ai-connect-new-account
  slug: posteverywhere-ai-connect-new-account
  url: https://artifacts.apis.io/posteverywhere-ai/skills/posteverywhere-ai-connect-new-account.md
- name: posteverywhere-ai-create-and-list-campaign
  slug: posteverywhere-ai-create-and-list-campaign
  url: https://artifacts.apis.io/posteverywhere-ai/skills/posteverywhere-ai-create-and-list-campaign.md
- name: posteverywhere-ai-create-and-schedule-post
  slug: posteverywhere-ai-create-and-schedule-post
  url: https://artifacts.apis.io/posteverywhere-ai/skills/posteverywhere-ai-create-and-schedule-post.md
- name: posteverywhere-ai-create-and-test-webhook
  slug: posteverywhere-ai-create-and-test-webhook
  url: https://artifacts.apis.io/posteverywhere-ai/skills/posteverywhere-ai-create-and-test-webhook.md
- name: posteverywhere-ai-device-auth
  slug: posteverywhere-ai-device-auth
  url: https://artifacts.apis.io/posteverywhere-ai/skills/posteverywhere-ai-device-auth.md
slug: posteverywhere-ai
tags:
- Social Media
- Artificial Intelligence
- Automation
- Marketing
- Scheduling
website: https://posteverywhere.ai/
---
