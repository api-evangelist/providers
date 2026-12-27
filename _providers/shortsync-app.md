---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: quarter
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 1
  name: ShortSync Agentic Access
  operation_count: 105
  slug: shortsync-app-agentic-access
  summary_line: 105 operations · 55 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Read per-post analytics and workspace summaries; trigger a fresh sync from the platforms.
  name: ShortSync Analytics API
  slug: shortsync-app-analytics-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: The organization's plan and add-ons, and Stripe Checkout links to buy them. Account tokens only. Nothing is charged until a person opens the link and pays.
  name: ShortSync Billing API
  slug: shortsync-app-billing-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Rules that send one private Instagram DM to anyone who comments a keyword, as one text, up to 5 versions, or written by AI, with an optional public reply under the comment. Included on Team, the DM au
  name: ShortSync Comment DMs API
  slug: shortsync-app-comment-dms-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Read connected social platform accounts.
  name: ShortSync Connections API
  slug: shortsync-app-connections-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Token introspection — scopes, organization, workspace, plan, and current monthly API quota.
  name: ShortSync Identity API
  slug: shortsync-app-identity-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: 'Bring clips, designs and videos from tools the key''s creator connected in Settings > Integrations (OpusClip and more) into the library, with their captions. The /opusclip paths are deprecated aliases '
  name: ShortSync Imports API
  slug: shortsync-app-imports-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Read and answer comments, mentions, reviews and DMs from Instagram, Facebook, YouTube, Threads, LinkedIn, Bluesky, Mastodon, Telegram and Google Business Profile, plus the workspace's saved replies.
  name: ShortSync Inbox API
  slug: shortsync-app-inbox-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: The workspace's podcast. Read the show and its feeds, add videos as episodes, schedule, edit and delete them, and move an existing podcast to ShortSync.
  name: ShortSync Podcast API
  slug: shortsync-app-podcast-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Publish, list, reschedule, and cancel posts.
  name: ShortSync Posts API
  slug: shortsync-app-posts-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Workflows that repost an Instagram or Facebook Page account's posts to other accounts, as they're published or older ones on a weekly schedule.
  name: ShortSync Repurposing API
  slug: shortsync-app-repurposing-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Workspace members (people who log in) and their email invitations. Actions run as the key's creator, with that person's workspace role.
  name: ShortSync Team API
  slug: shortsync-app-team-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Upload media to ShortSync storage before publishing.
  name: ShortSync Uploads API
  slug: shortsync-app-uploads-api
- baseURL: https://api.shortsync.app/v1
  baseurl_source: declared
  description: Get a signed POST request when a post is published, fails or is scheduled (beta).
  name: ShortSync Webhooks API
  slug: shortsync-app-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Shortsync App Webhooks
  slug: shortsync-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/shortsync-app/capabilities/shortsync-app-capability-edges.yml
  title: ShortSync Business Capability Map
  type: CapabilityMap
  url: capabilities/shortsync-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shortsync-app/agentic-access/shortsync-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shortsync-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shortsync-app/plans/shortsync-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortsync-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/rules/shortsync-app-rules.yml
  title: ''
  type: Spectral
  url: rules/shortsync-app-rules.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/json-ld/shortsync-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shortsync-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/shortsync-app/vocabulary/shortsync-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shortsync-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shortsync-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/asyncapi/shortsync-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shortsync-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/data-model/shortsync-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shortsync-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/shortsync-app/cli/shortsync-app-cli.yml
  title: ''
  type: CLI
  url: cli/shortsync-app-cli.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/conventions/shortsync-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shortsync-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/conventions/shortsync-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shortsync-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shortsync-app/authentication/shortsync-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shortsync-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/errors/shortsync-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shortsync-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shortsync-app/conformance/shortsync-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortsync-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shortsync-app/llms/shortsync-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shortsync-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/shortsync-app/well-known/shortsync-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shortsync-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/shortsync-app/hosts/shortsync-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shortsync-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/shortsync-app/vendors/shortsync-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shortsync-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.shortsync.app/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shortsync.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shortsync.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shortsync.app/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.shortsync.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shortsync.app/docs/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://dev.shortsync.app/
- group: docs
  title: ''
  type: APIReference
  url: https://www.shortsync.app/docs/api
- group: auth
  href: https://artifacts.apis.io/shortsync-app/security/shortsync-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortsync-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shortsync.app/
created: '2026-11-24'
description: ShortSync is a social‑media scheduling platform that lets creators upload content once and publish it across 20+ platforms. It offers bulk upload, scheduling, AI‑assisted writing, analytics, and a REST API with MCP support for AI tools. The service includes free and paid plans, a web dashboard, and mobile apps for iOS and Android.
image: https://www.shortsync.app/og-image.png
json_schemas:
- name: CommentDmRuleInput
  property_count: 34
  slug: shortsync-app-comment-dm-rule-input
- name: CommentDmRule
  property_count: 53
  slug: shortsync-app-comment-dm-rule
- name: PostCreate
  property_count: 15
  slug: shortsync-app-post-create
- name: Post
  property_count: 23
  slug: shortsync-app-post
- name: PostUpdate
  property_count: 13
  slug: shortsync-app-post-update
- name: RepurposingWorkflowSettings
  property_count: 12
  slug: shortsync-app-repurposing-workflow-settings
jsonld:
- class_count: 94
  name: Shortsync App Context
  property_count: 452
  slug: shortsync-app-context
layout: provider
modified: '2026-11-24'
name: ShortSync
nav: Providers
network: true
overview: 'ShortSync publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Analytics API, Billing API, Comment DMs API, and 10 more. Tagged areas include Social Media, Scheduling, Automation, and Creators.


  The ShortSync catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ShortSync''s developer surface includes CLI, authentication, pricing, changelog, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: ShortSync Plans Pricing
  plan_count: 3
  slug: shortsync-app-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: ShortSync API Rules
  rule_count: 73
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 12
  slug: shortsync-app-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 41.3
    discoverability: 64.3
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
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ShortSync Authentication
  slug: shortsync-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ShortSync Domain Security
  slug: shortsync-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: shortsync-app-billing-checkout
  slug: shortsync-app-billing-checkout
  url: https://artifacts.apis.io/shortsync-app/skills/shortsync-app-billing-checkout.md
- name: shortsync-app-create-and-list-posts
  slug: shortsync-app-create-and-list-posts
  url: https://artifacts.apis.io/shortsync-app/skills/shortsync-app-create-and-list-posts.md
- name: shortsync-app-import-items
  slug: shortsync-app-import-items
  url: https://artifacts.apis.io/shortsync-app/skills/shortsync-app-import-items.md
- name: shortsync-app-manage-connections
  slug: shortsync-app-manage-connections
  url: https://artifacts.apis.io/shortsync-app/skills/shortsync-app-manage-connections.md
- name: shortsync-app-manage-webhooks
  slug: shortsync-app-manage-webhooks
  url: https://artifacts.apis.io/shortsync-app/skills/shortsync-app-manage-webhooks.md
slug: shortsync-app
tags:
- Social Media
- Scheduling
- Automation
- Creators
website: https://shortsync.app/
---
