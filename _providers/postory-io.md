---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 0
  name: Postory Agentic Access
  operation_count: 151
  slug: postory-io-agentic-access
  summary_line: 151 operations · 101 acting
api_count: 2
apis:
- description: 'Postory''s remote Model Context Protocol server (Streamable HTTP) for Claude, ChatGPT, Gemini, Grok, Cursor and other MCP clients: draft, schedule and publish posts, answer replies, read channel data a'
  name: Postory MCP Server
  slug: postory-mcp-server
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Account API from Postory, for account.
  name: Postory Account API
  slug: postory-io-account-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Accounts API from Postory, for accounts.
  name: Postory Accounts API
  slug: postory-io-accounts-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Archive API from Postory, for archive.
  name: Postory Archive API
  slug: postory-io-archive-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Deliveries API from Postory, for deliveries.
  name: Postory Deliveries API
  slug: postory-io-deliveries-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Drafts API from Postory, for drafts.
  name: Postory Drafts API
  slug: postory-io-drafts-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Elements API from Postory, for elements.
  name: Postory Elements API
  slug: postory-io-elements-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Feeds API from Postory, for feeds.
  name: Postory Feeds API
  slug: postory-io-feeds-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Generation API from Postory, for generation.
  name: Postory Generation API
  slug: postory-io-generation-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Images API from Postory, for images.
  name: Postory Images API
  slug: postory-io-images-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Imports API from Postory, for imports.
  name: Postory Imports API
  slug: postory-io-imports-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Insights API from Postory, for insights.
  name: Postory Insights API
  slug: postory-io-insights-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Instructions API from Postory, for instructions.
  name: Postory Instructions API
  slug: postory-io-instructions-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Labels API from Postory, for labels.
  name: Postory Labels API
  slug: postory-io-labels-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Media API from Postory, for media.
  name: Postory Media API
  slug: postory-io-media-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Posts API from Postory, for posts.
  name: Postory Posts API
  slug: postory-io-posts-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Sets API from Postory, for sets.
  name: Postory Sets API
  slug: postory-io-sets-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Skills API from Postory, for skills.
  name: Postory Skills API
  slug: postory-io-skills-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Tool connectors API from Postory, for tool connectors.
  name: Postory Tool connectors API
  slug: postory-io-tool-connectors-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Videos API from Postory, for videos.
  name: Postory Videos API
  slug: postory-io-videos-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Voices API from Postory, for voices.
  name: Postory Voices API
  slug: postory-io-voices-api
- baseURL: https://postory.io
  baseurl_source: declared
  description: The Webhooks API from Postory, for webhooks.
  name: Postory Webhooks API
  slug: postory-io-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Postory Io Webhooks
  slug: postory-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/postory-io/agentic-access/postory-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postory-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postory-io/rate-limits/postory-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postory-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postory-io/plans/postory-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postory-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postory-io/rules/postory-io-rules.yml
  title: ''
  type: Spectral
  url: rules/postory-io-rules.yml
- group: design
  href: https://artifacts.apis.io/postory-io/json-ld/postory-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postory-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/postory-io/vocabulary/postory-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postory-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postory-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postory-io/asyncapi/postory-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postory-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/postory-io/data-model/postory-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postory-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postory-io/changelog/postory-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postory-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/postory-io/conventions/postory-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postory-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/postory-io/conventions/postory-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postory-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postory-io/security/postory-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postory-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postory-io/scopes/postory-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postory-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/postory-io/lifecycle/postory-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postory-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postory-io/errors/postory-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postory-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postory-io/conformance/postory-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postory-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postory-io/llms/postory-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postory-io-llms.txt
- group: build
  href: https://artifacts.apis.io/postory-io/mcp/postory-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/postory-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/postory-io/mcp/postory-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postory-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postory-io/well-known/postory-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postory-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postory-io/hosts/postory-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postory-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/postory-io/integrations/postory-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postory-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postory-io/vendors/postory-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postory-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/postory-io/packages/postory-io-packages.yml
  title: ''
  type: SDKs
  url: packages/postory-io-packages.yml
- group: build
  href: https://artifacts.apis.io/postory-io/packages/postory-io-packages.yml
  title: ''
  type: Packages
  url: packages/postory-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/postory-io/authentication/postory-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postory-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postory-io/security/postory-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postory-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postory.io/
- group: docs
  title: ''
  type: Documentation
  url: https://postory.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://postory.io/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://postory.io/docs/api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://postory.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postory-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/postory-io/postory
- group: commercial
  title: ''
  type: Pricing
  url: https://postory.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://postory.io/register
- group: start
  title: ''
  type: Login
  url: https://postory.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postory.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postory.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://postory.io/security
- group: company
  title: ''
  type: About
  url: https://postory.io/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://postory.io/llms.txt
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://postory.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postory.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://postory.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://postory.io/privacy-policy
created: '2026-12-25'
description: Postory is an AI social media scheduler that plans, writes and schedules posts, images, carousels and short videos and publishes them to X, Threads, Bluesky, LinkedIn, Instagram, Facebook, TikTok, YouTube, Pinterest, Mastodon, Telegram and Discord from one calendar, with analytics on which posts work. Developers and AI agents reach it through a public REST API (Bearer pst_ API keys, RFC 9457 problem+json errors, Idempotency-Key replay, Standard Webhooks-signed events) and a remote MCP server at https://postory.io/mcp exposing the same operations, plus an official n8n node. An open edition of the product is published under AGPL-3.0 for self-hosting, beside the managed Postory Cloud plans.
image: https://raw.githubusercontent.com/postory-io/postory-agent/main/assets/logo.png
json_schemas:
- name: ChangeAnswer
  property_count: 33
  slug: postory-io-change-answer
- name: CreateDraftBody
  property_count: 19
  slug: postory-io-create-draft-body
- name: PostBody
  property_count: 19
  slug: postory-io-post-body
- name: UpscaleAnswer
  property_count: 35
  slug: postory-io-upscale-answer
- name: VideoAnswer
  property_count: 30
  slug: postory-io-video-answer
- name: VideoQuoteBody
  property_count: 18
  slug: postory-io-video-quote-body
jsonld:
- class_count: 120
  name: Postory Io Context
  property_count: 300
  slug: postory-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at postory.io requiring OAuth; 133 tools listed.
  name: Postory MCP Server
  slug: postory-mcp-server
modified: '2026-12-25'
name: Postory
nav: Providers
network: true
overview: 'Postory publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Accounts API, Archive API, and 19 more. Tagged areas include Social Media, Scheduling, Content Publishing, Artificial Intelligence, and MCP.


  The Postory catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Postory''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Postory Plans Pricing
  plan_count: 5
  slug: postory-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 15
  name: Postory Rate Limits
  slug: postory-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Postory API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 5
  slug: postory-io-rules
scopes:
- name: Postory Scopes
  scope_count: 5
  slug: postory-io-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.56
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Postory Authentication
  slug: postory-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Postory Domain Security
  slug: postory-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postory Vulnerability Disclosure
  slug: postory-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: postory-io-answer-replies
  slug: postory-io-answer-replies
  url: https://artifacts.apis.io/postory-io/skills/postory-io-answer-replies.md
- name: postory-io-draft-and-schedule
  slug: postory-io-draft-and-schedule
  url: https://artifacts.apis.io/postory-io/skills/postory-io-draft-and-schedule.md
- name: postory-io-publish-now
  slug: postory-io-publish-now
  url: https://artifacts.apis.io/postory-io/skills/postory-io-publish-now.md
- name: postory-io-webhook-setup
  slug: postory-io-webhook-setup
  url: https://artifacts.apis.io/postory-io/skills/postory-io-webhook-setup.md
slug: postory-io
tags:
- Social Media
- Scheduling
- Content Publishing
- Artificial Intelligence
- MCP
- Webhook
- Open Source
- Marketing
website: https://postory.io/
---
