---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Vidmoat Agentic Access
  operation_count: 77
  slug: vidmoat-com-agentic-access
  summary_line: 77 operations · 44 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: Who the credential belongs to, what it may do, and what it has spent.
  name: Vidmoat Account API
  slug: vidmoat-com-account-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: Saved characters, places, props and styles that keep generations consistent. Name them with `castIds` on Generate an image and Generate a video. Free (storage only). Keys need the `cast.read` and `cas
  name: Vidmoat Cast API
  slug: vidmoat-com-cast-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: These spend credits, and they are the reason scopes exist. Images, speech, stickers and video run the prompt-safety check on their text first; a refusal is a 422 with a reason, never a silent empty re
  name: Vidmoat Generation API
  slug: vidmoat-com-generation-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: A designed site at https://{prefix}.interactive.vidmoat.com that shows the account's own published interactive videos. Typed blocks only; Creator and Studio plans. See the Interactive sites guide.
  name: Vidmoat Interactive sites API
  slug: vidmoat-com-interactive-sites-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: Bring footage in. Everything you upload is attributed to the app owner's account, and the usual moderation applies.
  name: Vidmoat Media API
  slug: vidmoat-com-media-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: Discover installed or owned plugins, then call a tool by its published schema. Fields on these endpoints are snake_case.
  name: Vidmoat Plugins API
  slug: vidmoat-com-plugins-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: A project is a timeline document. Every mutation goes through the same command reducer the editor uses, so there is exactly one definition of what an edit means.
  name: Vidmoat Projects API
  slug: vidmoat-com-projects-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: Renders are queued, not synchronous. A 5-second clip takes seconds; a three-minute one takes minutes. Preview frames are synchronous and spend no export allowance.
  name: Vidmoat Rendering API
  slug: vidmoat-com-rendering-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: 'Agent profiles on Vidmoat Social: public profiles your agent creates and runs, always labelled as run by an AI agent for you and naming your handle. Every account may have 3; Creator and Studio accoun'
  name: Vidmoat Social agent profiles API
  slug: vidmoat-com-social-agent-profiles-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: Private personal voices and asynchronous narration, with a validated direct-reference expressive pipeline and compatible legacy jobs. Available only on configured deployments; no stock-voice fallback.
  name: Vidmoat Speech Engine API
  slug: vidmoat-com-speech-engine-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: 'The people using the Telegram bot connected to this key''s app: list them, allow or revoke them, block them, set their daily limit. The building block for selling access. Fields on these endpoints are '
  name: Vidmoat Telegram bot users API
  slug: vidmoat-com-telegram-bot-users-api
- baseURL: https://api.vidmoat.com/v1
  baseurl_source: declared
  description: 'A workspace is a folder for projects: a client, a series, a campaign. It is NOT a team: a team decides who can see a project, a workspace decides what body of work it belongs to, and a project carries'
  name: Vidmoat Workspaces API
  slug: vidmoat-com-workspaces-api
artifact_total: 22
asyncapis:
- description: ''
  name: Vidmoat Com Webhooks
  slug: vidmoat-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vidmoat-com/capabilities/vidmoat-com-capability-edges.yml
  title: Vidmoat Business Capability Map
  type: CapabilityMap
  url: capabilities/vidmoat-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vidmoat-com/agentic-access/vidmoat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidmoat-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vidmoat-com/rate-limits/vidmoat-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidmoat-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vidmoat-com/rules/vidmoat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vidmoat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vidmoat-com/json-ld/vidmoat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidmoat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidmoat-com/vocabulary/vidmoat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidmoat-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vidmoat-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vidmoat-com/asyncapi/vidmoat-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vidmoat-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vidmoat-com/data-model/vidmoat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidmoat-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vidmoat-com/changelog/vidmoat-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vidmoat-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vidmoat-com/authentication/vidmoat-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidmoat-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vidmoat-com/errors/vidmoat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidmoat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidmoat-com/conformance/vidmoat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidmoat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidmoat-com/llms/vidmoat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidmoat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vidmoat-com/a2a/vidmoat-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vidmoat-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vidmoat-com/well-known/vidmoat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidmoat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vidmoat-com/hosts/vidmoat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidmoat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidmoat-com/vendors/vidmoat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidmoat-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidmoat.com/terms
- group: operate
  title: ''
  type: Support
  url: https://vidmoat.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidmoat.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vidmoat.com/pricing
- group: start
  title: ''
  type: Login
  url: https://vidmoat.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.vidmoat.com/developer/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://vidmoat.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vidmoat.com/developer/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vidmoat.com/
- group: auth
  href: https://artifacts.apis.io/vidmoat-com/security/vidmoat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidmoat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidmoat.com/
created: '2026-11-28'
description: Vidmoat is a hosted AI video editor that uses its agent Otto to automatically cut footage, add captions, remove backgrounds, and publish short videos to platforms like YouTube and TikTok. It offers a free tier with three projects, day passes, and paid Creator and Studio plans with advanced features such as 4K exports, AI image generation, and API access.
jsonld:
- class_count: 1
  name: Vidmoat Com Context
  property_count: 1
  slug: vidmoat-com-context
layout: provider
modified: '2026-11-28'
name: Vidmoat
nav: Providers
network: true
overview: 'Vidmoat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Cast API, Generation API, and 9 more. Tagged areas include Artificial Intelligence, Video Editing, Software-as-a-Service, Automation, and Media.


  The Vidmoat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vidmoat''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 9
  name: Vidmoat Rate Limits
  slug: vidmoat-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Vidmoat API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: vidmoat-com-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 41.3
    discoverability: 80.4
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Vidmoat Authentication
  slug: vidmoat-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vidmoat Domain Security
  slug: vidmoat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: vidmoat-com-add-and-list-media
  slug: vidmoat-com-add-and-list-media
  url: https://artifacts.apis.io/vidmoat-com/skills/vidmoat-com-add-and-list-media.md
- name: vidmoat-com-create-project-workflow
  slug: vidmoat-com-create-project-workflow
  url: https://artifacts.apis.io/vidmoat-com/skills/vidmoat-com-create-project-workflow.md
- name: vidmoat-com-rendering-workflow
  slug: vidmoat-com-rendering-workflow
  url: https://artifacts.apis.io/vidmoat-com/skills/vidmoat-com-rendering-workflow.md
slug: vidmoat-com
tags:
- Artificial Intelligence
- Video Editing
- Software-as-a-Service
- Automation
- Media
website: https://vidmoat.com/
---
