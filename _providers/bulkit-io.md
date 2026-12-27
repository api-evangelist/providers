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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Bulkit Agentic Access
  operation_count: 34
  slug: bulkit-io-agentic-access
  summary_line: 34 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: The social accounts this workspace has connected.
  name: Bulkit Channels API
  slug: bulkit-io-channels-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: The media library that a post’s attachments come from.
  name: Bulkit Media API
  slug: bulkit-io-media-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: What each supported platform accepts. Read your limits from here rather than hardcoding them.
  name: Bulkit Platforms API
  slug: bulkit-io-platforms-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: Create, schedule, inspect and publish submissions. One submission is one thing sent to one or more channels.
  name: Bulkit Posts API
  slug: bulkit-io-posts-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: 'Publishing analytics: what went out, when, and to which channel. Counted from the posts themselves, so unlike Usage these figures change when you delete a post. Not a billing source.'
  name: Bulkit Stats API
  slug: bulkit-io-stats-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: 'The workspace’s own labels for its submissions. Ours, not any platform’s: a tag is never published. Read-only here: tags are a human’s filing system and are managed in the app.'
  name: Bulkit Tags API
  slug: bulkit-io-tags-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: Consumption against the plan, from the same meter that bills.
  name: Bulkit Usage API
  slug: bulkit-io-usage-api
- baseURL: https://api.bulkit.io/public/v1
  baseurl_source: declared
  description: 'Be told what happened instead of polling for it. Publishing is asynchronous, so the outcome of every post arrives here: signed, retried, and with a delivery record you can audit.'
  name: Bulkit Webhooks API
  slug: bulkit-io-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Bulkit Io Webhooks
  slug: bulkit-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bulkit-io/agentic-access/bulkit-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bulkit-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bulkit-io/rate-limits/bulkit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bulkit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bulkit-io/plans/bulkit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bulkit-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/rules/bulkit-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bulkit-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/json-ld/bulkit-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bulkit-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bulkit-io/vocabulary/bulkit-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bulkit-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bulkit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/asyncapi/bulkit-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bulkit-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/data-model/bulkit-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bulkit-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/conventions/bulkit-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bulkit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/conventions/bulkit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bulkit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bulkit-io/authentication/bulkit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bulkit-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/errors/bulkit-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bulkit-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bulkit-io/conformance/bulkit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bulkit-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bulkit-io/llms/bulkit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bulkit-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/bulkit-io/well-known/bulkit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bulkit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bulkit-io/hosts/bulkit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bulkit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bulkit-io/packages/bulkit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bulkit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bulkit-io/packages/bulkit-io-packages.yml
  title: ''
  type: Packages
  url: packages/bulkit-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bulkit.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.bulkit.io/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bulkit.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bulkit.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bulkit-io
- group: company
  title: ''
  type: Blog
  url: https://bulkit.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bulkit.io/docs/setup
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bulkit.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/bulkit-io/security/bulkit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bulkit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bulkit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bulkit.io/docs
created: '2026-12-20'
description: Bulkit provides a unified social media API that enables developers to publish, schedule, and analyze posts across major platforms such as X, Instagram, TikTok, LinkedIn, and YouTube. The service offers a single endpoint for content creation, media uploads, post scheduling, and performance analytics, simplifying multi‑network management for apps and marketers. With tiered pricing starting at $4.99 per month after a 14‑day free trial, Bulkit aims to reduce integration complexity and operational overhead for social media workflows.
image: https://bulkit.io/opengraph-image
json_schemas:
- name: ChannelCapabilities
  property_count: 5
  slug: bulkit-io-channel-capabilities
- name: Channel
  property_count: 11
  slug: bulkit-io-channel
- name: Post
  property_count: 8
  slug: bulkit-io-post
- name: RetractResult
  property_count: 2
  slug: bulkit-io-retract-result
- name: ReviseResult
  property_count: 2
  slug: bulkit-io-revise-result
- name: Stats
  property_count: 10
  slug: bulkit-io-stats
jsonld:
- class_count: 63
  name: Bulkit Io Context
  property_count: 146
  slug: bulkit-io-context
layout: provider
modified: '2026-12-20'
name: Bulkit
nav: Providers
network: true
overview: 'Bulkit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Channels API, Media API, Platforms API, and 5 more. Tagged areas include Company, Social Media, Marketing, and Automation.


  The Bulkit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bulkit''s developer surface includes authentication, signup flow, pricing, engineering blog, getting-started guide, API reference, documentation, and 23 more developer resources.'
plans:
- name: Bulkit Plans Pricing
  plan_count: 1
  slug: bulkit-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Bulkit Rate Limits
  slug: bulkit-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Bulkit API Rules
  rule_count: 72
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 11
  slug: bulkit-io-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bulkit Authentication
  slug: bulkit-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bulkit Domain Security
  slug: bulkit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bulkit-io-publish-post
  slug: bulkit-io-publish-post
  url: https://artifacts.apis.io/bulkit-io/skills/bulkit-io-publish-post.md
- name: bulkit-io-upload-large-media
  slug: bulkit-io-upload-large-media
  url: https://artifacts.apis.io/bulkit-io/skills/bulkit-io-upload-large-media.md
- name: bulkit-io-webhook-register-and-test
  slug: bulkit-io-webhook-register-and-test
  url: https://artifacts.apis.io/bulkit-io/skills/bulkit-io-webhook-register-and-test.md
slug: bulkit-io
tags:
- Company
- Social Media
- Marketing
- Automation
website: https://bulkit.io/
---
