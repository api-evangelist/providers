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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Scriptivox Agentic Access
  operation_count: 12
  slug: scriptivox-com-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Balance and pricing information for the calling API key.
  name: Scriptivox Account API
  slug: scriptivox-com-account-api
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Unauthenticated description of the API itself — endpoints, auth scheme, rate limits and versioning policy.
  name: Scriptivox Discovery API
  slug: scriptivox-com-discovery-api
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Rate a finished job, or report a problem with one. Problem reports are resolved within 24 hours.
  name: Scriptivox Feedback API
  slug: scriptivox-com-feedback-api
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Whether the API is taking new jobs right now, why not, and what still works. No API key needed.
  name: Scriptivox Status API
  slug: scriptivox-com-status-api
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Submit, poll, list, cancel and delete transcription jobs.
  name: Scriptivox Transcriptions API
  slug: scriptivox-com-transcriptions-api
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Presigned upload URLs for files that are not reachable at a public URL.
  name: Scriptivox Uploads API
  slug: scriptivox-com-uploads-api
- baseURL: https://api.scriptivox.com
  baseurl_source: declared
  description: Signed event callbacks to your webhook_url, retried with backoff, plus a test event and a resend for any finished job.
  name: Scriptivox Webhooks API
  slug: scriptivox-com-webhooks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Scriptivox Com Webhooks
  slug: scriptivox-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/scriptivox-com/capabilities/scriptivox-com-capability-edges.yml
  title: Scriptivox Business Capability Map
  type: CapabilityMap
  url: capabilities/scriptivox-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scriptivox-com/agentic-access/scriptivox-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scriptivox-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scriptivox-com/plans/scriptivox-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scriptivox-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/rules/scriptivox-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scriptivox-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/json-ld/scriptivox-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scriptivox-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scriptivox-com/vocabulary/scriptivox-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scriptivox-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scriptivox-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/asyncapi/scriptivox-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scriptivox-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/data-model/scriptivox-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scriptivox-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/scriptivox-com/cli/scriptivox-com-cli.yml
  title: ''
  type: CLI
  url: cli/scriptivox-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/scriptivox-com/changelog/scriptivox-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scriptivox-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/conventions/scriptivox-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scriptivox-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/conventions/scriptivox-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scriptivox-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scriptivox-com/authentication/scriptivox-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scriptivox-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/scriptivox-com/lifecycle/scriptivox-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/scriptivox-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scriptivox.com
- group: design
  href: https://artifacts.apis.io/scriptivox-com/lifecycle/scriptivox-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scriptivox-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/errors/scriptivox-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scriptivox-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scriptivox-com/conformance/scriptivox-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scriptivox-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scriptivox-com/llms/scriptivox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scriptivox-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scriptivox-com/a2a/scriptivox-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scriptivox-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scriptivox-com/well-known/scriptivox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scriptivox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scriptivox-com/hosts/scriptivox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scriptivox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scriptivox-com/vendors/scriptivox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scriptivox-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/scriptivox-com/packages/scriptivox-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scriptivox-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scriptivox-com/packages/scriptivox-com-packages.yml
  title: ''
  type: Packages
  url: packages/scriptivox-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scriptivox.com/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scriptivox.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.scriptivox.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://platform.scriptivox.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.scriptivox.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.scriptivox.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.scriptivox.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.scriptivox.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/scriptivox-com/security/scriptivox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scriptivox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scriptivox.com/
created: '2026-11-23'
description: Scriptivox provides an AI-powered transcription engine that converts audio and video into accurate text. The service supports 119 languages, offers fast and secure processing, and includes developer APIs, browser-based media tools, and integrations for AI agents. It aims to make transcription accessible for both people and products, with a focus on reliability and scalability.
image: https://www.scriptivox.com/og-image-1200x630-v4.png
json_schemas:
- name: Balance
  property_count: 8
  slug: scriptivox-com-balance
- name: FeedbackRequest
  property_count: 6
  slug: scriptivox-com-feedback-request
- name: FeedbackResult
  property_count: 6
  slug: scriptivox-com-feedback-result
- name: ServiceDiscovery
  property_count: 14
  slug: scriptivox-com-service-discovery
- name: ServiceStatus
  property_count: 7
  slug: scriptivox-com-service-status
- name: WebhookSendResult
  property_count: 11
  slug: scriptivox-com-webhook-send-result
jsonld:
- class_count: 29
  name: Scriptivox Com Context
  property_count: 98
  slug: scriptivox-com-context
layout: provider
modified: '2026-11-23'
name: Scriptivox
nav: Providers
network: true
overview: 'Scriptivox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Discovery API, Feedback API, and 4 more. Tagged areas include Artificial Intelligence, Transcription, Audio, Video, and Developer API.


  The Scriptivox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Scriptivox''s developer surface includes CLI, changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 29 more developer resources.'
plans:
- name: Scriptivox Plans Pricing
  plan_count: 6
  slug: scriptivox-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 121
  extends:
  - spectral:oas
  name: Scriptivox API Rules
  rule_count: 80
  severity_counts:
    error: 72
    hint: 0
    info: 2
    warn: 6
  slug: scriptivox-com-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.56
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 69.2
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scriptivox Authentication
  slug: scriptivox-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scriptivox Domain Security
  slug: scriptivox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: scriptivox-com-transcribe-and-retrieve
  slug: scriptivox-com-transcribe-and-retrieve
  url: https://artifacts.apis.io/scriptivox-com/skills/scriptivox-com-transcribe-and-retrieve.md
- name: scriptivox-com-webhook-test-and-resend
  slug: scriptivox-com-webhook-test-and-resend
  url: https://artifacts.apis.io/scriptivox-com/skills/scriptivox-com-webhook-test-and-resend.md
slug: scriptivox-com
tags:
- Artificial Intelligence
- Transcription
- Audio
- Video
- Developer API
website: https://scriptivox.com/
---
