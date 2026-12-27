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
    agent_skills: verified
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
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Rizamo Agentic Access
  operation_count: 71
  slug: rizamo-com-agentic-access
  summary_line: 71 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: 'Connected social accounts: what each can do, links to connect more, and removing one.'
  name: Rizamo Accounts API
  slug: rizamo-com-accounts-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: Views, reach, engagements and followers over a period, each post's numbers, and the audience.
  name: Rizamo Analytics API
  slug: rizamo-com-analytics-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: The plan and what one more account costs. Paying happens in the web app.
  name: Rizamo Billing API
  slug: rizamo-com-billing-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: Comments with a keyword answered by private message, with a link.
  name: Rizamo Comment automations API
  slug: rizamo-com-comment-automations-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: The team's own fields on posts, such as a campaign, to filter and report by.
  name: Rizamo Custom fields API
  slug: rizamo-com-custom-fields-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: 'Everything that changed, and who changed it: the same events webhooks send.'
  name: Rizamo Events API
  slug: rizamo-com-events-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: 'Comments and private messages on the connected accounts: reading, answering and moderating them.'
  name: Rizamo Inbox API
  slug: rizamo-com-inbox-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: Short links that count their clicks, for captions, first comments, bios and messages.
  name: Rizamo Links API
  slug: rizamo-com-links-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: 'Images and videos for posts: imported from a link, uploaded, or asked of a person.'
  name: Rizamo Media API
  slug: rizamo-com-media-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: Every post on the connected accounts, made in Rizamo or anywhere else, with its numbers.
  name: Rizamo Network posts API
  slug: rizamo-com-network-posts-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: Drafts, scheduled and published posts, each going to one or more accounts (its targets).
  name: Rizamo Posts API
  slug: rizamo-com-posts-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: The brands or clients a team posts for, each with its own accounts, posting queue and time zone.
  name: Rizamo Profiles API
  slug: rizamo-com-profiles-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: The team's members, to hand inbox threads to.
  name: Rizamo Team API
  slug: rizamo-com-team-api
- baseURL: https://api.rizamo.com/v1
  baseurl_source: declared
  description: Endpoints that receive events as they happen, signed as Standard Webhooks sign them.
  name: Rizamo Webhooks API
  slug: rizamo-com-webhooks-api
artifact_total: 52
asyncapis:
- description: ''
  name: Rizamo Com Webhooks
  slug: rizamo-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/rizamo-com/rate-limits/rizamo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rizamo-com-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rizamo-com/security/rizamo-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rizamo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rizamo-com/well-known/rizamo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rizamo-com-security.txt
- group: build
  href: https://artifacts.apis.io/rizamo-com/integrations/rizamo-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rizamo-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/rizamo-com/security/rizamo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rizamo-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/rizamo-com/capabilities/rizamo-com-capability-edges.yml
  title: Rizamo Business Capability Map
  type: CapabilityMap
  url: capabilities/rizamo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rizamo-com/agentic-access/rizamo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rizamo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rizamo-com/plans/rizamo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rizamo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/rules/rizamo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rizamo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/json-ld/rizamo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rizamo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rizamo-com/vocabulary/rizamo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rizamo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rizamo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/asyncapi/rizamo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rizamo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/data-model/rizamo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rizamo-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rizamo-com/changelog/rizamo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rizamo-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/conventions/rizamo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rizamo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/conventions/rizamo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rizamo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rizamo-com/authentication/rizamo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rizamo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/errors/rizamo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rizamo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rizamo-com/conformance/rizamo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rizamo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rizamo-com/llms/rizamo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rizamo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rizamo-com/mcp/rizamo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rizamo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rizamo-com/well-known/rizamo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rizamo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rizamo-com/hosts/rizamo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rizamo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rizamo-com/vendors/rizamo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rizamo-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/rizamo-com/packages/rizamo-com-packages.yml
  title: ''
  type: SDKs
  url: packages/rizamo-com-packages.yml
- group: build
  href: https://artifacts.apis.io/rizamo-com/packages/rizamo-com-packages.yml
  title: ''
  type: Packages
  url: packages/rizamo-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rizamo.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rizamo.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://rizamo.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rizamo.com/for/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rizamo.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rizamo.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rizamo.com
- group: auth
  href: https://artifacts.apis.io/rizamo-com/security/rizamo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rizamo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rizamo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rizamo.com/api
- group: start
  title: ''
  type: SignUp
  url: https://app.rizamo.com/sign-up
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rizamo.com/.well-known/agent-skills/index.json
created: '2026-11-21'
description: Rizamo is a social media API and MCP server for AI agents, a product of Swonkie, Lda. (Portugal). It publishes, schedules and measures posts on Instagram, Facebook, TikTok, Threads, LinkedIn, YouTube and Google Business Profile, reads analytics, and answers comments and private messages, with typed custom fields and Standard Webhooks events. The REST API is public with free self-serve signup and an OpenAPI 3.1 contract at docs.rizamo.com/openapi.json; the remote MCP server at mcp.rizamo.com/mcp uses OAuth or an API key. Pricing is per connected social account per month, with the first two accounts free and seats, profiles, posts and agents unlimited.
image: https://rizamo.com/og-image.png
json_schemas:
- name: AccountRemoval
  property_count: 1
  slug: rizamo-com-account-removal
- name: AccountRemoved
  property_count: 2
  slug: rizamo-com-account-removed
- name: Account
  property_count: 13
  slug: rizamo-com-account
- name: Actor
  property_count: 0
  slug: rizamo-com-actor
- name: AnalyticsOverview
  property_count: 12
  slug: rizamo-com-analytics-overview
- name: Billing
  property_count: 7
  slug: rizamo-com-billing
- name: CommentAutomation
  property_count: 24
  slug: rizamo-com-comment-automation
- name: Event
  property_count: 7
  slug: rizamo-com-event
- name: FieldDefinition
  property_count: 6
  slug: rizamo-com-field-definition
- name: Link
  property_count: 12
  slug: rizamo-com-link
- name: LinkStats
  property_count: 2
  slug: rizamo-com-link-stats
- name: Media
  property_count: 12
  slug: rizamo-com-media
- name: MusicTrack
  property_count: 8
  slug: rizamo-com-music-track
- name: NetworkPost
  property_count: 20
  slug: rizamo-com-network-post
- name: Place
  property_count: 3
  slug: rizamo-com-place
- name: Profile
  property_count: 5
  slug: rizamo-com-profile
- name: Queue
  property_count: 5
  slug: rizamo-com-queue
- name: QueueSlot
  property_count: 2
  slug: rizamo-com-queue-slot
- name: TargetOptions
  property_count: 7
  slug: rizamo-com-target-options
- name: Teammate
  property_count: 4
  slug: rizamo-com-teammate
- name: TikTokCreatorInfo
  property_count: 9
  slug: rizamo-com-tik-tok-creator-info
- name: UploadRequest
  property_count: 8
  slug: rizamo-com-upload-request
- name: WebhookEndpoint
  property_count: 16
  slug: rizamo-com-webhook-endpoint
jsonld:
- class_count: 57
  name: Rizamo Com Context
  property_count: 237
  slug: rizamo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rizamo.com requiring OAuth.
  name: Rizamo MCP Server
  slug: rizamo-com-mcp-yml
modified: '2026-12-06'
name: Rizamo
nav: Providers
network: true
overview: 'Rizamo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Analytics API, Billing API, and 11 more. Tagged areas include Social Media API, AI Agents, Marketing Automation, Webhook, and MCP Server.


  The Rizamo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rizamo''s developer surface includes changelog, authentication, pricing, getting-started guide, API reference, documentation, signup flow, and 32 more developer resources.'
plans:
- name: Rizamo Plans Pricing
  plan_count: 3
  slug: rizamo-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 6
  name: Rizamo Rate Limits
  slug: rizamo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Rizamo API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: rizamo-com-rules
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 90.3
    developer_ergonomics: 62.1
    discoverability: 91.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rizamo Authentication
  slug: rizamo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rizamo Domain Security
  slug: rizamo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rizamo Vulnerability Disclosure
  slug: rizamo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: rizamo-com-create-and-retrieve-link
  slug: rizamo-com-create-and-retrieve-link
  url: https://artifacts.apis.io/rizamo-com/skills/rizamo-com-create-and-retrieve-link.md
- name: rizamo-com-create-and-test-webhook
  slug: rizamo-com-create-and-test-webhook
  url: https://artifacts.apis.io/rizamo-com/skills/rizamo-com-create-and-test-webhook.md
- name: rizamo-com-create-profile-and-set-queue
  slug: rizamo-com-create-profile-and-set-queue
  url: https://artifacts.apis.io/rizamo-com/skills/rizamo-com-create-profile-and-set-queue.md
- name: rizamo-com-media-upload-and-retrieve
  slug: rizamo-com-media-upload-and-retrieve
  url: https://artifacts.apis.io/rizamo-com/skills/rizamo-com-media-upload-and-retrieve.md
- name: profiles
  slug: rizamo-com-profiles
  url: https://artifacts.apis.io/rizamo-com/skills/rizamo-com-profiles.md
slug: rizamo-com
tags:
- Social Media API
- AI Agents
- Marketing Automation
- Webhook
- MCP Server
- SDK
- CLI
website: https://rizamo.com
---
