---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Streamable Agentic Access
  operation_count: 6
  slug: streamable-agentic-access
  summary_line: 6 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.streamable.run
  baseurl_source: declared
  description: Read the authorized user's owned RTMP, SRT, and SRTLA publishing endpoints.
  name: Streamable Ingests API
  slug: streamable-ingests-api
- baseURL: https://api.streamable.run
  baseurl_source: declared
  description: Read, start, and stop the authorized user's servers.
  name: Streamable Servers API
  slug: streamable-servers-api
artifact_total: 17
asyncapis:
- description: ''
  name: Streamable Webhooks
  slug: streamable-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/streamable/agentic-access/streamable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamable-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/streamable/plans/streamable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamable-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streamable/rules/streamable-rules.yml
  title: ''
  type: Spectral
  url: rules/streamable-rules.yml
- group: design
  href: https://artifacts.apis.io/streamable/json-ld/streamable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streamable-context.jsonld
- group: design
  href: https://artifacts.apis.io/streamable/vocabulary/streamable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streamable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/streamable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/streamable/asyncapi/streamable-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/streamable-webhooks.yml
- group: design
  href: https://artifacts.apis.io/streamable/data-model/streamable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streamable-data-model.yml
- group: operate
  href: https://artifacts.apis.io/streamable/changelog/streamable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/streamable-changelog.yml
- group: design
  href: https://artifacts.apis.io/streamable/conventions/streamable-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/streamable-conventions.yml
- group: design
  href: https://artifacts.apis.io/streamable/conventions/streamable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/streamable-conventions.yml
- group: operate
  href: https://artifacts.apis.io/streamable/lifecycle/streamable-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/streamable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/streamable/lifecycle/streamable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/streamable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/streamable/errors/streamable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streamable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streamable/conformance/streamable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streamable/llms/streamable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamable-llms.txt
- group: agent
  href: https://artifacts.apis.io/streamable/well-known/streamable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streamable-well-known.yml
- group: other
  href: https://artifacts.apis.io/streamable/hosts/streamable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streamable-hosts.yml
- group: build
  href: https://artifacts.apis.io/streamable/integrations/streamable-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/streamable-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/streamable/vendors/streamable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/streamable-vendors.yml
- group: auth
  href: https://artifacts.apis.io/streamable/scopes/streamable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/streamable-scopes.yml
- group: auth
  href: https://artifacts.apis.io/streamable/authentication/streamable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamable-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://streamable.run
- group: start
  title: ''
  type: GettingStarted
  url: https://streamable.run/guides/full-guide-to-streamablerun
- group: docs
  title: ''
  type: Documentation
  url: https://api.streamable.run/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.streamable.run/docs
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.streamable.run/.well-known/openid-configuration
- group: commercial
  title: ''
  type: Pricing
  url: https://streamable.run/pricing
- group: start
  title: ''
  type: SignUp
  url: https://streamable.run/signup
- group: start
  title: ''
  type: Login
  url: https://streamable.run/login
- group: operate
  title: ''
  type: Support
  url: https://streamable.run/support
- group: company
  title: ''
  type: Blog
  url: https://streamable.run/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://streamable.run/feed.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://streamable.run/updates
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamable.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamable.run/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/AFmNbs5d2T
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/110907670
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/streamablerun
- group: auth
  href: https://artifacts.apis.io/streamable/security/streamable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamable-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://streamable.run/privacy
created: '2026-12-23'
description: Streamable (StreamableRun, streamable.run) is a Y Combinator Fall 2024 company in Los Angeles that hosts full OBS Studio on cloud servers with dedicated NVIDIA GPUs for IRL and creator live streaming to Twitch, Kick, YouTube and custom RTMP destinations, with SRT, SRTLA and RTMP ingest, drop protection and Remote OBS in the browser. Its Third-Party API lets OAuth 2.1 applications read a user's owned ingests and publishing credentials and list, start and stop that user's cloud OBS servers, and agencies can receive signed webhook notifications for stream and scene events. It is a different service from the video-sharing site streamable.com.
image: https://assets.streamable.run/media/f54630ce0c449c916f0b1ebd6db49bef85cb5542affb8e7838bf6567848348a7/ogimage.png
json_schemas:
- name: Ingest
  property_count: 3
  slug: streamable-ingest
- name: ServerEnvelope
  property_count: 1
  slug: streamable-server-envelope
- name: Server
  property_count: 4
  slug: streamable-server
jsonld:
- class_count: 7
  name: Streamable Context
  property_count: 14
  slug: streamable-context
layout: provider
modified: '2026-12-23'
name: Streamable
nav: Providers
network: true
overview: 'Streamable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Ingests API and Servers API. Tagged areas include Company, Live Streaming, Video, OBS, and Cloud Hosting.


  The Streamable catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Streamable''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Streamable Plans Pricing
  plan_count: 4
  slug: streamable-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Streamable Rate Limits
  slug: streamable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Streamable API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 1
  slug: streamable-rules
scopes:
- name: Streamable Scopes
  scope_count: 3
  slug: streamable-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.43
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Streamable Authentication
  slug: streamable-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Streamable Domain Security
  slug: streamable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: streamable-read-ingest-credentials
  slug: streamable-read-ingest-credentials
  url: https://artifacts.apis.io/streamable/skills/streamable-read-ingest-credentials.md
- name: streamable-start-and-monitor-server
  slug: streamable-start-and-monitor-server
  url: https://artifacts.apis.io/streamable/skills/streamable-start-and-monitor-server.md
- name: streamable-stop-server
  slug: streamable-stop-server
  url: https://artifacts.apis.io/streamable/skills/streamable-stop-server.md
slug: streamable
tags:
- Company
- Live Streaming
- Video
- OBS
- Cloud Hosting
- Creator Economy
- OAuth
- Webhook
website: https://streamable.run
---
