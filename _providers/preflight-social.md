---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: ADMI ENTERPRISES s.r.o. Agentic Access
  operation_count: 50
  slug: preflight-social-agentic-access
  summary_line: 50 operations · 27 acting
api_count: 1
apis:
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: The connected social accounts and what each allows.
  name: ADMI ENTERPRISES s.r.o. Accounts API
  slug: preflight-social-accounts-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: Captions per network and reviews of published posts.
  name: ADMI ENTERPRISES s.r.o. AI API
  slug: preflight-social-ai-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: Files, uploaded straight to storage with signed URLs or fetched from a public URL.
  name: ADMI ENTERPRISES s.r.o. Media API
  slug: preflight-social-media-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: A post and one target per network account it goes to.
  name: ADMI ENTERPRISES s.r.o. Posts API
  slug: preflight-social-posts-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: Labels such as a campaign, client or topic, for filtering posts; and short links through the workspace's own shortener.
  name: ADMI ENTERPRISES s.r.o. Tags API
  slug: preflight-social-tags-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: 'One network''s copy of a post: its figures, comments and the live post.'
  name: ADMI ENTERPRISES s.r.o. Targets API
  slug: preflight-social-targets-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: The capability sheet and the dry run every post is checked with.
  name: ADMI ENTERPRISES s.r.o. Validation API
  slug: preflight-social-validation-api
- baseURL: https://preflight.social/v1
  baseurl_source: declared
  description: Subscriptions to post.published, post.failed and account.needs_reconnect, and test deliveries.
  name: ADMI ENTERPRISES s.r.o. Webhooks API
  slug: preflight-social-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Preflight Social Webhooks
  slug: preflight-social-webhooks
common:
- group: other
  href: https://artifacts.apis.io/preflight-social/capabilities/preflight-social-capability-edges.yml
  title: ADMI ENTERPRISES s.r.o. Business Capability Map
  type: CapabilityMap
  url: capabilities/preflight-social-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://preflight.social/docs/mcp
- group: agent
  href: https://artifacts.apis.io/preflight-social/agentic-access/preflight-social-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/preflight-social-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/preflight-social/rate-limits/preflight-social-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/preflight-social-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/preflight-social/plans/preflight-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/preflight-social-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/rules/preflight-social-rules.yml
  title: ''
  type: Spectral
  url: rules/preflight-social-rules.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/json-ld/preflight-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/preflight-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/preflight-social/vocabulary/preflight-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/preflight-social-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/preflight-social/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/asyncapi/preflight-social-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/preflight-social-webhooks.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/data-model/preflight-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preflight-social-data-model.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/conventions/preflight-social-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/preflight-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/conventions/preflight-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/preflight-social-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://preflight.social/terms
- group: auth
  href: https://artifacts.apis.io/preflight-social/authentication/preflight-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preflight-social-authentication.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/errors/preflight-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/preflight-social-problem-types.yml
- group: design
  href: https://artifacts.apis.io/preflight-social/conformance/preflight-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preflight-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/preflight-social/llms/preflight-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preflight-social-llms.txt
- group: auth
  href: https://artifacts.apis.io/preflight-social/well-known/preflight-social-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/preflight-social-security.txt
- group: agent
  href: https://artifacts.apis.io/preflight-social/well-known/preflight-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preflight-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/preflight-social/hosts/preflight-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preflight-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/preflight-social/vendors/preflight-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preflight-social-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://preflight.social/pricing
- group: company
  title: ''
  type: Blog
  url: https://preflight.social/blog
- group: docs
  title: ''
  type: APIReference
  url: https://preflight.social/documentation
- group: auth
  href: https://artifacts.apis.io/preflight-social/security/preflight-social-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/preflight-social-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/preflight-social/security/preflight-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preflight-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preflight.social/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preflight.social/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://preflight.social/terms
- group: operate
  title: ''
  type: Support
  url: https://preflight.social/support
created: '2026-11-21'
description: Preflight is a social media scheduler that lets users schedule posts and videos across twelve networks—including YouTube, TikTok, Instagram, Facebook, Threads, LinkedIn, Pinterest, Bluesky, Mastodon, Telegram, Discord, and Tumblr. It checks each platform’s rules before publishing, previews content on a phone, and provides reporting. The service offers a REST API and an MCP server for integration.
image: https://preflight.social/og-image.jpg?v=5
json_schemas:
- name: Media
  property_count: 16
  slug: preflight-social-media
- name: PlatformCapabilities
  property_count: 24
  slug: preflight-social-platform-capabilities
- name: PostInput
  property_count: 12
  slug: preflight-social-post-input
- name: Post
  property_count: 14
  slug: preflight-social-post
- name: Target
  property_count: 17
  slug: preflight-social-target
- name: UploadInstructions
  property_count: 3
  slug: preflight-social-upload-instructions
jsonld:
- class_count: 18
  name: Preflight Social Context
  property_count: 101
  slug: preflight-social-context
layout: provider
modified: '2026-11-21'
name: ADMI ENTERPRISES s.r.o.
nav: Providers
network: true
overview: 'ADMI ENTERPRISES s.r.o. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, AI API, Media API, and 5 more. Tagged areas include Social Media, Scheduler, Marketing, and Automation.


  The ADMI ENTERPRISES s.r.o. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ADMI ENTERPRISES s.r.o.''s developer surface includes documentation, authentication, pricing, engineering blog, API reference, support, and 25 more developer resources.'
plans:
- name: ADMI ENTERPRISES s.r.o. Plans Pricing
  plan_count: 4
  slug: preflight-social-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: ADMI ENTERPRISES s.r.o. Rate Limits
  slug: preflight-social-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ADMI ENTERPRISES s.r.o. API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 7
  slug: preflight-social-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ADMI ENTERPRISES s.r.o. Authentication
  slug: preflight-social-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ADMI ENTERPRISES s.r.o. Domain Security
  slug: preflight-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ADMI ENTERPRISES s.r.o. Vulnerability Disclosure
  slug: preflight-social-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: preflight-social-create-and-view-post
  slug: preflight-social-create-and-view-post
  url: https://artifacts.apis.io/preflight-social/skills/preflight-social-create-and-view-post.md
- name: preflight-social-manage-target-comments
  slug: preflight-social-manage-target-comments
  url: https://artifacts.apis.io/preflight-social/skills/preflight-social-manage-target-comments.md
- name: preflight-social-validate-post
  slug: preflight-social-validate-post
  url: https://artifacts.apis.io/preflight-social/skills/preflight-social-validate-post.md
slug: preflight-social
tags:
- Social Media
- Scheduler
- Marketing
- Automation
website: https://preflight.social/
---
