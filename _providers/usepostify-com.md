---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Postify Agentic Access
  operation_count: 17
  slug: usepostify-com-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- baseURL: https://app.usepostify.com
  baseurl_source: declared
  description: Workspace-level publishing and engagement summary.
  name: Postify Analytics API
  slug: usepostify-com-analytics-api
- baseURL: https://app.usepostify.com
  baseurl_source: declared
  description: Connected social accounts (the publish targets).
  name: Postify Channels API
  slug: usepostify-com-channels-api
- baseURL: https://app.usepostify.com
  baseurl_source: declared
  description: 'The media library: list assets and upload via presigned PUT.'
  name: Postify Media API
  slug: usepostify-com-media-api
- baseURL: https://app.usepostify.com
  baseurl_source: declared
  description: Create, schedule, publish, and inspect posts across channels.
  name: Postify Posts API
  slug: usepostify-com-posts-api
- baseURL: https://app.usepostify.com
  baseurl_source: declared
  description: Plan meters — including your api_requests allowance.
  name: Postify Usage API
  slug: usepostify-com-usage-api
- baseURL: https://app.usepostify.com
  baseurl_source: declared
  description: 'Outbound webhook endpoints: Standard-Webhooks-signed event deliveries with retries and a failure ladder.'
  name: Postify Webhooks API
  slug: usepostify-com-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Usepostify Com Webhooks
  slug: usepostify-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/usepostify-com/capabilities/usepostify-com-capability-edges.yml
  title: Postify Business Capability Map
  type: CapabilityMap
  url: capabilities/usepostify-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usepostify-com/agentic-access/usepostify-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usepostify-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/usepostify-com/rate-limits/usepostify-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usepostify-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usepostify-com/plans/usepostify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usepostify-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/rules/usepostify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usepostify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/json-ld/usepostify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usepostify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usepostify-com/vocabulary/usepostify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usepostify-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usepostify-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/asyncapi/usepostify-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usepostify-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/data-model/usepostify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usepostify-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/usepostify-com/changelog/usepostify-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usepostify-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/conventions/usepostify-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usepostify-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/conventions/usepostify-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usepostify-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://usepostify.com/terms
- group: design
  href: https://artifacts.apis.io/usepostify-com/errors/usepostify-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usepostify-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usepostify-com/conformance/usepostify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usepostify-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usepostify-com/llms/usepostify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usepostify-com-llms.txt
- group: build
  href: https://artifacts.apis.io/usepostify-com/mcp/usepostify-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usepostify-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usepostify-com/mcp/usepostify-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usepostify-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usepostify-com/well-known/usepostify-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usepostify-com-security.txt
- group: auth
  href: https://artifacts.apis.io/usepostify-com/well-known/usepostify-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usepostify-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/usepostify-com/well-known/usepostify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usepostify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usepostify-com/hosts/usepostify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usepostify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usepostify-com/vendors/usepostify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usepostify-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usepostify.com/terms
- group: operate
  title: ''
  type: Support
  url: https://app.usepostify.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usepostify.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usepostify.com/privacy
- group: auth
  href: https://artifacts.apis.io/usepostify-com/authentication/usepostify-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usepostify-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usepostify-com/security/usepostify-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usepostify-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usepostify-com/security/usepostify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usepostify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usepostify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usepostify.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://usepostify.com/docs/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usepostify.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://usepostify.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://usepostify.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://usepostify.com/changelog
created: '2026-11-27'
description: Postify (usepostify.com) is an AI‑powered social media scheduling platform by Devino Solutions Inc. It lets users compose posts once and cross‑post to Instagram, TikTok, YouTube, LinkedIn, Facebook, Bluesky, Pinterest, Mastodon, Telegram, Discord and more, offering free and paid plans.
image: https://usepostify.com/og-image.png
json_schemas:
- name: Analytics
  property_count: 4
  slug: usepostify-com-analytics
- name: CreatePostRequest
  property_count: 6
  slug: usepostify-com-create-post-request
- name: MediaAsset
  property_count: 12
  slug: usepostify-com-media-asset
- name: Post
  property_count: 11
  slug: usepostify-com-post
- name: WebhookEndpointCreated
  property_count: 8
  slug: usepostify-com-webhook-endpoint-created
- name: WebhookEndpoint
  property_count: 7
  slug: usepostify-com-webhook-endpoint
jsonld:
- class_count: 29
  name: Usepostify Com Context
  property_count: 72
  slug: usepostify-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.usepostify.com requiring OAuth.
  name: Postify MCP Server
  slug: usepostify-com-mcp-yml
modified: '2026-11-27'
name: Postify
nav: Providers
network: true
overview: 'Postify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Channels API, Media API, and 3 more. Tagged areas include Social Media Scheduler, AI Copilot, Content Management, Analytics, and Integration.


  The Postify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Postify''s developer surface includes changelog, support, authentication, documentation, API reference, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: Postify Plans Pricing
  plan_count: 4
  slug: usepostify-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Postify Rate Limits
  slug: usepostify-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Postify API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: usepostify-com-rules
score:
  band: strong
  composite: 64.4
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
    base: 62.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 80.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Postify Authentication
  slug: usepostify-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Postify Domain Security
  slug: usepostify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postify Vulnerability Disclosure
  slug: usepostify-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: usepostify-com-create-test-list-webhooks
  slug: usepostify-com-create-test-list-webhooks
  url: https://artifacts.apis.io/usepostify-com/skills/usepostify-com-create-test-list-webhooks.md
- name: usepostify-com-media-upload
  slug: usepostify-com-media-upload
  url: https://artifacts.apis.io/usepostify-com/skills/usepostify-com-media-upload.md
- name: usepostify-com-publish-post
  slug: usepostify-com-publish-post
  url: https://artifacts.apis.io/usepostify-com/skills/usepostify-com-publish-post.md
slug: usepostify-com
tags:
- Social Media Scheduler
- AI Copilot
- Content Management
- Analytics
- Integration
website: https://usepostify.com/
---
