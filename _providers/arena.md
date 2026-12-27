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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Arena Agentic Access
  operation_count: 89
  slug: arena-agentic-access
  summary_line: 89 operations · 49 acting
api_count: 1
apis:
- description: 'Arena''s REST Platform API (V3) for programmatically managing engagement resources — Liveblog, Live Chat, Analytics, Account, Stream, Users, Moderation, Polls, and Q&A — mirroring the Arena Dashboard. '
  name: Arena Platform API
  slug: arena-platform-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The actions API from Arena — 2 operation(s) for actions.
  name: Arena Actions API
  slug: arena-actions-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The analytics API from Arena — 1 operation(s) for analytics.
  name: Arena Analytics API
  slug: arena-analytics-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: Endpoints for managing OAuth tokens and authentication flows
  name: Arena Authentication API
  slug: arena-authentication-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The bans API from Arena — 2 operation(s) for bans.
  name: Arena Bans API
  slug: arena-bans-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The Blogs API from Arena — 4 operation(s) for blogs.
  name: Arena Blogs API
  slug: arena-blogs-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The Channels API from Arena — 3 operation(s) for channels.
  name: Arena Channels API
  slug: arena-channels-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The chats API from Arena — 2 operation(s) for chats.
  name: Arena Chats API
  slug: arena-chats-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The commerce-ais API from Arena — 1 operation(s) for commerce-ais.
  name: Arena Commerce Ais API
  slug: arena-commerce-ais-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The content-manager API from Arena — 1 operation(s) for content-manager.
  name: Arena Content Manager API
  slug: arena-content-manager-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The dashboard-users API from Arena — 1 operation(s) for dashboard-users.
  name: Arena Dashboard Users API
  slug: arena-dashboard-users-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The message-reports API from Arena — 1 operation(s) for message-reports.
  name: Arena Message Reports API
  slug: arena-message-reports-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The messages API from Arena — 2 operation(s) for messages.
  name: Arena Messages API
  slug: arena-messages-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The moderators API from Arena — 2 operation(s) for moderators.
  name: Arena Moderators API
  slug: arena-moderators-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The organizations API from Arena — 2 operation(s) for organizations.
  name: Arena Organizations API
  slug: arena-organizations-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The poll API from Arena — 2 operation(s) for poll.
  name: Arena Poll API
  slug: arena-poll-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The posts API from Arena — 3 operation(s) for posts.
  name: Arena Posts API
  slug: arena-posts-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: Control the auto moderation of profanities
  name: Arena Profanities API
  slug: arena-profanities-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The public API from Arena — 2 operation(s) for public.
  name: Arena Public API
  slug: arena-public-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The Sites API from Arena — 3 operation(s) for sites.
  name: Arena Sites API
  slug: arena-sites-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The sports API from Arena — 2 operation(s) for sports.
  name: Arena Sports API
  slug: arena-sports-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The stream-templates API from Arena — 3 operation(s) for stream-templates.
  name: Arena Stream Templates API
  slug: arena-stream-templates-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: The tags API from Arena — 1 operation(s) for tags.
  name: Arena Tags API
  slug: arena-tags-api
- baseURL: https://api.arena.im/v3
  baseurl_source: declared
  description: Endpoints for managing users
  name: Arena Users API
  slug: arena-users-api
artifact_total: 36
asyncapis:
- description: ''
  name: Arena Webhooks
  slug: arena-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/arena/agentic-access/arena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arena-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/arena/rules/arena-rules.yml
  title: ''
  type: Spectral
  url: rules/arena-rules.yml
- group: design
  href: https://artifacts.apis.io/arena/json-ld/arena-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arena-context.jsonld
- group: design
  href: https://artifacts.apis.io/arena/vocabulary/arena-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arena-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arena/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arena/data-model/arena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arena-data-model.yml
- group: design
  href: https://artifacts.apis.io/arena/errors/arena-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arena-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arena/conformance/arena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arena-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/arena/plans/arena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arena-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/arena/well-known/arena-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arena-help-security.txt
- group: agent
  href: https://artifacts.apis.io/arena/well-known/arena-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arena-well-known.yml
- group: other
  href: https://artifacts.apis.io/arena/hosts/arena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arena-hosts.yml
- group: build
  href: https://artifacts.apis.io/arena/integrations/arena-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arena-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arena/vendors/arena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arena-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: http://help.arena.im/en/articles/4701776-some-setup-that-might-prevent-users-from-accessing-the-live-chat
- group: company
  title: ''
  type: Website
  url: https://arena.im/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.arena.im/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.arena.im/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.arena.im/
- group: operate
  title: ''
  type: Support
  url: https://help.arena.im/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.arena.im/
- group: company
  title: ''
  type: Blog
  url: https://arena.im/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://arena.im/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.arena.im/auth/create
- group: start
  title: ''
  type: Login
  url: https://app.arena.im/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arena.im/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arena.im/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stationfy
- group: auth
  href: https://artifacts.apis.io/arena/authentication/arena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arena-authentication.yml
- group: design
  href: https://artifacts.apis.io/arena/components/arena-components.yml
  title: ''
  type: Components
  url: components/arena-components.yml
- group: design
  href: https://artifacts.apis.io/arena/conventions/arena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arena-conventions.yml
- group: design
  href: https://artifacts.apis.io/arena/asyncapi/arena-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arena-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/arena/security/arena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arena-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arena/llms/arena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arena-llms.txt
- group: commercial
  href: https://artifacts.apis.io/arena/terms/arena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arena/privacy/arena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arena/eligibility/arena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arena-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arena/data-license/arena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arena-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: The Arena developer documentation provides HTML pages but no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://developers.arena.im/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Arena is an AI-powered audience engagement platform that lets publishers, media companies, and brands build first-party communities directly on their own websites and apps. Its products include Live Chat, Live Blog, Comments, Polls, and Q&A, plus moderation, analytics, and monetization tooling designed to increase traffic, boost engagement, generate leads, and monetize audiences. Developers integrate through the Arena Platform API (V3) and official JavaScript, Android, and iOS SDKs, authenticating with a site API key or a JWT that also powers Single Sign-On for Live Chat and Live Blog. Arena is a developer-tools / audience-engagement company backed by CRV, Felicis, Lightspeed Venture Partners, and Techstars.
image: https://dashboard-sandbox.arena.im/js/imgs/arena-logo-purple.png
jsonld:
- class_count: 63
  name: Arena Context
  property_count: 142
  slug: arena-context
layout: provider
modified: '2026-07-18'
name: Arena
nav: Providers
network: true
overview: 'Arena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Actions API, Analytics API, Authentication API, and 21 more. Tagged areas include Company, Developer Tools, Audience Engagement, Live Chat, and Live Blog.


  The Arena catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Arena''s developer surface includes getting-started guide, documentation, API reference, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Arena Plans Pricing
  plan_count: 8
  slug: arena-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Arena API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 15
  slug: arena-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.84
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arena/arena-2026-07-25T201123.png
security:
- kind: authentication
  name: Arena Authentication
  slug: arena-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Arena Domain Security
  slug: arena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: arena-create-and-retrieve-action
  slug: arena-create-and-retrieve-action
  url: https://artifacts.apis.io/arena/skills/arena-create-and-retrieve-action.md
- name: arena-create-and-retrieve-post
  slug: arena-create-and-retrieve-post
  url: https://artifacts.apis.io/arena/skills/arena-create-and-retrieve-post.md
- name: arena-create-organization
  slug: arena-create-organization
  url: https://artifacts.apis.io/arena/skills/arena-create-organization.md
- name: arena-token-management
  slug: arena-token-management
  url: https://artifacts.apis.io/arena/skills/arena-token-management.md
- name: arena-user-management
  slug: arena-user-management
  url: https://artifacts.apis.io/arena/skills/arena-user-management.md
slug: arena
tags:
- Company
- Developer Tools
- Audience Engagement
- Live Chat
- Live Blog
- Comments
- Community
- Real-Time
- Moderation
- Media
website: https://arena.im/
---
